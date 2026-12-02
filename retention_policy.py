from datetime import date, datetime, timedelta

# Retain status-cache entries for 30 days to support recent status lookups.
RETENTION_DAYS = 30


def purge(records, today):
    cutoff = today - timedelta(days=RETENTION_DAYS)
    retained = []

    for record in records:
        updated_at = record.get("updated_at")
        try:
            if isinstance(updated_at, datetime):
                updated_at = updated_at.date()
            elif isinstance(updated_at, str):
                updated_at = date.fromisoformat(updated_at)
        except ValueError:
            continue

        # Keep entries up to and including the retention boundary; discard
        # entries without a usable update date because their age is unknown.
        if isinstance(updated_at, date) and updated_at >= cutoff:
            retained.append(record)

    return retained
