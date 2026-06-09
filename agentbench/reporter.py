from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from agentbench.models import BenchmarkResult

console = Console()


def print_report(result: BenchmarkResult):
    console.print()
    console.print(Panel(f"[bold]AgentBench Report — {result.agent_name}[/bold]", style="blue"))
    console.print(f"Score: [bold]{result.total_score}/{result.max_score}[/bold]  "
                  f"({result.percentage}%)  "
                  f"Passed: [green]{result.passed_count}[/green]/[red]{result.total_count}[/red]")
    console.print()

    table = Table(show_header=True, header_style="bold")
    table.add_column("Task", style="cyan")
    table.add_column("Status", width=10)
    table.add_column("Score", width=10)
    table.add_column("Time", width=10)
    table.add_column("Details")

    for t in result.tasks:
        status = "[green]PASS[/green]" if t.passed else "[red]FAIL[/red]"
        score_str = f"{t.score:.0f}" if t.score == int(t.score) else f"{t.score:.1f}"
        time_str = f"{t.duration_ms:.0f}ms" if t.duration_ms < 10000 else f"{t.duration_ms/1000:.1f}s"
        table.add_row(t.name, status, score_str, time_str, t.details[:60])

    console.print(table)

    if result.percentage >= 80:
        verdict = "[green]STRONG[/green] — Agent handles browser tasks reliably"
    elif result.percentage >= 50:
        verdict = "[yellow]MODERATE[/yellow] — Agent works for simple tasks, needs improvement on complex flows"
    else:
        verdict = "[red]WEAK[/red] — Agent struggles with basic browser interactions"
    console.print()
    console.print(Panel(f"Verdict: {verdict}", style="bold"))

    if result.percentage < 100:
        console.print()
        console.print("[dim]Tip: run with --verbose to see full agent interaction logs[/dim]")
