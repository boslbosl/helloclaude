"""BDA CLI main"""
import click
from rich.console import Console
from rich.table import Table
from rich import print as rprint

from bda_cli.client import BDAClient
from bda_cli.commands import lab, project, fewshot, testset, experiment, evaluation

console = Console()


@click.group()
@click.option('--base-url', default='http://localhost:8000', help='API base URL')
@click.pass_context
def cli(ctx, base_url):
    """BDA Studio CLI - LLMOps Platform for Data Assistants"""
    ctx.ensure_object(dict)
    ctx.obj['client'] = BDAClient(base_url=base_url)


# Add command groups
cli.add_command(lab.lab)
cli.add_command(project.project)
cli.add_command(fewshot.fewshot)
cli.add_command(testset.testset)
cli.add_command(experiment.experiment)
cli.add_command(evaluation.evaluation)


if __name__ == '__main__':
    cli()
