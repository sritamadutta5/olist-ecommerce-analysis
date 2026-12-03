import psycopg2
import getpass
file_path = (
    r"D:\projects\olist-ecommerce-analysis"
    r"\data\raw\olist_order_reviews_dataset.csv"
)
password = getpass.getpass("Enter PostgreSQL password: ")
try:
    connection = psycopg2.connect(
        host="localhost",
        database="olist",
        user="postgres",
        password=password,
        port="5432"
    )
    cursor = connection.cursor()
    # Clear any partially imported records
    cursor.execute("TRUNCATE TABLE public.order_reviews;")
    # Import CSV using PostgreSQL COPY
    with open(file_path, "r", encoding="utf-8", newline="") as file:
        cursor.copy_expert(
            """
            COPY public.order_reviews (
                review_id,
                order_id,
                review_score,
                review_comment_title,
                review_comment_message,
                review_creation_date,
                review_answer_timestamp
            )
            FROM STDIN
            WITH (
                FORMAT CSV,
                HEADER TRUE,
                DELIMITER ',',
                QUOTE '"',
                ESCAPE '"',
                ENCODING 'UTF8'
            );
            """,
            file
        )

    connection.commit()

    cursor.execute(
        "SELECT COUNT(*) FROM public.order_reviews;"
    )

    count = cursor.fetchone()[0]

    print("Import successful!")
    print("Total review records:", count)

except Exception as error:
    if "connection" in locals():
        connection.rollback()
    print("Import failed:", error)

finally:
    if "connection" in locals():
        cursor.close()
        connection.close()
