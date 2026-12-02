import math


def assess(customer, repayment):
    """Assess a fixed monthly repayment against the customer's finances.

    ``repayment`` may be a monthly amount or a mapping containing ``amount``
    and ``term_months``. For a numeric repayment, ``term_months`` must be in
    ``customer``. Income, non-discretionary expenditure, and contractual and
    statutory obligations are assessed monthly throughout the agreement.
    Missing or invalid assessment data results in a decline.
    """
    if not isinstance(customer, dict):
        return "DECLINED"

    if isinstance(repayment, dict):
        monthly_repayment = repayment.get("amount")
        term_months = repayment.get("term_months", customer.get("term_months"))
        if repayment.get("frequency", "monthly") != "monthly":
            return "DECLINED"
    else:
        monthly_repayment = repayment
        term_months = customer.get("term_months")

    def valid_number(value, *, positive=False):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            return False
        if not math.isfinite(value) or value < 0:
            return False
        return not positive or value > 0

    if not valid_number(monthly_repayment, positive=True):
        return "DECLINED"
    if (isinstance(term_months, bool) or not isinstance(term_months, int)
            or term_months <= 0):
        return "DECLINED"

    required_amounts = (
        "monthly_income",
        "monthly_non_discretionary_expenditure",
        "monthly_contractual_obligations",
        "monthly_statutory_obligations",
    )
    if any(not valid_number(customer.get(key)) for key in required_amounts):
        return "DECLINED"

    income = customer["monthly_income"]
    existing_costs = sum(customer[key] for key in required_amounts[1:])
    minimum_buffer = customer.get("minimum_monthly_buffer", 0)
    if not valid_number(minimum_buffer):
        return "DECLINED"

    # Check each month of the stated term. With no supported income or cost
    # projections, do not assume future capacity improves over current finances.
    for _ in range(term_months):
        remaining_after_obligations = income - existing_costs - monthly_repayment
        if remaining_after_obligations <= 0 or remaining_after_obligations < minimum_buffer:
            return "DECLINED"

    return "APPROVED"
