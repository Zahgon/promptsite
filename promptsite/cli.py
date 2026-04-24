import json
import sys
from typing import Optional

import click

from .config import Config
from .core import PromptSite
from .exceptions import PromptNotFoundError, PromptSiteError, StorageError

pass_promptsite = click.make_pass_decorator(PromptSite)


def get_promptsite() -> PromptSite:
    config = Config()
    config.load_config()
    return PromptSite(config.get_storage_backend())


@click.group()
@click.pass_context
def cli(ctx: click.Context) -> None:
    """promptsite CLI - Manage your prompts with version control"""
    if ctx.invoked_subcommand not in ["init", "commands"]:
        # Only validate configuration if we're not running init or commands
        try:
            ctx.obj = get_promptsite()
        except (FileNotFoundError, KeyError):
            click.echo(
                "Error: promptsite not initialized. Run 'promptsite init' first",
                err=True,
            )
            ctx.exit(1)
    else:
        # For init and commands, use temporary instance
        ctx.obj = None


@cli.command()
@click.option("--config", "-s", default=None, help="Configuration in JSON format")
def init(config: Optional[str]):
    """Initialize promptsite in the current directory"""
    pass


@cli.group()
def prompt():
    """Manage prompts"""
    pass


@prompt.command("register")
@click.argument("prompt_id")
@click.option("--content", "-c", help="Initial prompt content")
@click.option("--description", "-d", default="", help="Prompt description")
@click.option("--tags", "-t", multiple=True, help="Tags for the prompt")
@pass_promptsite
def prompt_register(
    ps: PromptSite,
    prompt_id: str,
    content: Optional[str],
    description: str,
    tags: tuple,
):
    """Register a new prompt"""
    pass


@prompt.command("get")
@click.argument("prompt_id")
@pass_promptsite
def prompt_get(ps: PromptSite, prompt_id: str):
    """Get prompt details"""
    pass


@prompt.command("list")
@pass_promptsite
def prompt_list(ps: PromptSite):
    """List all prompts"""
    pass


@prompt.command("delete")
@click.argument("prompt_id")
@click.option("--force", is_flag=True, help="Force deletion without confirmation")
@pass_promptsite
def prompt_delete(ps: PromptSite, prompt_id: str, force: bool):
    """Delete a prompt."""
    pass


@cli.group()
def version():
    """Manage prompt versions"""
    pass


@version.command("list")
@click.argument("prompt_id")
@pass_promptsite
def version_list(ps: PromptSite, prompt_id: str):
    """List versions for a prompt in a tree structure"""
    pass


@version.command("get")
@click.argument("prompt_id")
@click.argument("version_id")
@pass_promptsite
def version_get(ps: PromptSite, prompt_id: str, version_id: str):
    """Get specific version of a prompt"""
    pass


@version.command("add")
@click.argument("prompt_id")
@click.option("--content", "-c", help="New version content")
@pass_promptsite
def version_add(ps: PromptSite, prompt_id: str, content: Optional[str]):
    """Add new version to a prompt"""
    pass


@cli.group()
def run():
    """Manage prompt runs"""
    pass


@run.command("list")
@click.argument("prompt_id")
@click.argument("version_id")
@pass_promptsite
def list_runs(ps: PromptSite, prompt_id: str, version_id: str):
    """List all runs for a specific prompt version"""
    try:
        runs = ps.list_runs(prompt_id, version_id)
        if not runs:
            click.echo("No runs found")
            return

        for run in runs:
            click.echo(f"Run ID: {run.run_id}")
            click.echo(f"  Created: {run.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
            click.echo(f"  Execution time: {run.execution_time:.2f}s")
            if run.llm_config:
                click.echo(f"  LLM config: {run.llm_config}")
            click.echo("")
    except PromptSiteError as e:
        click.echo(f"Error: {str(e)}", err=True)


@run.command("get")
@click.argument("prompt_id")
@click.argument("version_id")
@click.argument("run_id")
@pass_promptsite
def get_run(ps: PromptSite, prompt_id: str, version_id: str, run_id: str):
    """Get details of a specific run"""
    pass


@prompt.command("last-run")
@click.argument("prompt_id")
@pass_promptsite
def get_last_run(ps: PromptSite, prompt_id: str):
    """Get the last run for a specific prompt version"""
    pass


@cli.command()
def commands():
    """List all available promptsite commands"""
    pass


@cli.command("sync-git")
@pass_promptsite
def sync_git(ps: PromptSite):
    """Synchronize changes with git remote repository."""
    pass


if __name__ == "__main__":
    cli(ctx=None)
