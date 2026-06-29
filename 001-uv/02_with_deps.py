# /// script
# requires-python = ">=3.8"
# dependencies = [
#   "httpx",
#   "rich",
# ]
# ///

import httpx
from rich.console import Console

def main():
    console = Console()
    response = httpx.get("https://httpbin.org/get")
    console.print("[bold green]Status:[/bold green]", response.status_code)
    console.print("[bold blue]Response JSON:[/bold blue]")
    console.print(response.json())

if __name__ == "__main__":
    main()
