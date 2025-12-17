import os
from dotenv import load_dotenv
import requests
import time
from rich.console import Console

console = Console()

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"

HEADERS = {
    "Authorization": f"Bearer {GROQ_API_KEY}",
    "Content-Type": "application/json"
}


MAX_RETRIES = 3
RETRY_DELAY = 5

def generate_readme(prompt: str, max_retries: int = MAX_RETRIES) -> str:
    if not GROQ_API_KEY:
        console.print("[red]Groq API key not found![/red]")
        raise RuntimeError("GROQ_API_KEY not found in environment variables")

    if not prompt:
        raise ValueError("Cannot generate README with empty prompt")

    payload = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.7,
        "max_tokens": 2048,
        "top_p": 0.95
    }

    for attempt in range(1, max_retries + 1):
        try:
            console.print(f"[cyan]Sending prompt to Groq API (Attempt {attempt}/{max_retries})...[/cyan]")
            response = requests.post(
                GROQ_API_URL,
                headers=HEADERS,
                json=payload,
                timeout=120
            )
            response.raise_for_status()
            result = response.json()


            if "choices" in result and len(result["choices"]) > 0:
                generated_text = result["choices"][0]["message"]["content"]
            else:
                raise RuntimeError(f"Unexpected API response format: {result}")

            if not generated_text:
                raise RuntimeError("API returned empty response")

            console.print(f"[green]✓ README generated successfully[/green] ({len(generated_text)} chars)")
            return generated_text

        except requests.exceptions.Timeout:
            console.print(f"[yellow]⚠️  Request timed out (attempt {attempt}/{max_retries})[/yellow]")
            if attempt < max_retries:
                console.print(f"[cyan]Retrying in {RETRY_DELAY} seconds...[/cyan]")
                time.sleep(RETRY_DELAY)
            else:
                raise RuntimeError("API request timed out after all retries")

        except requests.exceptions.RequestException as e:
            console.print(f"[red]Error calling Groq API:[/red] {e}")
            if attempt < max_retries:
                console.print(f"[cyan]Retrying in {RETRY_DELAY} seconds...[/cyan]")
                time.sleep(RETRY_DELAY)
            else:
                raise RuntimeError(f"API request failed after {max_retries} attempts: {e}")

    raise RuntimeError("Failed to generate README after all retries")
