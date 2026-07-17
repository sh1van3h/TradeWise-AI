def calculate_risk_score(data):
    score = 0

    if data.age < 30:
        score += 15
    elif data.age < 50:
        score += 10
    else:
        score += 5

    experience_scores = {
        "0": 5,
        "1-3": 10,
        "3-7": 15,
        "7+": 20,
    }

    score += experience_scores[data.investing_experience]

    loss_scores = {
        "sell_everything": 5,
        "sell_some": 10,
        "hold": 20,
        "buy_more": 25,
    }

    score += loss_scores[data.loss_tolerance]

    horizon_scores = {
        "<1": 5,
        "1-3": 10,
        "3-5": 15,
        "5+": 20,
    }

    score += horizon_scores[data.investment_horizon]

    goal_scores = {
        "capital_preservation": 5,
        "regular_income": 10,
        "balanced_growth": 15,
        "maximum_growth": 20,
    }

    score += goal_scores[data.investment_goal]

    percentage_scores = {
        "<10": 5,
        "10-25": 10,
        "25-40": 15,
        "40+": 20,
    }

    score += percentage_scores[data.investment_percentage]

    trading_scores = {
        "none": 5,
        "mutual_funds": 10,
        "stocks": 15,
        "futures": 20,
    }

    score += trading_scores[data.trading_experience]

    maximum_score = 140

    normalized_score = int(
        (score / maximum_score) * 100
    )

    if normalized_score <= 35:
        risk_level = "Low"
    elif normalized_score <= 70:
        risk_level = "Medium"
    else:
        risk_level = "High"

    return {
        "risk_score": normalized_score,
        "risk_level": risk_level
    }