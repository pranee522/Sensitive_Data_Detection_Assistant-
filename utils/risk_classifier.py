def classify_risk(results):

    high_risk = [
        "Aadhaar",
        "PAN",
        "Credit Card",
        "Password",
        "API Key",
        "Bank Account"
    ]

    medium_risk = [
        "Email",
        "Phone",
        "Employee ID",
        "IFSC"
    ]

    high_count = 0
    medium_count = 0

    for item in high_risk:
        if results.get(item):
            high_count += len(results[item])

    for item in medium_risk:
        if results.get(item):
            medium_count += len(results[item])

    if high_count > 0:
        return "🔴 HIGH RISK"

    elif medium_count > 0:
        return "🟡 MEDIUM RISK"

    else:
        return "🟢 LOW RISK"