from rich.console import Console

console = Console()


MAX_CHUNK_SIZE = 4000

def chunk_content(content: str, max_size: int = MAX_CHUNK_SIZE) -> list[str]:


    if not content:
        raise ValueError("Cannot chunk empty content")


    if len(content) <= max_size:
        console.print(f"[green]Content size OK[/green] ({len(content)} chars, no chunking needed)")
        return [content]

    console.print(f"[yellow]Content too long ({len(content)} chars), splitting into chunks...[/yellow]")

    chunks = []
    lines = content.split('\n')
    current_chunk = []
    current_size = 0

    for line in lines:
        line_size = len(line) + 1


        if current_size + line_size > max_size and current_chunk:
            chunk_text = '\n'.join(current_chunk)
            chunks.append(chunk_text)
            console.print(f"[cyan]  - Chunk {len(chunks)}: {len(chunk_text)} chars[/cyan]")


            if line.startswith('#'):
                current_chunk = [line]
                current_size = line_size
            else:
                last_heading = None
                for prev_line in reversed(current_chunk):
                    if prev_line.startswith('#'):
                        last_heading = prev_line
                        break

                if last_heading:
                    current_chunk = [last_heading, line]
                    current_size = len(last_heading) + 1 + line_size
                else:
                    current_chunk = [line]
                    current_size = line_size
        else:
            current_chunk.append(line)
            current_size += line_size


    if current_chunk:
        chunk_text = '\n'.join(current_chunk)
        chunks.append(chunk_text)
        console.print(f"[cyan]  - Chunk {len(chunks)}: {len(chunk_text)} chars[/cyan]")

    console.print(f"[green]✓ Content split into {len(chunks)} chunks[/green]")
    return chunks


def merge_results(results: list[str]) -> str:
    
    

    if not results:
        raise ValueError("Cannot merge empty results")

    if len(results) == 1:
        return results[0]

    console.print(f"[cyan]Merging {len(results)} README chunks...[/cyan]")

    merged = "\n\n---\n\n".join(results)

    import re
    merged = re.sub(r'\n{3,}', '\n\n', merged)

    console.print(f"[green]✓ Chunks merged into final README[/green] ({len(merged)} chars)")
    return merged
