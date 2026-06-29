import click


@click.group()
@click.version_option(version="0.1.0", prog_name="specweave")
def cli():
    """SpecWeave AgentRQ - Transform knowledge graphs into executable specifications."""
    pass


from src.cli.commands.ingest import ingest
from src.cli.commands.graph_cmd import graph_group
from src.cli.commands.compile_cmd import compile_cmd
from src.cli.commands.plan import plan
from src.cli.commands.run import run
from src.cli.commands.agent import agent_group

cli.add_command(ingest)
cli.add_command(graph_group)
cli.add_command(compile_cmd)
cli.add_command(plan)
cli.add_command(run)
cli.add_command(agent_group)
