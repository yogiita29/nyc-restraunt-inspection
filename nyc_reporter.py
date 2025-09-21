# nyc_reporter.py
import sqlite3

def generate_nyc_report():
    """Connect to the database and generate a report on low-score inspections."""
    database_file = 'nyc_inspections.db'

    sql_query = """
    SELECT DISTINCT
        DBA,
        SCORE,
        "INSPECTION DATE"
    FROM
        inspection
    WHERE
        SCORE > 28
    ORDER BY
        SCORE DESC;
    """

    try:
        # Use context manager for cleaner connection handling
        with sqlite3.connect(database_file) as conn:
            cursor = conn.cursor()

            # Execute the query
            cursor.execute(sql_query)

            # Fetch all results
            results = cursor.fetchall()

            # Print report header
            print("\n--- NYC Restaurant Health Inspection Report ---")
            print(f"Total inspections with low scores in the last 6 months: {len(results)}\n")

            if results:
                print("Top 20 inspections with the highest (worst) scores:")
                print("-" * 70)
                print(f"{'Restaurant Name':<45} | {'Score':<8} | {'Date':<15}")
                print("-" * 70)
                for row in results[:20]:
                    dba_name, score, date = row
                    print(f"{dba_name:<45} | {score:<8} | {date:<15}")
                print("-" * 70)
            else:
                print("No low-score inspections found in the last six months.")

    except sqlite3.Error as e:
        print(f"Database error: {e}")

if __name__ == "__main__":
    generate_nyc_report()
