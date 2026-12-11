"""Reusable prompt for a visit day."""

from app import mcp


@mcp.prompt()
def visit_summary(date: str):
    """Ask for a short summary of visits on a date. Argument: date."""
    return (
        f"Summarize the fictional visits on {date}. "
        "Count the reservations, name the open slots, and state the remaining places. "
        "Do not invent visitor contact details."
    )
