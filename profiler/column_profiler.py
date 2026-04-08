def profile_column(adapter, table_name, column_name, sample_ratio):
    sample_clause = ""
    if sample_ratio < 1.0:
        sample_clause = f"WHERE ABS(RANDOM()) / 9223372036854775807.0 < {sample_ratio}"

    query = f"""
        SELECT 
            MIN({column_name}),
            MAX({column_name}),
            COUNT(DISTINCT {column_name}),
            SUM(CASE WHEN {column_name} IS NULL THEN 1 ELSE 0 END)
        FROM {table_name}
        {sample_clause}
    """

    result = adapter.run_query(query)[0]

    return {
        "column_name": column_name,
        "min": result[0],
        "max": result[1],
        "distinct_count": result[2],
        "null_count": result[3]
    }
