def grade(prediction, answer):
    if prediction == answer:
        return 1.0
    elif prediction in ["support", "sales"]:
        return 0.5
    else:
        return 0.0