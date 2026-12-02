def save_status(db, customer):
    # Keep the status store limited to the fields needed for its purpose.
    db[:] = [
        {key: entry[key] for key in ("application_id", "status")}
        for entry in db
        if isinstance(entry, dict)
        and "application_id" in entry
        and "status" in entry
    ]
    db.append({"application_id": customer["application_id"], "status": customer["status"]})
