import unittest

from src.reporting_system import ReportRequest, ReportingSystem


class ReportingSystemTests(unittest.TestCase):
    def setUp(self) -> None:
        self.system = ReportingSystem()

    def test_standard_report_succeeds_within_threshold(self) -> None:
        result = self.system.generate_report(
            ReportRequest(query="standard-metrics", complexity="standard"),
            simulated_duration_seconds=0.01,
        )
        self.assertEqual("success", result["status"])
        self.assertFalse(result["loading"])
        self.assertLessEqual(result["elapsed_seconds"], ReportingSystem.STANDARD_THRESHOLD_SECONDS)

    def test_complex_report_succeeds_within_threshold(self) -> None:
        result = self.system.generate_report(
            ReportRequest(query="complex-metrics", complexity="complex"),
            simulated_duration_seconds=0.01,
        )
        self.assertEqual("success", result["status"])
        self.assertLessEqual(result["estimated_seconds"], ReportingSystem.COMPLEX_THRESHOLD_SECONDS)

    def test_over_threshold_report_returns_clear_error_and_alert(self) -> None:
        result = self.system.generate_report(
            ReportRequest(query="slow-standard", complexity="standard"),
            simulated_duration_seconds=5.1,
        )
        self.assertEqual("error", result["status"])
        self.assertIn("exceeded", result["error_message"])
        self.assertTrue(self.system.alerts)

    def test_failed_report_returns_clear_error_message(self) -> None:
        result = self.system.generate_report(
            ReportRequest(query="broken", complexity="standard"),
            should_fail=True,
        )
        self.assertEqual("error", result["status"])
        self.assertIn("Unable to generate report", result["error_message"])

    def test_load_test_supports_100_concurrent_users(self) -> None:
        summary = self.system.run_load_test(concurrent_users=100, simulated_duration_seconds=0.001)
        self.assertEqual(100, summary["concurrent_users"])
        self.assertEqual(100, summary["successful_reports"])
        self.assertEqual(0, summary["failed_reports"])

    def test_feedback_capture_and_form_access(self) -> None:
        feedback = self.system.submit_feedback("standard-metrics", 4, "Much faster")
        self.assertEqual("standard-metrics", feedback["report_query"])
        self.assertEqual("/reporting/feedback", self.system.get_feedback_form_url())


if __name__ == "__main__":
    unittest.main()
