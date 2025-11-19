"""FewShot commands"""
import click
from rich.console import Console
from rich.table import Table

console = Console()


@click.group()
def fewshot():
    """FewShot management commands"""
    pass


@fewshot.command('create')
@click.argument('project_id')
@click.argument('question')
@click.argument('sql')
@click.option('--description', '-d', help='FewShot description')
@click.pass_context
def create_fewshot(ctx, project_id, question, sql, description):
    """Create a new fewshot"""
    client = ctx.obj['client']
    try:
        result = client.create_fewshot(project_id, question, sql, description)
        console.print(f"[green]✓[/green] FewShot created: {result['id']}")
    except Exception as e:
        console.print(f"[red]✗[/red] Error: {str(e)}")


@fewshot.command('list')
@click.option('--project-id', help='Filter by project ID')
@click.pass_context
def list_fewshots(ctx, project_id):
    """List fewshots"""
    client = ctx.obj['client']
    try:
        fewshots = client.list_fewshots(project_id)

        if not fewshots:
            console.print("No fewshots found")
            return

        table = Table(title="FewShots")
        table.add_column("ID", style="cyan")
        table.add_column("Question")
        table.add_column("SQL")

        for fs in fewshots:
            table.add_row(
                fs['id'],
                fs['question'][:50] + "..." if len(fs['question']) > 50 else fs['question'],
                fs['sql'][:50] + "..." if len(fs['sql']) > 50 else fs['sql']
            )

        console.print(table)
    except Exception as e:
        console.print(f"[red]✗[/red] Error: {str(e)}")
