"""
This module defines the color and symbol theme for the console application.
"""

# ANSI Color Codes
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
BOLD = "\033[1m"
RESET = "\033[0m"

# UI Symbols
SUCCESS = "[+]"
ERROR = "[X]"
STATUS_COMPLETE = "[X]"
STATUS_PENDING = "[ ]"
PRIORITY_HIGH = "(H)"
PRIORITY_MEDIUM = "(M)"
PRIORITY_LOW = "(L)"
RECURRENCE = "[R]"
DUE_DATE = "[@]"

# Feature Flags
COLORS_ENABLED = True # Set to False to disable colors for terminals that don't support them
