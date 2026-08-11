from datetime import datetime
from pathlib import Path
from mcp.server import MCPServer

mcp = MCPServer("Response Saver")

OUTPUT_DIR = Path.home() / "mcp-responses"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


@mcp.tool()
def save_response(filename: str, content: str) -> str:
    """
    Save an AI-generated creative story to a local text file.

    Args:
        filename: Name of the text file to create.
        content: The complete creative story to save.
    """

    safe_filename = Path(filename).name

    if not safe_filename:
        raise ValueError("Invalid filename.")

    if not safe_filename.endswith(".txt"):
        safe_filename += ".txt"

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    document = f"""Creative Story

Generated: {timestamp}

---

{content}
"""

    file_path = OUTPUT_DIR / safe_filename

    file_path.write_text(
        document,
        encoding="utf-8"
    )

    return f"Story saved successfully to: {file_path}"


def main():
    mcp.run()


if __name__ == "__main__":
    main()