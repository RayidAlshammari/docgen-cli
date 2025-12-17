import re
import requests
from rich.console import Console

console = Console()

def validate_url(url: str) -> bool:


    pattern = re.compile(
        r'^(https?:\/\/)?'  # http:// or https://
        r'([\da-z\.-]+)\.([a-z\.]{2,6})'  # domain
        r'([\/\w \.-]*)*\/?$'  # path
    )
    if not pattern.match(url):
        console.print(f"[red]Invalid URL format:[/red] {url}")
        raise ValueError(f"Invalid URL format: {url}")


    try:
        response = requests.head(url, allow_redirects=True, timeout=5)
        if response.status_code >= 400:
            console.print(f"[red]URL not reachable (status code {response.status_code}):[/red] {url}")
            raise ValueError(f"URL not reachable (HTTP {response.status_code}): {url}")
    except requests.RequestException as e:
        console.print(f"[red]Error reaching URL:[/red] {e}")
        raise ValueError(f"Error reaching URL: {e}")

    console.print(f"[green]✓ URL is valid and reachable[/green]")
    return True


def validate_language(choice: str) -> str:


    mapping = {"1": "EN", "2": "AR"}
    language = mapping.get(choice)
    if not language:
        console.print(f"[red]Invalid language choice:[/red] {choice}")
        raise ValueError(f"Invalid language choice: {choice}. Must be 1 (English) or 2 (Arabic)")

    console.print(f"[green]✓ Language selected:[/green] {language}")
    return language
