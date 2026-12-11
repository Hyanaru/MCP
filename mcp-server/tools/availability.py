"""Availability tools for the fictional visit calendar."""

from app import mcp
from db import run_query
from tools.utils import check_date


@mcp.tool()
def list_open_days(start_date: str, end_date: str):
    """List open visit days between two dates (YYYY-MM-DD)."""
    error = check_date(start_date) or check_date(end_date)
    if error:
        return {"error": error}
    return run_query(
        """
        SELECT DATE_FORMAT(visit_date, '%Y-%m-%d') AS visit_date, is_open
        FROM visit_days
        WHERE visit_date BETWEEN %s AND %s
        ORDER BY visit_date
        """,
        [start_date, end_date],
    )


@mcp.tool()
def slots_for_date(date: str):
    """Return the morning and afternoon capacity for one visit date."""
    error = check_date(date)
    if error:
        return {"error": error}
    return run_query(
        """
        SELECT s.label,
               s.capacity,
               s.seats_taken,
               s.capacity - s.seats_taken AS seats_remaining
        FROM visit_slots s
        JOIN visit_days d ON d.id = s.day_id
        WHERE d.visit_date = %s
        ORDER BY CASE s.label WHEN 'morning' THEN 1 ELSE 2 END
        """,
        [date],
    )
