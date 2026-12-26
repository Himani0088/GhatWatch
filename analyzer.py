def get_risk_level(flow, past_flows):
    if not past_flows:
        raise ValueError("Need past flows to compare with")

    lower_days = 0
    for past_flow in past_flows:
        if past_flow < flow:
            lower_days += 1

    share = lower_days / len(past_flows)
    if share >= 0.98:
        return "High"
    if share >= 0.90:
        return "Watch"
    return "Normal"