import csv

file_path = r"D:\projects\olist-ecommerce-analysis\data\raw\olist_order_reviews_dataset.csv"

with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.reader(file)

    header = next(reader)

    print("CSV HEADERS:")
    print(header)
    print("\nExpected columns:", len(header))

    total_rows = 0
    invalid_rows = 0

    for row_number, row in enumerate(reader, start=2):
        total_rows += 1

        if len(row) != len(header):
            invalid_rows += 1

            if invalid_rows <= 10:
                print(f"\nProblem at row {row_number}")
                print("Number of columns:", len(row))
                print(row)

    print("\n----- SUMMARY -----")
    print("Total records:", total_rows)
    print("Invalid records:", invalid_rows)