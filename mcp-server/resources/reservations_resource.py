"""Latest reservations as an MCP resource."""

import json

from app import mcp
from db import run_query


@mcp.resource("reservations://latest")
def latest_reservations():
    """Return the latest fictional reservations as JSON."""
    rows = run_query(
        """
        SELECT r.reference_code, r.party_label, r.party_size, r.status,
               s.label AS slot, DATE_FORMAT(d.visit_date, '%Y-%m-%d') AS visit_date
        FROM reservations r
        JOIN visit_slots s ON s.id = r.slot_id
        JOIN visit_days d ON d.id = s.day_id
        ORDER BY r.id DESC
        LIMIT 10
        """
    )
    return json.dumps(rows)
