import json

RATES_JSON = '{"standard": 2.5, "evening": 1.5, "weekend": 3.0}'

@profile
def build_fee_report(tickets, lost_tickets):
    lines = []
    lost = set(lost_tickets)
    rates = json.loads(RATES_JSON)
    for ticket_id, minutes, kind in tickets:
        if ticket_id in lost:
            lines.append(f"{ticket_id}: lost ticket, flat fee 40.00")
            continue
        rate = rates[kind]
        fee = round(minutes / 60 * rate, 2)
        lines.append(f"{ticket_id}: {fee:.2f}")
    return lines

kinds = ["standard", "evening", "weekend"]
tickets = [(f"T{i:05d}", 15 + i % 400, kinds[i % 3]) for i in range(30_000)]
lost_tickets = [f"T{i:05d}" for i in range(0, 30_000, 10)]
report = build_fee_report(tickets, lost_tickets)
print(len(report), report[1])
