from profiler.column_profiler import profile_column
from utils.logger import get_logger

logger = get_logger()

def profile_table(adapter, table_name, config):
    logger.info(f"Profiling table: {table_name}")

    schema = adapter.get_schema(table_name)
    row_count = adapter.get_row_count(table_name)

    if row_count == 0:
        return {
            "table_name": table_name,
            "row_count": 0,
            "schema": schema,
            "columns": []
        }

    columns = []
    for col in schema:
        try:
            columns.append(
                profile_column(
                    adapter,
                    table_name,
                    col["name"],
                    config["sample_ratio"]
                )
            )
        except Exception as e:
            logger.warning(f"Skipping column {col['name']} in {table_name}: {e}")

    return {
        "table_name": table_name,
        "row_count": row_count,
        "schema": schema,
        "columns": columns
    }
