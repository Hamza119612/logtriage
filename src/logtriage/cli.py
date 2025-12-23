import typer
from rich import print
from .pipeline import run_pipeline

app = typer.Typer()

@app.command()
def main(
    input: str = typer.Option(..., "--input", "-i", help="Input log file path"),
    out: str = typer.Option("./out", "--out", "-o", help="Output directory"),
    service: str = typer.Option(None, "--service", help="Service name"),
    env: str = typer.Option(None, "--env", help="Environment name"),
    since: str = typer.Option(None, "--since", help="Start time (YYYY-MM-DD or ISO)"),
    until: str = typer.Option(None, "--until", help="End time (YYYY-MM-DD or ISO)"),
    llm_provider: str = typer.Option("none", "--llm-provider", help="LLM provider", show_choices=True, case_sensitive=False),
    ollama_model: str = typer.Option("llama3", "--ollama-model", help="Ollama model"),
    max_clusters: int = typer.Option(8, "--max-clusters", help="Max clusters"),
    max_samples: int = typer.Option(5, "--max-samples", help="Max samples"),
):
    try:
        run_pipeline(
            input_path=input,
            output_dir=out,
            service=service,
            env=env,
            since=since,
            until=until,
            llm_provider=llm_provider,
            ollama_model=ollama_model,
            max_clusters=max_clusters,
            max_samples=max_samples,
        )
    except Exception as e:
        print(f"[red]Error:[/red] {e}")
        raise typer.Exit(code=1)
