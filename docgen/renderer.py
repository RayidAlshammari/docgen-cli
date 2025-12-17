from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse
import re
from rich.console import Console

console = Console()

OUTPUT_DIR = Path("output")


def extract_filename_from_url(url: str) -> str:


    parsed = urlparse(url)

    path = parsed.path.strip('/')

    if not path:
        domain = parsed.netloc.replace('www.', '')
        filename = domain.split('.')[0]
    else:
        parts = [p for p in path.split('/') if p]
        filename = parts[-1] if parts else 'documentation'

    filename = re.sub(r'[^\w\-]', '-', filename)
    filename = re.sub(r'-+', '-', filename)
    filename = filename.strip('-')

    if not filename:
        filename = 'documentation'

    return f"{filename}.md"

def save_readme(content: str, filename: str = None, source_url: str = None, language: str = None):

    if not content:
        console.print("[red]No content to save![/red]")
        raise ValueError("Cannot save empty content")

    OUTPUT_DIR.mkdir(exist_ok=True)

    if filename is None and source_url:
        filename = extract_filename_from_url(source_url)
    elif filename is None:
        filename = "README.md"

    filepath = OUTPUT_DIR / filename

    console.print(f"[cyan]Saving README to {filepath}...[/cyan]")

    metadata_lines = []

    if source_url:
        metadata_lines.append(f"**Source URL:** {source_url}")

    if language:
        lang_name = "English" if language == "EN" else "العربية"
        metadata_lines.append(f"**Language:** {lang_name}")

    metadata_lines.append(f"**Generated on:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    metadata = "\n".join(metadata_lines)
    if metadata:
        metadata = f"{metadata}\n\n---\n\n"

    try:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(metadata + content)
        console.print(f"[green]✓ README saved successfully![/green] -> {filepath}")
    except Exception as e:
        console.print(f"[red]Failed to save README:[/red] {e}")
        raise RuntimeError(f"Failed to save README: {e}")
