import csv
import mysql.connector

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "YOUR_MYSQL_PASSWORD",
    "database": "retail_etl",
}


def extract_and_transform(file_path):
    cleaned_rows = []
    seen_ids = set()
    skipped = 0

    with open(file_path, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            order_id = int(row["order_id"])
            customer = row["customer_name"].strip()
            qty = int(row["quantity"])
            price = float(row["unit_price"])

            # Data validation & deduplication rules
            if order_id in seen_ids or not customer or qty <= 0 or price <= 0:
                skipped += 1
                continue

            seen_ids.add(order_id)
            total_amount = round(qty * price, 2)
            cleaned_rows.append((
                order_id,
                customer,
                row["product"].strip(),
                row["category"].strip(),
                qty,
                price,
                total_amount,
                row["order_date"].strip(),
            ))

    print(
        f"Transform complete: {len(cleaned_rows)} valid rows | {skipped} invalid/duplicate rows dropped."
    )
    return cleaned_rows


def load_and_report(rows):
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    insert_query = """
        INSERT INTO clean_sales (order_id, customer_name, product, category, quantity, unit_price, total_amount, order_date)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
            quantity = VALUES(quantity),
            total_amount = VALUES(total_amount);
    """
    cursor.executemany(insert_query, rows)
    conn.commit()
    print(f"Loaded {cursor.rowcount} records into MySQL.")

    # Analytical SQL Query using aggregation & ranking
    report_query = """
        SELECT 
            category,
            COUNT(order_id) AS total_orders,
            SUM(quantity) AS units_sold,
            SUM(total_amount) AS revenue
        FROM clean_sales
        GROUP BY category
        ORDER BY revenue DESC;
    """
    cursor.execute(report_query)
    print("\n--- Category Revenue Report ---")
    for category, orders, units, revenue in cursor.fetchall():
        print(
            f"{category:<15} | Orders: {orders} | Units: {units} | Revenue: ₹{revenue:,.2f}"
        )

    cursor.close()
    conn.close()


if __name__ == "__main__":
    valid_data = extract_and_transform("raw_sales.csv")
    load_and_report(valid_data)
