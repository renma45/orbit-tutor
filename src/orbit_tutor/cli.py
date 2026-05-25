"""Click-based CLI entrypoint."""

from __future__ import annotations

import sys

import click
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from orbit_tutor.core import Tutor, TutorResult


def _render(result: TutorResult, console: Console) -> None:
    if result.error or result.derivation is None:
        console.print(
            Panel.fit(
                f"[red]Error:[/red] {result.error}",
                title="Tutor failed",
                border_style="red",
            )
        )
        return

    d = result.derivation
    console.print(Panel.fit(d.topic, title="Topic", border_style="cyan"))

    if d.given:
        console.print("[bold]Given:[/bold]")
        for g in d.given:
            console.print(f"  • {g}")
    console.print(f"[bold]Unknown:[/bold] {d.unknown}")
    console.print(f"[bold]Approach:[/bold] {d.approach}")

    table = Table(title="Derivation steps", show_lines=False)
    table.add_column("#", style="dim", width=3)
    table.add_column("Step")
    table.add_column("Expression")
    table.add_column("Note", style="italic")
    for i, step in enumerate(d.steps, 1):
        table.add_row(str(i), step.step, step.expression, step.note)
    console.print(table)

    console.print(
        Panel.fit(
            f"[bold green]{d.answer.value}[/bold green] "
            f"[dim]{d.answer.units}[/dim]",
            title="Answer",
            border_style="green",
        )
    )
    console.print(f"[italic]{d.intuition}[/italic]")


@click.command()
@click.argument("question", nargs=-1, required=True)
def main(question: tuple[str, ...]) -> None:
    """Ask the astronomy tutor a question."""
    q = " ".join(question)
    tutor = Tutor()
    result = tutor.ask(q)
    console = Console()
    _render(result, console)
    if result.error:
        sys.exit(1)


if __name__ == "__main__":
    main()
