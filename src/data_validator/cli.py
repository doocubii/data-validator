"""Console script for data_validator."""

import typer
from rich.console import Console

from data_validator import utils

app = typer.Typer()
console = Console()


@app.command()
def main():
    """Console script for data_validator."""
    console.print("Replace this message by putting your code into "
               "data_validator.cli.main")
    console.print("See Typer documentation at https://typer.tiangolo.com/")
    utils.do_something_useful()


if __name__ == "__main__":
    app()
