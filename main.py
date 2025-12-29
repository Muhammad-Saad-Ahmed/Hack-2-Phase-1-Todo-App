"""
Main entry point for the Todo application.
"""
from src.cli.todo_app import TodoApp


def main():
    """
    Main function to start the Todo application.
    """
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()