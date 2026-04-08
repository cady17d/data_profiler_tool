import duckdb
from main import main

def setup_demo_data():
    con = duckdb.connect("example.duckdb")

    con.execute("DROP TABLE IF EXISTS users")

    con.execute("""
        CREATE TABLE users (
            id INTEGER,
            age INTEGER
        )
    """)

    con.execute("""
        INSERT INTO users VALUES 
        (1, 25),
        (2, 30),
        (3, NULL)
    """)

    con.close()

if __name__ == "__main__":
    print("Setting up demo data...")
    setup_demo_data()

    print("Running profiler...")
    main()

    print("Done. Check output/results.json")
