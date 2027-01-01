import json
import tempfile
import unittest
from datetime import date
from pathlib import Path

from family_office_engine.services.work_exit_feasibility import (
    WorkExitFeasibilityError,
    _coefficient,
    build_work_exit_feasibility,
    load_inps_projection_rule_pack,
    project_inps_for_adult,
)


RULE_PACK = Path(__file__).resolve().parents[2].parent / "family-office-rules" / "italy" / "2026" / "inps-theoretical-pension.json"
RULE_PACK_2027_CANDIDATE = Path(__file__).resolve().parents[2].parent / "family-office-rules" / "italy" / "2027" / "inps-theoretical-pension.json"


class WorkExitFeasibilityTest(unittest.TestCase):
    def test_candidate_2027_pack_carries_official_coefficients(self):
        candidate = load_inps_projection_rule_pack(RULE_PACK_2027_CANDIDATE, as_of_date=date(2027, 1, 1))
        gaps = []

        coefficient = _coefficient(candidate, 67, date(2027, 1, 1), gaps, "synthetic_person")

        self.assertEqual(candidate["rule_pack_id"], "it.inps-theoretical-pension.2027.v1")
        self.assertEqual(str(coefficient), "0.05514")
        self.assertEqual(gaps, [])

    def test_candidate_pack_boundaries_and_out_of_table_ages_fail_closed(self):
        candidate = load_inps_projection_rule_pack(RULE_PACK_2027_CANDIDATE, as_of_date=date(2027, 1, 1))
        expected = ["0.04153", "0.04254", "0.04361", "0.04475", "0.04596", "0.04725", "0.04863", "0.05009", "0.05166", "0.05334", "0.05514", "0.05707", "0.05914", "0.06139", "0.06382"]

        for age, expected_coefficient in zip(range(57, 72), expected, strict=True):
            gaps = []
            self.assertEqual(str(_coefficient(candidate, age, date(2027, 1, 1), gaps, "synthetic_person")), expected_coefficient)
            self.assertEqual(gaps, [])

        for age in (56, 72):
            gaps = []
            self.assertIsNone(_coefficient(candidate, age, date(2027, 1, 1), gaps, "synthetic_person"))
            self.assertTrue(gaps[0]["blocking"])

        for boundary, expected_value in ((date(2026, 12, 31), None), (date(2027, 1, 1), "0.05514"), (date(2028, 12, 31), "0.05514"), (date(2029, 1, 1), "0.05514")):
            gaps = []
            value = _coefficient(candidate, 67, boundary, gaps, "synthetic_person")
            self.assertEqual(str(value) if value is not None else None, expected_value)
            if boundary == date(2029, 1, 1):
                self.assertEqual(gaps[0]["code"], "future_inps_rules_are_planning_projection")
                self.assertFalse(gaps[0]["blocking"])
            elif boundary == date(2026, 12, 31):
                self.assertTrue(gaps[0]["blocking"])

    def test_work_exit_public_entry_point_rejects_candidate_pack(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            with self.assertRaisesRegex(WorkExitFeasibilityError, "Candidate INPS rule packs"):
                build_work_exit_feasibility(_write_json(root / "input.json", _input()), RULE_PACK_2027_CANDIDATE, root / "out.json")

    def test_pension_timeline_kernel_rejects_candidate_pack(self):
        candidate = load_inps_projection_rule_pack(RULE_PACK_2027_CANDIDATE, as_of_date=date(2027, 1, 1))
        adult = _input()["adults"][0]

        result = project_inps_for_adult(adult, date(2033, 1, 1), candidate)

        self.assertEqual(result["status"], "blocked_missing_inputs")
        self.assertIsNone(result["pension"])
        self.assertEqual(result["data_gaps"][0]["code"], "candidate_inps_rule_pack_not_approved")

    def test_finds_2039_after_discarding_2037(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            result = build_work_exit_feasibility(
                _write_json(root / "input.json", _input()),
                RULE_PACK,
                root / "work-exit.json",
                pro_rata_snapshot_path=_write_json(root / "pro-rata.json", _pro_rata()),
            )

            self.assertEqual(result["schema_version"], "work-exit-feasibility/v1")
            self.assertEqual(result["status"], "partial")
            self.assertIsNone(result["first_sustainable_exit_date"])
            self.assertEqual(result["scenario_projection"]["status"], "scenario_projection")
            self.assertEqual(result["scenario_projection"]["gross_basis_first_candidate_date"], "2039-01-01")
            self.assertEqual(result["scenario_projection"]["assumptions"]["pension_stream_basis"], "gross")
            self.assertEqual(result["scenario_projection"]["tax_assessment"]["status"], "not_assessed")
            self.assertEqual(result["scenario_projection"]["tax_assessment"]["candidate_tax_years"], [2037, 2039])
            self.assertEqual(result["candidate_dates"][0]["status"], "scenario_projection")
            self.assertEqual(result["candidate_dates"][0]["scenario_sustainability_status"], "not_sustainable")
            self.assertIn("terminal_assets_below_minimum", result["candidate_dates"][0]["failure_reasons"])
            self.assertEqual(result["candidate_dates"][1]["status"], "scenario_projection")
            self.assertEqual(result["candidate_dates"][1]["scenario_sustainability_status"], "sustainable")
            self.assertIn("work_exit_gross_to_net_tax_not_modeled", {gap["code"] for gap in result["data_gaps"]})
            self.assertIn(
                "spanish_eu_pro_rata",
                {stream["source_type"] for stream in result["candidate_dates"][1]["gross_pension_streams"]},
            )

    def test_no_sustainable_date_is_blocked_with_reasons(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            data = _input()
            data["sustainability_constraints"]["available_bridge_assets"] = "0.00"
            data["sustainability_constraints"]["annual_spending_need"] = "110000.00"

            result = build_work_exit_feasibility(_write_json(root / "input.json", data), RULE_PACK, root / "out.json")

            self.assertEqual(result["status"], "partial")
            self.assertIsNone(result["first_sustainable_exit_date"])
            self.assertEqual(result["scenario_projection"]["status"], "scenario_projection")
            self.assertIsNone(result["scenario_projection"]["gross_basis_first_candidate_date"])
            self.assertTrue(result["discarded_dates"])

    def test_documentary_inps_projection_is_kept_as_benchmark(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            result = build_work_exit_feasibility(
                _write_json(root / "input.json", _input()),
                RULE_PACK,
                root / "out.json",
                inps_snapshot_path=_write_json(root / "inps.json", _inps_snapshot()),
            )

            streams = result["candidate_dates"][1]["gross_pension_streams"]
            benchmark = next(stream for stream in streams if stream["source_type"] == "documentary_inps_projection_benchmark")

            self.assertEqual(benchmark["annual_gross_amount"], "55900.00")
            self.assertIsNotNone(benchmark["benchmark_difference_vs_internal_estimate"])

    def test_missing_spouse_pension_blocks_candidate(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            data = _input()
            data["adults"][1].pop("declared_pension_streams")

            result = build_work_exit_feasibility(_write_json(root / "input.json", data), RULE_PACK, root / "out.json")

            self.assertIn("missing_spouse_pension_stream", {gap["code"] for gap in result["candidate_dates"][0]["data_gaps"]})
            self.assertEqual(result["first_sustainable_exit_date"], None)

    def test_missing_spending_and_assets_do_not_generate_zero_based_scenario(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            data = _input()
            data["sustainability_constraints"].pop("annual_spending_need")
            data["sustainability_constraints"].pop("available_bridge_assets")

            result = build_work_exit_feasibility(_write_json(root / "input.json", data), RULE_PACK, root / "out.json")

            self.assertEqual(result["status"], "blocked_missing_inputs")
            self.assertIsNone(result["first_sustainable_exit_date"])
            self.assertIsNone(result["scenario_projection"])
            self.assertEqual(result["candidate_dates"][0]["status"], "blocked_missing_inputs")
            self.assertIsNone(result["candidate_dates"][0]["sustainability"]["annual_spending_need"])
            self.assertIsNone(result["candidate_dates"][0]["sustainability"]["initial_bridge_assets"])

    def test_declared_unknown_zero_assets_remain_blocking(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            data = _input()
            data["sustainability_constraints"]["available_bridge_assets"] = "0.00"
            data["data_gaps"] = [{"code": "unknown_available_bridge_assets", "message": "Asset value is unknown."}]

            result = build_work_exit_feasibility(_write_json(root / "input.json", data), RULE_PACK, root / "out.json")

            self.assertEqual(result["status"], "blocked_missing_inputs")
            self.assertIsNone(result["first_sustainable_exit_date"])
            self.assertIn("unknown_available_bridge_assets", {gap["code"] for gap in result["data_gaps"]})

    def test_rejects_wrong_schema(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            data = _input()
            data["schema_version"] = "wrong/v1"

            with self.assertRaisesRegex(WorkExitFeasibilityError, "Unsupported work-exit"):
                build_work_exit_feasibility(_write_json(root / "input.json", data), RULE_PACK, root / "out.json")


def _write_json(path: Path, data: dict) -> Path:
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


def _input() -> dict:
    return {
        "schema_version": "work-exit-feasibility-input/v1",
        "record_type": "WorkExitFeasibilityInput",
        "household_id": "synthetic_household",
        "as_of_date": "2026-07-29",
        "candidate_dates": ["2037-01-01", "2039-01-01"],
        "sustainability_constraints": {
            "annual_spending_need": "90000.00",
            "available_bridge_assets": "10000.00",
            "minimum_terminal_assets": "0.00",
            "horizon_years": 30,
        },
        "adults": [
            {
                "person_id": "primary",
                "role": "primary",
                "date_of_birth": "1970-05-20",
                "inps_contributory_estimate": {
                    "calculation_scope": "contributory_only",
                    "as_of_year": 2026,
                    "historical_montante": "520000.00",
                    "annual_revaluation_rate": "0.0150",
                    "future_contributions": {
                        "annual_taxable_income": "95000.00",
                        "computation_rate": "0.33",
                        "through_year": 2039,
                    },
                },
            },
            {
                "person_id": "spouse",
                "role": "spouse",
                "date_of_birth": "1972-03-10",
                "inps_contributory_estimate": {
                    "calculation_scope": "contributory_only",
                    "as_of_year": 2026,
                    "historical_montante": "180000.00",
                    "annual_revaluation_rate": "0.0150",
                    "future_contributions": {
                        "annual_taxable_income": "32000.00",
                        "computation_rate": "0.33",
                        "through_year": 2039,
                    },
                },
                "declared_pension_streams": [
                    {
                        "source_type": "declared_spouse_private_pension",
                        "country": "IT",
                        "payer": "Declared spouse pension",
                        "start_date": "2039-01-01",
                        "annual_gross_amount": "9000.00",
                    }
                ],
            },
        ],
    }


def _pro_rata() -> dict:
    return {
        "schema_version": "it-es-eu-pension-pro-rata/v1",
        "record_type": "ItEsEuPensionProRataEstimate",
        "status": "complete",
        "retirement_date": "2039-01-01",
        "spanish_pro_rata_pension": {
            "status": "estimated",
            "monthly_gross_amount": "420.00",
            "annual_gross_amount": "5880.00",
            "payments_per_year": 14,
            "currency": "EUR",
        },
        "data_gaps": [],
    }


def _inps_snapshot() -> dict:
    return {
        "schema_version": "inps-pension/v1",
        "record_type": "InpsPensionSnapshot",
        "extraction_status": "extracted",
        "projection": {
            "retirement_date": "2039-01-01",
            "monthly_gross_pension": "4300.00",
        },
        "contribution_position": {},
        "data_gaps": [],
    }


if __name__ == "__main__":
    unittest.main()
