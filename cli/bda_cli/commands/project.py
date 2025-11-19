"""Project commands"""
import click
from rich.console import Console
from rich.table import Table

console = Console()


@click.group()
def project():
    """Project management commands"""
    pass


@project.command('create')
@click.argument('lab_id')
@click.argument('name')
@click.option('--description', '-d', help='Project description')
@click.pass_context
def create_project(ctx, lab_id, name, description):
    """Create a new project"""
    client = ctx.obj['client']
    try:
        result = client.create_project(lab_id, name, description)
        console.print(f"[green]✓[/green] Project created: {result['id']}")
        console.print(f"  Name: {result['name']}")
        console.print(f"  Lab ID: {result['lab_id']}")
    except Exception as e:
        console.print(f"[red]✗[/red] Error: {str(e)}")


@project.command('list')
@click.option('--lab-id', help='Filter by lab ID')
@click.pass_context
def list_projects(ctx, lab_id):
    """List projects"""
    client = ctx.obj['client']
    try:
        projects = client.list_projects(lab_id)

        if not projects:
            console.print("No projects found")
            return

        table = Table(title="Projects")
        table.add_column("ID", style="cyan")
        table.add_column("Lab ID")
        table.add_column("Name", style="magenta")
        table.add_column("Status")
        table.add_column("Created At")

        for proj in projects:
            table.add_row(
                proj['id'],
                proj['lab_id'],
                proj['name'],
                proj['status'],
                proj['created_at']
            )

        console.print(table)
    except Exception as e:
        console.print(f"[red]✗[/red] Error: {str(e)}")


@project.command('show')
@click.argument('project_id')
@click.pass_context
def show_project(ctx, project_id):
    """Show project details"""
    client = ctx.obj['client']
    try:
        proj = client.get_project(project_id)
        console.print(f"[bold]Project: {proj['name']}[/bold]")
        console.print(f"  ID: {proj['id']}")
        console.print(f"  Lab ID: {proj['lab_id']}")
        console.print(f"  Status: {proj['status']}")
        console.print(f"  Description: {proj.get('description', '')}")
        console.print(f"  Created At: {proj['created_at']}")
    except Exception as e:
        console.print(f"[red]✗[/red] Error: {str(e)}")
