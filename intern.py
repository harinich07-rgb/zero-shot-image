orders = [
    {"customer": "Alice", "amount": 40, "status": "paid"},
    {"customer": "Bob",   "amount": 25, "status": "paid"},
    {"customer": "Alice", "amount": 60, "status": "refunded"},
    {"customer": "Bob",   "amount": 15, "status": "paid"},
    {"customer": "Carol", "amount": 30, "status": "paid"},
]

def summarise(orders):
    """Summarize paid orders by total revenue and per-customer average."""

    total = 0
    customer_totals = {}
    customer_counts = {}

    for order in orders:
        # Ignore refunded or unpaid orders
        if order["status"] != "paid":
            continue

        total += order["amount"]

        customer = order["customer"]
        customer_totals[customer] = customer_totals.get(customer, 0) + order["amount"]
        customer_counts[customer] = customer_counts.get(customer, 0) + 1

    if total == 0:
        print("No paid orders found")
        return

    print(f"Total revenue: ${total}")
    print("\nAverage order value per customer:")

    for customer in sorted(customer_totals):
        average = customer_totals[customer] / customer_counts[customer]
        print(f"  {customer}: ${average:.2f}")

summarise(orders)
