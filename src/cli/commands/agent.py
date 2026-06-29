import json
import click


@click.group(name="agent")
def agent_group():
    """Manage execution agents."""
    pass


def _load_config():
    with open("project/config.json") as f:
        return json.load(f)


def _save_config(cfg):
    with open("project/config.json", "w") as f:
        json.dump(cfg, f, indent=2)


@agent_group.command(name="list")
@click.pass_context
def agent_list(ctx):
    """List registered agents."""
    cfg = _load_config()
    agents = cfg.get("agents", {})
    if not agents:
        click.echo("No agents registered.")
        return
    for name, info in agents.items():
        click.echo(f"{name}: {info.get('persona', '?')} [{info.get('provider', '?')}/{info.get('model', '?')}]")


@agent_group.command(name="register")
@click.argument("name")
@click.argument("persona")
@click.option("--capabilities", "-c", multiple=True, help="Agent capabilities")
@click.option("--provider", default="ollama")
@click.option("--model", default="llama3")
@click.pass_context
def agent_register(ctx, name: str, persona: str, capabilities: tuple, provider: str, model: str):
    """Register a new agent."""
    cfg = _load_config()
    agents = cfg.setdefault("agents", {})
    agents[name] = {
        "persona": persona,
        "capabilities": list(capabilities) if capabilities else [],
        "provider": provider,
        "model": model,
    }
    _save_config(cfg)
    click.echo(f"Agent '{name}' registered ({provider}/{model}).")
