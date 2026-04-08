# Data Profiler Tool

## Overview
This is a modular data profiling tool that scans tables and generates table-level and column-level statistics.

The design focuses on simplicity, extensibility, and practical performance optimizations.

---

## How to Run

```bash
python -m venv venv
# activate venv
pip install -r requirements.txt

# recommended (sets up demo data + runs profiler)
python run_demo.py
```

---

## Architecture

The system is divided into three main components:

- **Adapters layer**  
  Handles database-specific operations (SQLite, DuckDB).  
  Adding new databases requires implementing this layer.

- **Profiling layer**  
  Computes table and column statistics (min, max, distinct count, null count).  
  This logic is database-agnostic.

- **Execution layer**  
  Uses parallel workers to process multiple tables efficiently.

---

## Configurability

The profiler supports:

- `sample_ratio` → trade accuracy vs speed  
- `max_workers` → control parallel execution  

These can be extended to include additional statistics or deeper profiling.

---

## Type Schema

The output uses a normalized JSON schema:

- Table-level metadata (row count, schema)
- Column-level statistics (min, max, distinct count, null count)

This format allows comparison across different database engines.

---

## Performance Considerations

- SQL pushdown ensures computations run inside the database  
- Sampling reduces scan cost for large tables  
- Parallel execution improves overall runtime  

---

## Validation

- Verified results using sample data in DuckDB  
- Cross-checked outputs against SQL queries  
- Tested end-to-end using `run_demo.py`

---

## Testing on Larger Datasets

To validate the approach on more realistic data, I tested the profiler with DuckDB using a larger dataset (~1M rows).

The results confirmed that sampling, parallel execution, and SQL pushdown behave as expected on larger tables.

---

## Assumptions

- Read-only access to tables and metadata  
- Standard SQL functions (MIN, MAX, COUNT) are available  
- Queries execute inside the database engine  

---

## Notes

`run_demo.py` sets up sample data and runs the profiler end-to-end for quick testing.
