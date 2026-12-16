# Database Index Development & Concurrency Control

**Yuxuan Chen · UC Davis · ECS 165A · Winter 2026**

A portfolio describing my contribution to a five-person Python database course project, accompanied by an independent AI-assisted demonstration.

## My original contribution

- Implemented exact and inclusive range lookups using value-to-record-ID mappings.
- Developed column-index creation, removal and record maintenance.
- Added mutual exclusion to index operations using Python threading locks.
- Contributed two merged pull requests (index development and thread safety), according to my supplied contribution records.

## Architecture concept

```text
Records (RID → value)       Hash index (value → RID set)
1 → 100                     100 → {1, 3}
2 → 200                     200 → {2}
3 → 100
```

Exact lookup uses a hash mapping; range lookup sorts distinct keys. A shared lock protects the demonstration's records and index together. This is not a full transaction or storage engine.

## Try the independent demo

Download [demo/index.html](demo/index.html) and open it in a browser. No server or external dependency is required. GitHub Pages is not configured yet.

For the Python version (Python 3.9+):

```sh
python index_demo.py
python -m unittest -v
```

The test suite covers exact and range queries, updates, deletion and concurrent writes. See [test_index_demo.py](test_index_demo.py).

## Project details

See [the contribution and design report](docs/project.md).

## Scope and attribution

The original team repository remains private. This repository contains an independent, AI-assisted educational reconstruction with synthetic data, not the original assignment or other team members' code. No original benchmark or test-pass claims are made. The browser demo is a synchronous simulation, not a Python runtime. Publication is pending review of course and team requirements.
