import time
from dataclasses import dataclass, field
from typing import Callable, Optional

from agentbench.models import BenchmarkResult, TaskResult
from agentbench.tasks import ALL_TASKS


@dataclass
class AgentAdapter:
    name: str
    endpoint: str
    run_task: Callable

    @classmethod
    def from_lambda(cls, name: str, endpoint: str, fn: Callable):
        return cls(name=name, endpoint=endpoint, run_task=fn)


def run_benchmark(agent: AgentAdapter, tasks: Optional[list] = None) -> BenchmarkResult:
    if tasks is None:
        tasks = ALL_TASKS

    result = BenchmarkResult(agent_name=agent.name)

    for task in tasks:
        start = time.monotonic()
        passed = False
        details = ""

        try:
            task_result = agent.run_task(task)
            passed = task_result.get("passed", False)
            details = task_result.get("details", "")
        except Exception as e:
            details = f"Error: {e}"

        elapsed = (time.monotonic() - start) * 1000
        score = float(passed) * task.score_weight

        result.tasks.append(
            TaskResult(
                slug=task.slug,
                name=task.name,
                passed=passed,
                score=score,
                details=details,
                duration_ms=round(elapsed, 1),
            )
        )
        result.total_score += score
        result.max_score += task.score_weight

    return result
