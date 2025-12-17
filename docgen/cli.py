import typer
from rich.console import Console
from docgen.validator import validate_url, validate_language
from docgen.fetcher import fetch_documentation
from docgen.cleaner import clean_content
from docgen.chunker import chunk_content, merge_results
from docgen.prompt import build_prompt
from docgen.llm import generate_readme
from docgen.renderer import save_readme

console = Console()
app = typer.Typer(help="DocGen CLI - Generate README.md from any documentation URL using LLM")

@app.command()
def main():

    console.print("[bold green]Welcome to DocGen CLI![/bold green]")

    try:
        # Step 1: Ask for documentation URL
        url = typer.prompt("Enter the documentation URL")
        # Validate URL format and accessibility (raises ValueError if invalid)
        validate_url(url)

        # Step 2: Ask for preferred explanation language
        console.print("Select explanation language:")
        console.print("1️⃣ English")
        console.print("2️⃣ Arabic")
        lang_choice = typer.prompt("Enter 1 or 2")
        # Validate language choice (raises ValueError if invalid)
        language = validate_language(lang_choice)

        # Step 3: Fetch the documentation content (raises RuntimeError if fails)
        raw_content = fetch_documentation(url)

        # Step 4: Clean & structure content (raises RuntimeError if fails)
        structured_content = clean_content(raw_content)

        # Step 5: Chunk content if too long
        chunks = chunk_content(structured_content)

        # Step 6: Generate README for each chunk
        readme_parts = []
        for i, chunk in enumerate(chunks, 1):
            console.print(f"[cyan]Processing chunk {i}/{len(chunks)}...[/cyan]")
            # Build prompt for this chunk
            prompt = build_prompt(chunk, language)
            # Generate README for this chunk
            readme_part = generate_readme(prompt)
            readme_parts.append(readme_part)

        # Step 7: Merge results if multiple chunks
        if len(readme_parts) > 1:
            readme_markdown = merge_results(readme_parts)
        else:
            readme_markdown = readme_parts[0]

        # Step 8: Save output file with dynamic filename (raises RuntimeError if fails)
        save_readme(readme_markdown, filename=None, source_url=url, language=language)
        console.print("[bold green]✅ README has been saved in output/ directory![/bold green]")

    except (ValueError, RuntimeError, FileNotFoundError) as e:
        console.print(f"[bold red]❌ Error:[/bold red] {e}")
        raise typer.Exit(code=1)
    except KeyboardInterrupt:
        console.print("\n[yellow]⚠️  Process interrupted by user[/yellow]")
        raise typer.Exit(code=130)
    except Exception as e:
        console.print(f"[bold red]❌ Unexpected error:[/bold red] {e}")
        raise typer.Exit(code=1)

if __name__ == "__main__":
    app()
