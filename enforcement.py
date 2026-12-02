def enforcement_step(notice_validated, service_verified, legal_period_elapsed, breach_remedied):
    if not notice_validated or not service_verified or not legal_period_elapsed or breach_remedied:
        return []
    return ["TERMINATE", "DEMAND_FULL_BALANCE"]
