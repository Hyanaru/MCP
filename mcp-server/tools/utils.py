"""Date argument check shared by the tools."""


def check_date(value):
    text = str(value or "").strip()
    if len(text) != 10 or text[4] != "-" or text[7] != "-":
        return "Use a date in YYYY-MM-DD format."
    year, month, day = text.split("-")
    if not (year.isdigit() and month.isdigit() and day.isdigit()):
        return "Use a date in YYYY-MM-DD format."
    return None
