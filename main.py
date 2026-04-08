import json
import os
from concurrent.futures import ThreadPoolExecutor

from adapters.sqlite_adapter import SQLiteAdapter
from adapters.duckdb_adapter import DuckDBAdapter
from profiler.table_profiler import profile_table
from utils.logger import get_logger

CONFIG = {
    "sample_ratio": 0.5,
    "max_workers": 4
}

USE_DUCKDB = True

logger = get_logger()

def main():
    logger.info("Starting profiling job")

    adapter = DuckDBAdapter("example.duckdb") if USE_DUCKDB else SQLiteAdapter("example.db")
    adapter.connect()

    tables = adapter.get_tables()
    logger.info(f"Found {len(tables)} tables")

    results = []

    with ThreadPoolExecutor(max_workers=CONFIG["max_workers"]) as executor:
        futures = [
            executor.submit(profile_table, adapter, table, CONFIG)
            for table in tables
        ]

        for f in futures:
            try:
                results.append(f.result())
            except Exception as e:
                logger.error(f"Error profiling table: {e}")

    os.makedirs("output", exist_ok=True)
    with open("output/results.json", "w") as f:
        json.dump(results, f, indent=2)

    logger.info("Profiling completed successfully")

if __name__ == "__main__":
    main()
