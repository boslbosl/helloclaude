"""Testset commands"""
import click
from rich.console import Console
from rich.table import Table

console = Console()


@click.group()
def testset():
    """Testset management commands"""
    pass


@testset.command('create')
@click.argument('project_id')
@click.argument('name')
@click.option('--description', '-d', help='Testset description')
@click.pass_context
def create_testset(ctx, project_id, name, description):
    """Create a new testset"""
    client = ctx.obj['client']
    try:
        result = client.create_testset(project_id, name, description)
        console.print(f"[green]✓[/green] Testset created: {result['id']}")
        console.print(f"  Name: {result['name']}")
    except Exception as e:
        console.print(f"[red]✗[/red] Error: {str(e)}")


@testset.command('list')
@click.option('--project-id', help='Filter by project ID')
@click.pass_context
def list_testsets(ctx, project_id):
    """List testsets"""
    client = ctx.obj['client']
    try:
        testsets = client.list_testsets(project_id)

        if not testsets:
            console.print("No testsets found")
            return

        table = Table(title="Testsets")
        table.add_column("ID", style="cyan")
        table.add_column("Name", style="magenta")
        table.add_column("Version")
        table.add_column("Test Cases")

        for ts in testsets:
            table.add_row(
                ts['id'],
                ts['name'],
                str(ts['version']),
                str(len(ts.get('testcases', [])))
            )

        console.print(table)
    except Exception as e:
        console.print(f"[red]✗[/red] Error: {str(e)}")
