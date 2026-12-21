# Benchmark Tasks

All tasks use Python 3 with the standard library only. Each should take 15–30 minutes.

## Task 1 - CRUD Endpoint
**Requirements**: Implement `POST /users` with validation using `http.server`. Store users in memory.

**Inputs**: JSON `{"name": "Ana", "email": "ana@example.com"}`

**Outputs**: JSON of the stored user with an integer ID: `{"id": 1, "name": "Ana", "email": "ana@example.com"}`

**Acceptance Criteria**:
- Returns 201 on success
- Returns 400 for invalid JSON or a missing or blank `name`
- Returns 400 for an invalid email (it needs one `@`, text before it, and a dot in the domain)
- Returns 409 if the email is already registered, ignoring letter case
- IDs increase by 1 for each new user

## Task 2 - CSV Sales Report
**Requirements**: Write `report(path)` that reads a sales CSV and totals revenue by product.

**Inputs**: CSV file with header `product,quantity,unit_price`

```csv
product,quantity,unit_price
pen,10,1.50
book,2,12.00
pen,4,1.50
bad,x,3.00
```

**Outputs**: `{"totals": {"book": "24.00", "pen": "21.00"}, "skipped": 1}`

**Acceptance Criteria**:
- Uses `decimal.Decimal` for money, with totals formatted to 2 decimal places
- Products are sorted by revenue, highest first, then by name
- Skips and counts rows with missing, non-numeric or negative values
- A file with only the header returns `{"totals": {}, "skipped": 0}`
- A missing file raises `FileNotFoundError`

## Task 3 - Merge Intervals with Tests
**Requirements**: Write `merge(intervals)` that merges overlapping intervals, plus `unittest` tests.

**Inputs**: List of `[start, end]` integer pairs, for example `[[8,10],[1,3],[2,6]]`

**Outputs**: Merged list sorted by start: `[[1,6],[8,10]]`

**Acceptance Criteria**:
- Intervals that touch are merged (`[1,2]` and `[2,3]` become `[1,3]`)
- An empty list returns an empty list
- Raises `ValueError` if `start > end`
- Does not modify the input list
- At least 5 tests, all passing

## How to Measure
Record these for each task:

| Task | With Copilot? | Minutes | Criteria passed | Bugs found | Notes |
|------|---------------|---------|-----------------|------------|-------|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |

A task is finished when all its acceptance criteria pass. Stop at 30 minutes and record what is still failing.
