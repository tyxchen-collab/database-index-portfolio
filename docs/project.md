# Course project: Database Index Development & Concurrency Control

Yuxuan Chen | UC Davis | ECS 165A | Winter 2026

## Original team project
A five-person team developed a Python database system. My contribution focused on the index module: column-index initialization, exact and range lookup, index creation and removal, and maintaining record IDs during inserts, deletes and updates. I added a shared Python threading lock around index operations.

The original implementation used dictionaries mapping values to sets of record IDs. Range queries sorted the indexed keys and traversed matching values. The lock serialized protected operations within an index instance; it did not establish transaction isolation for the entire database.

## Contribution evidence
Based on my supplied GitHub contribution records, PR #1 (index development) and PR #3 (thread safety) were merged. The two PRs contain seven commits including a branch merge. The original repository is private; its source and history are not reproduced here.

## Independent demonstration
The new demonstration is an AI-assisted portfolio reconstruction, not the original assignment. It illustrates a single indexed integer field, record updates, lookups and mutual exclusion with synthetic data. It does not implement the original storage engine, multiple column indexes or transactions. No original performance benchmarks or test results are claimed.

## Skills
Python, hash-based data structures, record maintenance, mutual exclusion, Git collaboration and technical communication.
