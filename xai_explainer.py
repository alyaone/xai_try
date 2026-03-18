def generate_feature_explanation(before, after):
    explanation = []

    for key in before:
        delta = after[key] - before[key]

        if delta > 0:
            explanation.append(f"+ {key} improved ({delta})")
        elif delta < 0:
            explanation.append(f"- {key} decreased ({delta})")

    if not explanation:
        return "No major positional feature changed."

    return "\n".join(explanation)