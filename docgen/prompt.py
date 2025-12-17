from pathlib import Path
from rich.console import Console

console = Console()

TEMPLATES = {
    "EN": Path("prompts/en.txt"),
    "AR": Path("prompts/ar.txt")
}

def load_template(language: str) -> str:
    """
    Loads prompt template for the specified language.
    Raises FileNotFoundError if template doesn't exist.
    """
    template_file = TEMPLATES.get(language)
    if not template_file or not template_file.exists():
        console.print(f"[red]Prompt template not found for language {language}![/red]")
        raise FileNotFoundError(f"Prompt template not found: {template_file}")

    console.print(f"[green]✓ Template loaded for {language}[/green]")
    return template_file.read_text(encoding="utf-8")

def build_prompt(structured_content: str, language: str) -> str:
    """
    Builds a prompt for the LLM by combining template and content.
    Raises ValueError if content is empty.
    """
    if not structured_content:
        raise ValueError("Cannot build prompt with empty content")

    template = load_template(language)
    prompt = template.replace("{language}", language).replace("{content}", structured_content)

    console.print(f"[green]✓ Prompt built successfully[/green] ({len(prompt)} chars)")
    return prompt
