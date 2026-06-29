import click


@click.group(name="graph")
def graph_group():
    """Knowledge graph operations."""
    pass


@graph_group.command(name="export")
@click.option("--format", "-f", default="json", type=click.Choice(["json", "graphml"]))
@click.option("--output", "-o", default="knowledge/graph/export.json")
@click.pass_context
def graph_export(ctx, format: str, output: str):
    """Export the knowledge graph."""
    from src.knowledge.store import GraphJSONStore
    from src.knowledge.graph import KnowledgeGraph

    store = GraphJSONStore("knowledge/graph")
    graph = KnowledgeGraph(store)
    graph.load()

    graph.export()
    click.echo(f"Graph exported to {output} ({graph.node_count()} nodes, {graph.edge_count()} edges)")


@graph_group.command(name="stats")
@click.pass_context
def graph_stats(ctx):
    """Show knowledge graph statistics."""
    from src.knowledge.store import GraphJSONStore
    from src.knowledge.graph import KnowledgeGraph

    store = GraphJSONStore("knowledge/graph")
    graph = KnowledgeGraph(store)
    graph.load()

    node_types = {}
    for node in graph.get_all_nodes():
        t = getattr(node, "node_type", "unknown")
        node_types[t] = node_types.get(t, 0) + 1

    edge_types = {}
    for edge in graph.get_all_edges():
        t = getattr(edge, "edge_type", "unknown")
        edge_types[t] = edge_types.get(t, 0) + 1

    click.echo(f"Total nodes: {graph.node_count()}")
    for t, c in sorted(node_types.items()):
        click.echo(f"  {t}: {c}")
    click.echo(f"Total edges: {graph.edge_count()}")
    for t, c in sorted(edge_types.items()):
        click.echo(f"  {t}: {c}")
