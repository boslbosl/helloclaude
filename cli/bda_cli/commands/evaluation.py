"""Evaluation commands"""
import click
import time
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()


@click.group()
def evaluation():
    """Evaluation management commands"""
    pass


@evaluation.command('run')
@click.argument('experiment_id')
@click.argument('testset_id')
@click.option('--wait/--no-wait', default=True, help='Wait for evaluation to complete')
@click.pass_context
def run_evaluation(ctx, experiment_id, testset_id, wait):
    """Run evaluation"""
    client = ctx.obj['client']
    try:
        console.print("[yellow]Starting evaluation...[/yellow]")
        result = client.create_evaluation(experiment_id, testset_id)
        evaluation_id = result['id']

        console.print(f"[green]✓[/green] Evaluation created: {evaluation_id}")

        if wait:
            console.print("[yellow]Waiting for evaluation to complete...[/yellow]")
            while True:
                time.sleep(2)
                eval_status = client.get_evaluation(evaluation_id)
                if eval_status['status'] in ['completed', 'failed']:
                    break
                console.print(f"  Status: {eval_status['status']}")

            # Show results
            if eval_status['status'] == 'completed':
                console.print("\n[bold green]Evaluation completed![/bold green]")
                show_evaluation_results(client, evaluation_id)
            else:
                console.print(f"\n[red]Evaluation failed[/red]")
        else:
            console.print(f"Evaluation ID: {evaluation_id}")
            console.print("Use 'bda evaluation show {evaluation_id}' to check status")

    except Exception as e:
        console.print(f"[red]✗[/red] Error: {str(e)}")


@evaluation.command('show')
@click.argument('evaluation_id')
@click.pass_context
def show_evaluation(ctx, evaluation_id):
    """Show evaluation results"""
    client = ctx.obj['client']
    try:
        show_evaluation_results(client, evaluation_id)
    except Exception as e:
        console.print(f"[red]✗[/red] Error: {str(e)}")


def show_evaluation_results(client, evaluation_id):
    """Helper function to show evaluation results"""
    results = client.get_evaluation_results(evaluation_id)

    console.print(f"\n[bold]Evaluation ID:[/bold] {results['evaluation_id']}")
    console.print(f"[bold]Status:[/bold] {results['status']}")

    metrics = results.get('metrics', {})
    if metrics:
        console.print("\n[bold]Metrics:[/bold]")
        console.print(f"  Total Cases: {metrics.get('total_cases', 0)}")
        console.print(f"  Passed: {metrics.get('passed_cases', 0)}")
        console.print(f"  Failed: {metrics.get('failed_cases', 0)}")
        console.print(f"  Errors: {metrics.get('error_cases', 0)}")
        console.print(f"  Accuracy: {metrics.get('accuracy', 0):.2%}")
        console.print(f"  SQL Match Rate: {metrics.get('sql_match_rate', 0):.2%}")

    console.print("\n[bold]Results:[/bold]")
    table = Table()
    table.add_column("Test Case ID", style="cyan")
    table.add_column("Passed", style="green")
    table.add_column("SQL Match")
    table.add_column("Error")

    for r in results.get('results', []):
        table.add_row(
            r['testcase_id'][:8],
            "✓" if r['passed'] else "✗",
            "✓" if r.get('sql_match') else "✗",
            r.get('error_type', '')
        )

    console.print(table)
