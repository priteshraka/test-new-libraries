def route_ticket(intent):
    routing_table = {
        "refund":"Billing Team",
        "outage": "Infra_OnCall",
        "login": "identity_support"}
    clean_intent = intent.strip().lower()
    assigned_team = routing_table.get(clean_intent,"General")
    return assigned_team

result = route_ticket("  outage")
print("result is ", result)