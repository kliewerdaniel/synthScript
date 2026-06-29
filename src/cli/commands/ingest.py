import click


@click.command(name="ingest")
@click.argument("path", type=click.Path(exists=True, file_okay=False, dir_okay=True))
@click.option("--output", "-o", default="knowledge/graph", help="Output directory for graph data")
@click.pass_context
def ingest(ctx, path: str, output: str):
    """Ingest markdown files from PATH into the knowledge graph."""
    from src.knowledge.graph import KnowledgeGraph
    from src.knowledge.store import GraphJSONStore
    from src.knowledge.parser import MarkdownParser
    from src.events.bus import get_event_bus

    store = GraphJSONStore(output)
    graph = KnowledgeGraph(store)
    parser = MarkdownParser()

    nodes = parser.parse_directory(path)
    for node in nodes:
        graph.add_node(node)

    root = graph.get_root()
    for node in nodes:
        graph.add_edge(root.id, node.id, "contains")

    event_bus = get_event_bus()
    event_bus.publish("RepoIngested", {"path": path, "node_count": len(nodes)})

    graph.export()

    click.echo(f"Ingested {len(nodes)} files from {path}")
    click.echo(f"Graph: {graph.node_count()} nodes, {graph.edge_count()} edges")
