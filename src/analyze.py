import json
import csv
import pandas as pd

from client import Client
from sale import Sale
from client_collection import ClientCollection
from sales_collection import SalesCollection


def load_clients():
    with open("data/clients.json") as f:
        data = json.load(f)

    clients = []

    for c in data:
        clients.append(
            Client(
                c["client_id"],
                c["name"],
                c["country"],
                c["signup_date"]
            )
        )

    return clients


def load_sales():
    sales = []

    with open("data/sales.csv") as f:
        reader = csv.DictReader(f)

        for row in reader:
            sales.append(
                Sale(
                    int(row["sale_id"]),
                    int(row["client_id"]),
                    row["product"],
                    row["category"],
                    float(row["amount"]),
                    row["date"]
                )
            )

    return sales


def main():

    clients = load_clients()
    sales = load_sales()

    client_collection = ClientCollection(clients)
    sales_collection = SalesCollection(sales)

    total_clients = len(clients)
    total_sales = len(sales)

    total_revenue = sum(s.amount for s in sales)

    client_results = []

    for client in clients:

        total_spent = sales_collection.total_amount_by_client(client.client_id)
        sale_count = len(sales_collection.sales_by_client(client.client_id))

        average_sale = 0
        if sale_count > 0:
            average_sale = total_spent / sale_count

        client_results.append({
            "client_id": client.client_id,
            "name": client.name,
            "total_spent": total_spent,
            "sale_count": sale_count,
            "average_sale": average_sale
        })

    report = {
        "summary": {
            "total_clients": total_clients,
            "total_sales": total_sales,
            "total_revenue": total_revenue
        },
        "clients": client_results
    }

    with open("report.json", "w") as f:
        json.dump(report, f, indent=4)


if __name__ == "__main__":
    main()