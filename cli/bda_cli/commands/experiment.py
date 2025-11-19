"""Experiment commands"""
import click
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.syntax import Syntax

console = Console()


@click.group()
def experiment():
    """Experiment management commands"""
    pass


@experiment.command('create')
@click.argument('project_id')
@click.argument('name')
@click.option('--description', '-d', help='Experiment description')
@click.pass_context
def create_experiment(ctx, project_id, name, description):
    """Create a new experiment"""
    client = ctx.obj['client']
    try:
        result = client.create_experiment(project_id, name, description)
        console.print(f"[green]✓[/green] Experiment created: {result['id']}")
        console.print(f"  Name: {result['name']}")
    except Exception as e:
        console.print(f"[red]✗[/red] Error: {str(e)}")


@experiment.command('list')
@click.option('--project-id', help='Filter by project ID')
@click.pass_context
def list_experiments(ctx, project_id):
    """List experiments"""
    client = ctx.obj['client']
    try:
        experiments = client.list_experiments(project_id)

        if not experiments:
            console.print("No experiments found")
            return

        table = Table(title="Experiments")
        table.add_column("ID", style="cyan")
        table.add_column("Name", style="magenta")
        table.add_column("LLM Model")
        table.add_column("Created At")

        for exp in experiments:
            config = exp.get('config', {})
            table.add_row(
                exp['id'],
                exp['name'],
                config.get('llm_model', 'N/A'),
                exp['created_at']
            )

        console.print(table)
    except Exception as e:
        console.print(f"[red]✗[/red] Error: {str(e)}")


@experiment.command('run')
@click.argument('experiment_id')
@click.argument('question')
@click.pass_context
def run_experiment(ctx, experiment_id, question):
    """Run experiment with a question"""
    client = ctx.obj['client']
    try:
        console.print(f"[yellow]Running experiment...[/yellow]")
        result = client.run_experiment(experiment_id, question)

        console.print(f"\n[bold]Run ID:[/bold] {result['id']}")
        console.print(f"[bold]Status:[/bold] {result['status']}")
        console.print(f"[bold]Latency:[/bold] {result['latency_ms']}ms")
        console.print(f"[bold]Tokens:[/bold] {result['token_count']}")

        if result['generated_sql']:
            console.print("\n[bold]Generated SQL:[/bold]")
            syntax = Syntax(result['generated_sql'], "sql", theme="monokai")
            console.print(Panel(syntax))
        else:
            console.print(f"\n[red]Error:[/red] {result.get('error_message', 'Unknown error')}")

    except Exception as e:
        console.print(f"[red]✗[/red] Error: {str(e)}")
