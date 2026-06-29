# /// script
# requires-python = "==3.11.*"
# dependencies = [
#   "httpx==0.27.0",
#   "rich==13.7.1",
# ]
# ///

import httpx
from rich.console import Console
from rich.table import Table
import sys

def main():
    console = Console()

    table = Table(title="Runtime Info")
    table.add_column("Key", style="cyan")
    table.add_column("Value", style="magenta")
    table.add_row("Python version", sys.version)
    table.add_row("httpx version", httpx.__version__)
    console.print(table)

    response = httpx.get("https://httpbin.org/get")
    console.print(f"\n[bold green]GET httpbin.org/get → {response.status_code}[/bold green]")

if __name__ == "__main__":
    main()
