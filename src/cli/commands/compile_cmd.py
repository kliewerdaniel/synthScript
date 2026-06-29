import click


@click.command(name="compile")
@click.option("--output", "-o", default="specifications/synthscript.json")
@click.pass_context
def compile_cmd(ctx, output: str):
    """Compile knowledge graph into SynthScript specification."""
    from src.knowledge.store import GraphJSONStore
    from src.knowledge.graph import KnowledgeGraph
    from src.compiler.synthscript import SynthScriptParser
    from src.events.bus import get_event_bus

    store = GraphJSONStore("knowledge/graph")
    graph = KnowledgeGraph(store)
    graph.load()

    parser = SynthScriptParser(graph)
    synthscript = parser.parse()

    event_bus = get_event_bus()
    event_bus.publish("SpecCompiled", {"path": output})

    synthscript.write(output)
    click.echo(f"SynthScript written to {output}")
    click.echo(f"  {len(synthscript.specs)} specifications compiled")
