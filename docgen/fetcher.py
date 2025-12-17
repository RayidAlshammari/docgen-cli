import requests
from rich.console import Console

console = Console()

def fetch_documentation(url: str) -> str:


    try:
        console.print(f"[cyan]Fetching content from:[/cyan] {url}")

        response = requests.get(url, timeout=10)
        response.raise_for_status()


        content_type = response.headers.get("Content-Type", "")
        if "text/html" not in content_type:
            console.print(f"[red]Unsupported content type:[/red] {content_type}")
            raise RuntimeError(f"Unsupported content type: {content_type}. Expected text/html")

        console.print(f"[green]✓ Content fetched successfully[/green] ({len(response.text)} chars)")
        return response.text

    except requests.exceptions.RequestException as e:
        console.print(f"[red]Error fetching documentation:[/red] {e}")
        raise RuntimeError(f"Failed to fetch documentation: {e}")
