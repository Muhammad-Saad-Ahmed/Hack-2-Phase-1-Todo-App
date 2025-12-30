import src.cli.theme as theme
from datetime import date
from src.models.task import Priority

# Helper to apply styling conditionally
def _apply_style(text: str, color_code: str = "", symbol: str = "") -> str:
    """Applies ANSI styling and/or a symbol if colors are enabled."""
    return f"{color_code}{symbol}{text}{theme.RESET}" if theme.COLORS_ENABLED else f"{symbol}{text}"

def render_header(title: str):
    """
    Renders a styled header.
    """
    print(f"\n{theme.CYAN}{theme.BOLD}[ {title.upper()} ]{theme.RESET}")
    print("-" * (len(title) + 4))

def render_success(message: str):
    """
    Renders a success message.
    """
    print(_apply_style(f" Success: {message}", theme.GREEN, theme.SUCCESS))

def render_error(message: str):
    """
    Renders an error message.
    """
    print(_apply_style(f" Error: {message}", theme.RED, theme.ERROR))

def render_task_list(tasks: list):
    """
    Renders a list of tasks in a formatted table with styling.
    """
    if not tasks:
        print("No tasks to show.") # Using print here for simplicity, can be changed to render_info
        return

    # Define column widths
    ID_WIDTH = 4
    STATUS_WIDTH = 7
    PRIORITY_WIDTH = 10
    DUE_DATE_WIDTH = 12
    TITLE_WIDTH = 30
    TAGS_WIDTH = 25
    RECURRENCE_WIDTH = 5

    # Print header
    header = (
        f"{'ID':<{ID_WIDTH}} | "
        f"{'Status':<{STATUS_WIDTH}} | "
        f"{'Prio':<{PRIORITY_WIDTH}} | "
        f"{'Due Date':<{DUE_DATE_WIDTH}} | "
        f"{'Title':<{TITLE_WIDTH}} | "
        f"{'Tags':<{TAGS_WIDTH}} | "
        f"{'Recur':<{RECURRENCE_WIDTH}}"
    )
    print(header)
    print("-" * len(header))

    for task in tasks:
        # Status styling
        status_symbol = theme.STATUS_COMPLETE if task.completed else theme.STATUS_PENDING
        status_text = _apply_style(status_symbol, theme.GREEN if task.completed else "")
        
        # Priority styling
        prio_color = ""
        prio_symbol = ""
        if task.priority == theme.Priority.HIGH:
            prio_color = theme.RED
            prio_symbol = theme.PRIORITY_HIGH
        elif task.priority == theme.Priority.MEDIUM:
            prio_color = theme.YELLOW
            prio_symbol = theme.PRIORITY_MEDIUM
        elif task.priority == theme.Priority.LOW:
            prio_symbol = theme.PRIORITY_LOW
        priority_text = _apply_style(f"({prio_symbol})", prio_color)

        # Due Date styling
        due_date_text = "N/A"
        due_date_color = ""
        due_date_symbol = ""
        if task.due_date:
            due_date_text = task.due_date.strftime("%d-%b-%y")
            if task.due_date < date.today():
                due_date_color = theme.YELLOW # Overdue
                due_date_symbol = theme.DUE_DATE
            else:
                due_date_symbol = theme.DUE_DATE
        due_date_display = _apply_style(due_date_text, due_date_color, due_date_symbol)
        
        # Recurrence styling
        recurrence_display = _apply_style(theme.RECURRENCE, theme.CYAN) if task.recurrence_rule else ""

        # Truncate Title
        title_display = task.title
        if len(title_display) > TITLE_WIDTH:
            title_display = title_display[:TITLE_WIDTH-3] + "..."

        # Truncate Tags
        tags_display = ", ".join(task.tags)
        if len(tags_display) > TAGS_WIDTH:
            tags_display = tags_display[:TAGS_WIDTH-3] + "..."
        
        row = (
            f"{task.id:<{ID_WIDTH}} | "
            f"{status_text:<{STATUS_WIDTH + len(theme.RESET) + (len(theme.GREEN) if task.completed else 0)}} | "
            f"{priority_text:<{PRIORITY_WIDTH + len(theme.RESET) + len(prio_color)}} | "
            f"{due_date_display:<{DUE_DATE_WIDTH + len(theme.RESET) + len(due_date_color) + len(due_date_symbol)}} | "
            f"{title_display:<{TITLE_WIDTH}} | "
            f"{tags_display:<{TAGS_WIDTH}} | "
            f"{recurrence_display:<{RECURRENCE_WIDTH}}"
        )
        print(row)
    print("-" * len(header)) # Separator after list

