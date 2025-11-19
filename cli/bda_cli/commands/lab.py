"""Lab commands"""
import click
from rich.console import Console
from rich.table import Table

console = Console()


@click.group()
def lab():
    """Lab management commands"""
    pass


@lab.command('create')
@click.argument('name')
@click.option('--description', '-d', help='Lab description')
@click.pass_context
def create_lab(ctx, name, description):
    """Create a new lab"""
    client = ctx.obj['client']
    try:
        result = client.create_lab(name, description)
        console.print(f"[green]✓[/green] Lab created: {result['id']}")
        console.print(f"  Name: {result['name']}")
    except Exception as e:
        console.print(f"[red]✗[/red] Error: {str(e)}")


@lab.command('list')
@click.pass_context
def list_labs(ctx):
    """List all labs"""
    client = ctx.obj['client']
    try:
        labs = client.list_labs()

        if not labs:
            console.print("No labs found")
            return

        table = Table(title="Labs")
        table.add_column("ID", style="cyan")
        table.add_column("Name", style="magenta")
        table.add_column("Description")
        table.add_column("Created At")

        for lab in labs:
            table.add_row(
                lab['id'],
                lab['name'],
                lab.get('description', ''),
                lab['created_at']
            )

        console.print(table)
    except Exception as e:
        console.print(f"[red]✗[/red] Error: {str(e)}")
