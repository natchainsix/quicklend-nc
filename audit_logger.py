def audit(log, customer, event):
    if "application_id" not in customer:
        raise ValueError("customer must include application_id")
    log.append({"application_id": customer["application_id"], "event": event})
