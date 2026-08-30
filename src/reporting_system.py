import logging
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from typing import Any, Dict, List

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class ReportRequest:
    query: str
    complexity: str = "standard"


class ReportingSystem:
    STANDARD_THRESHOLD_SECONDS = 5.0
    COMPLEX_THRESHOLD_SECONDS = 15.0

    def __init__(self) -> None:
        self.alerts: List[str] = []
        self.feedback_items: List[Dict[str, Any]] = []

    def estimate_report_time(self, complexity: str) -> float:
        return (
            self.COMPLEX_THRESHOLD_SECONDS
            if complexity == "complex"
            else self.STANDARD_THRESHOLD_SECONDS
        )

    def generate_report(
        self,
        request: ReportRequest,
        simulated_duration_seconds: float = 0.0,
        should_fail: bool = False,
    ) -> Dict[str, Any]:
        estimated_seconds = self.estimate_report_time(request.complexity)
        start_time = time.perf_counter()
        loading = True

        try:
            if should_fail:
                raise RuntimeError("Report generation failed")

            elapsed_seconds = 0.0
            if simulated_duration_seconds > 0:
                time.sleep(min(simulated_duration_seconds, 0.01))
                elapsed_seconds = simulated_duration_seconds
            else:
                elapsed_seconds = time.perf_counter() - start_time
            if elapsed_seconds > estimated_seconds:
                message = (
                    f"Report generation exceeded the {estimated_seconds:.0f}s threshold "
                    f"for {request.complexity} queries"
                )
                self.alerts.append(message)
                logger.error(message)
                return {
                    "status": "error",
                    "loading": False,
                    "estimated_seconds": estimated_seconds,
                    "elapsed_seconds": elapsed_seconds,
                    "error_message": message,
                }

            return {
                "status": "success",
                "loading": False,
                "estimated_seconds": estimated_seconds,
                "elapsed_seconds": elapsed_seconds,
                "data": {
                    "query": request.query,
                    "complexity": request.complexity,
                    "summary": "Report generated successfully",
                },
            }
        except Exception as exc:  # noqa: BLE001
            elapsed_seconds = time.perf_counter() - start_time
            message = f"Unable to generate report: {exc}"
            self.alerts.append(message)
            logger.exception(message)
            return {
                "status": "error",
                "loading": False if loading else loading,
                "estimated_seconds": estimated_seconds,
                "elapsed_seconds": elapsed_seconds,
                "error_message": message,
            }

    def submit_feedback(self, report_query: str, rating: int, comments: str = "") -> Dict[str, Any]:
        feedback = {
            "report_query": report_query,
            "rating": rating,
            "comments": comments,
        }
        self.feedback_items.append(feedback)
        return feedback

    @staticmethod
    def get_feedback_form_url() -> str:
        return "/reporting/feedback"

    def run_load_test(
        self,
        concurrent_users: int = 100,
        complexity: str = "standard",
        simulated_duration_seconds: float = 0.01,
    ) -> Dict[str, Any]:
        results: List[Dict[str, Any]] = []
        with ThreadPoolExecutor(max_workers=concurrent_users) as executor:
            futures = [
                executor.submit(
                    self.generate_report,
                    ReportRequest(query=f"report-{idx}", complexity=complexity),
                    simulated_duration_seconds,
                    False,
                )
                for idx in range(concurrent_users)
            ]
            for future in as_completed(futures):
                results.append(future.result())

        successful = [result for result in results if result.get("status") == "success"]
        return {
            "concurrent_users": concurrent_users,
            "successful_reports": len(successful),
            "failed_reports": len(results) - len(successful),
            "max_elapsed_seconds": max(result["elapsed_seconds"] for result in results) if results else 0.0,
        }
