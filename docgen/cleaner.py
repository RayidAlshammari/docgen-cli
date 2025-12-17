from bs4 import BeautifulSoup
from rich.console import Console

console = Console()

def clean_content(raw_html: str) -> str:


    if not raw_html:
        console.print("[red]No content to clean![/red]")
        raise ValueError("Cannot clean empty content")

    console.print("[cyan]Cleaning and structuring content...[/cyan]")

    try:
        soup = BeautifulSoup(raw_html, "html.parser")


        for tag in soup(["nav", "footer", "script", "style", "aside"]):
            tag.decompose()


        structured_content = []


        for heading in soup.find_all(["h1", "h2", "h3", "h4"]):
            text = heading.get_text(strip=True)
            if text:
                structured_content.append(f"# {text}")


        for p in soup.find_all("p"):
            text = p.get_text(strip=True)
            if text:
                structured_content.append(text)

        for code in soup.find_all("pre"):
            code_text = code.get_text(strip=True)
            if code_text:
                structured_content.append(f"```\n{code_text}\n```")


        final_content = "\n\n".join(structured_content)

        if not final_content:
            raise ValueError("No useful content found after cleaning HTML")

        console.print(f"[green]✓ Content cleaned and structured[/green] ({len(final_content)} chars)")
        return final_content

    except Exception as e:
        console.print(f"[red]Error cleaning content:[/red] {e}")
        raise RuntimeError(f"Failed to clean content: {e}")
