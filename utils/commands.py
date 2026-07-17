from rich.console import Console

console = Console()


def welcome():
    console.print("\n[bold green]PROJECT MANAGEMENT SYSTEM[/bold green]\n")


def menu():
    console.print("1. Create User")
    console.print("2. List Users")
    console.print("3. Exit")