def agreement_step(
    explanation_complete,
    questions_offered,
    further_information_advice_given,
    applicable_matters_explained,
    oral_delivery_requirements_met,
):
    if not all((
        explanation_complete,
        questions_offered,
        further_information_advice_given,
        applicable_matters_explained,
        oral_delivery_requirements_met,
    )):
        return "CONTINUE_EXPLANATION"
    return "SIGN_NOW"
