from dataclasses import dataclass, field
from typing import Optional


@dataclass
class TaskResult:
    slug: str
    name: str
    passed: bool
    score: float
    details: str = ""
    duration_ms: float = 0.0


@dataclass
class BenchmarkResult:
    agent_name: str
    tasks: list[TaskResult] = field(default_factory=list)
    total_score: float = 0.0
    max_score: float = 0.0

    @property
    def percentage(self) -> float:
        if self.max_score == 0:
            return 0.0
        return round(self.total_score / self.max_score * 100, 1)

    @property
    def passed_count(self) -> int:
        return sum(1 for t in self.tasks if t.passed)

    @property
    def total_count(self) -> int:
        return len(self.tasks)
