import enum
import click


class PipelineState(enum.Enum):
    PENDING = "pending"
    INGESTING = "ingesting"
    COMPILING = "compiling"
    PLANNING = "planning"
    EXECUTING = "executing"
    REVIEWING = "reviewing"
    COMMITTING = "committing"
    UPDATING = "updating"
    COMPLETE = "complete"
    FAILED = "failed"


@click.command(name="run")
@click.argument("path", default=".", type=click.Path(exists=True))
@click.option("--skip-review", is_flag=True, help="Skip review gate (for testing)")
@click.option("--auto-approve", is_flag=True, help="Auto-approve all artifacts")
@click.pass_context
def run(ctx, path: str, skip_review: bool, auto_approve: bool):
    """Run the full pipeline: ingest → compile → plan → execute → commit."""
    from src.events.bus import get_event_bus
    from src.knowledge.parser import MarkdownParser
    from src.knowledge.graph import KnowledgeGraph
    from src.knowledge.store import GraphJSONStore
    from src.compiler.synthscript import SynthScriptParser
    from src.compiler.specweave import SpecWeaveCompiler
    from src.plan.generator import PlanningDocumentGenerator
    from src.plan.execution import ExecutionGraphBuilder
    from src.agent.client import AgentRQClient
    from src.agent.manager import AgentManager
    from src.review.gate import ReviewGate

    event_bus = get_event_bus()
    state = PipelineState.PENDING

    try:
        state = PipelineState.INGESTING
        click.echo("[1/6] Ingesting markdown...")
        store = GraphJSONStore("knowledge/graph")
        graph = KnowledgeGraph(store)
        parser = MarkdownParser()
        nodes = parser.parse_directory(path)
        for node in nodes:
            graph.add_node(node)
        root = graph.get_root()
        for node in nodes:
            graph.add_edge(root.id, node.id, "contains")
        graph.export()
        event_bus.publish("RepoIngested", {"path": path, "node_count": len(nodes)})
        click.echo(f"  Ingested {len(nodes)} files")

        state = PipelineState.COMPILING
        click.echo("[2/6] Compiling...")
        graph.load()
        sp_parser = SynthScriptParser(graph)
        synthscript = sp_parser.parse()
        synthscript.write("specifications/synthscript.json")
        event_bus.publish("SpecCompiled", {})
        click.echo(f"  Compiled {len(synthscript.specs)} specifications")

        state = PipelineState.PLANNING
        click.echo("[3/6] Planning...")
        compiler = SpecWeaveCompiler()
        plan = compiler.compile(synthscript)
        doc_gen = PlanningDocumentGenerator("docs/planning")
        doc_gen.generate(plan)
        exec_builder = ExecutionGraphBuilder()
        exec_graph = exec_builder.build(plan)
        plan.write("specifications/plan.json")
        exec_graph.write("specifications/plan_exec.json")
        event_bus.publish("PlansGenerated", {})
        click.echo(f"  {len(plan.tasks)} tasks planned")

        state = PipelineState.EXECUTING
        click.echo("[4/6] Executing...")
        client = AgentRQClient()
        manager = AgentManager(client)
        for task in plan.tasks:
            click.echo(f"  Processing task: {task.name}")
            result = manager.execute_task(task)
            click.echo(f"    Result: {result.status}")
        click.echo("  Execution complete")

        state = PipelineState.REVIEWING
        click.echo("[5/6] Reviewing...")
        if skip_review:
            click.echo("  Review skipped (--skip-review)")
        else:
            gate = ReviewGate()
            report = gate.review()
            click.echo(f"  Review report: {report.summary}")
            if not auto_approve:
                click.confirm("  Approve artifacts?", abort=True)
            click.echo("  Artifacts approved")

        state = PipelineState.COMMITTING
        click.echo("[6/6] Committing...")
        import subprocess
        subprocess.run(["git", "add", "-A"], check=True)
        subprocess.run(["git", "commit", "-m", "specweave: automated pipeline run"], check=True)
        click.echo("  Changes committed")

        state = PipelineState.COMPLETE
        click.echo("Pipeline complete.")

    except Exception as exc:
        state = PipelineState.FAILED
        click.echo(f"Pipeline failed at {state.value}: {exc}", err=True)
        raise click.Abort()
