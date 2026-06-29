import click


@click.command(name="plan")
@click.option("--synthscript", "-s", default="specifications/synthscript.json")
@click.option("--output", "-o", default="specifications/plan.json")
@click.option("--docs-output", "-d", default="docs/planning")
@click.pass_context
def plan(ctx, synthscript: str, output: str, docs_output: str):
    """Generate planning documents from SynthScript."""
    from src.compiler.synthscript import SynthScript
    from src.compiler.specweave import SpecWeaveCompiler
    from src.plan.generator import PlanningDocumentGenerator
    from src.plan.execution import ExecutionGraphBuilder
    from src.events.bus import get_event_bus

    script = SynthScript.load(synthscript)

    compiler = SpecWeaveCompiler()
    plan = compiler.compile(script)

    doc_gen = PlanningDocumentGenerator(docs_output)
    doc_gen.generate(plan)

    exec_builder = ExecutionGraphBuilder()
    exec_graph = exec_builder.build(plan)

    event_bus = get_event_bus()
    event_bus.publish("PlansGenerated", {})

    plan.write(output)
    exec_graph.write(output.replace(".json", "_exec.json"))

    click.echo(f"Plan written to {output}")
    click.echo(f"Execution graph written to {output.replace('.json', '_exec.json')}")
    click.echo(f"Planning docs written to {docs_output}")
    click.echo(f"  {len(plan.tasks)} tasks, {len(plan.dependencies)} dependencies")
