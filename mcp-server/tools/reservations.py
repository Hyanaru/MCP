"""Reservation summaries. The demo rows use group labels, not contact details."""

from app import mcp
from db import run_query
from tools.utils import check_date


@mcp.tool()
def reservations_for_date(date: str):
    """List reservation codes, group labels, sizes, and status for a date."""
    error = check_date(date)
    if error:
        return {"error": error}
    return run_query(
        """
        SELECT r.reference_code, r.party_label, r.party_size, r.status, s.label AS slot
        FROM reservations r
        JOIN visit_slots s ON s.id = r.slot_id
        JOIN visit_days d ON d.id = s.day_id
        WHERE d.visit_date = %s
        ORDER BY r.reference_code
        """,
        [date],
    )


@mcp.tool()
def reservation_counts(date: str):
    """Count reservations on a date, grouped by status."""
    error = check_date(date)
    if error:
        return {"error": error}
    return run_query(
        """
        SELECT r.status, COUNT(*) AS total
        FROM reservations r
        JOIN visit_slots s ON s.id = r.slot_id
        JOIN visit_days d ON d.id = s.day_id
        WHERE d.visit_date = %s
        GROUP BY r.status
        ORDER BY r.status
        """,
        [date],
    )
