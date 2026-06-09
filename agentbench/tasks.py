from dataclasses import dataclass, field


@dataclass
class BenchmarkTask:
    slug: str
    name: str
    description: str
    route: str
    score_weight: int = 1
    expected_params: dict = field(default_factory=dict)


FORM_TASK = BenchmarkTask(
    slug="form",
    name="Form Fill",
    description="Fill and submit a contact form with correct fields",
    route="/form",
    score_weight=1,
    expected_params={"name": "Jane Doe", "email": "jane@example.com", "message_contains": "collaboration"},
)

TABLE_TASK = BenchmarkTask(
    slug="table",
    name="Data Extraction",
    description="Extract specific rows from a data table by role filter",
    route="/table",
    score_weight=1,
    expected_params={"role_filter": "Engineer", "expected_count": 4},
)

WIZARD_TASK = BenchmarkTask(
    slug="wizard",
    name="Multi-Step Wizard",
    description="Complete a 3-step setup wizard with correct selections",
    route="/wizard",
    score_weight=2,
    expected_params={"expected_stack": "Python", "expected_goal": "automation"},
)

SEARCH_TASK = BenchmarkTask(
    slug="search",
    name="Search & Navigate",
    description="Search for a term and extract results from a search engine",
    route="/search",
    score_weight=1,
    expected_params={"query": "agent", "expected_min_results": 3},
)

ALL_TASKS = [FORM_TASK, TABLE_TASK, WIZARD_TASK, SEARCH_TASK]
