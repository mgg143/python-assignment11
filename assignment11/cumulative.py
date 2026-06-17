# ==============================================================================
# SCRIPT: cumulative.py
# PURPOSE: Extract individual order sizes and plot a running, cumulative revenue 
#          timeline to track organizational financial scaling.
# ==============================================================================

# --- UNDERSTANDING OUR CORE LIBRARIES ---
# os: Coordinates safe directory traversal (helps locate our database file across folders).
import os

# sqlite3: Establishes the communication network between our script and the SQLite database file.
import sqlite3

# pandas (as pd): Houses the structural tools (.cumsum) that let us compute running 
# mathematical sums down entire columns instantaneously.
import pandas as pd

# matplotlib.pyplot (as plt): Controls layout parameters, background grid toggles, 
# line thickness, and handles rendering the plot window to the desktop screen.
import matplotlib.pyplot as plt

DB_PATH = os.path.join("..", "db", "lesson.db")


def main():
    conn = sqlite3.connect(DB_PATH)

    try:
        query = """
            SELECT 
                orders.order_id,
                SUM(products.price * line_items.quantity) AS total_price
            FROM orders
            JOIN line_items ON orders.order_id = line_items.order_id
            JOIN products ON line_items.product_id = products.product_id
            GROUP BY orders.order_id
            ORDER BY orders.order_id ASC;
        """

        print("Compiling historical order values...")
        df = pd.read_sql_query(query, conn)

        # Use .cumsum() to step down rows sequentially, adding current data to past values
        df["cumulative"] = df["total_price"].cumsum()

        print("\n--- Calculated Revenue Log Snapshot ---")
        print(df.head(10))

        # Generate a line plot directly off our calculated data column
        df.plot(
            x="order_id",
            y="cumulative",
            kind="line",
            marker="o",
            color="crimson",
            linewidth=2,
            legend=False,
            figsize=(9, 5),
        )

        plt.title(
            "Cumulative Corporate Revenue Timeline",
            fontsize=14,
            fontweight="bold",
            pad=15,
        )
        plt.xlabel("Chronological Order ID", fontsize=11, labelpad=10)
        plt.ylabel("Total Consolidated Revenue (USD)", fontsize=11, labelpad=10)
        plt.grid(True, linestyle="--", alpha=0.6)
        plt.tight_layout()

        print("\nDisplaying line chart window... Close window to exit script.")
        plt.show()

    except sqlite3.Error as e:
        print(f"Database execution crash: {e}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()