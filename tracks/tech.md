# Tech

Algorithms and data systems.

- [~] **Competitive Programmer's Handbook** by Antti Laaksonen, draft of August 19, 2019 (Tier 1)
  Compact coverage of the standard toolkit: complexity, sorting, dynamic programming, graphs, number theory, geometry.
  Read alongside Codeforces practice.
  Status: page 30 of 279.
- [~] **Designing Data-Intensive Applications, 2nd edition** by Martin Kleppmann and Chris Riccomini (Tier 2)
  The standard text on storage, replication, partitioning, and stream processing.
  Plan: a selective read. The selection was made by going through the book's outline and chapter summaries, keeping
  the single-node and distributed fundamentals that system design rests on and cutting the data-engineering survey
  chapters. Page numbers are the printed ones; each chapter's reference list is not counted.

  First pass, 290 pages, in this order:

  | Order | Sections | Pages | Topic |
  |---|---|---|---|
  | 1 | Chapter 1 | 1 to 25 | Trade-offs in data systems: operational versus analytical, cloud versus self-hosted, distributed versus single-node |
  | 2 | Chapter 2 | 33 to 56 | Latency and percentiles, reliability, scalability, maintainability |
  | 3 | Chapter 4, through data storage for analytics | 115 to 144, 150 | Log-structured storage and LSM-trees, B-trees, column-oriented storage and data warehouses |
  | 4 | Chapter 6 | 197 to 243 | Replication: single-leader, multi-leader, leaderless, replication lag, concurrent writes |
  | 5 | Chapter 7 | 251 to 272 | Sharding by key range and by hash, rebalancing, request routing |
  | 6 | Chapter 8, through two-phase commit | 277 to 327, 335 to 336 | ACID, isolation levels, serializability, two-phase commit |
  | 7 | Chapter 9, through distributed locks and leases | 345 to 376, 388 | Unreliable networks, clocks, process pauses, fencing |
  | 8 | Chapter 10 | 401 to 442 | Linearizability, logical clocks, consensus |
  | 9 | Chapter 12, transmitting event streams | 487 to 499 | Message brokers and log-based event streams |

  Second pass, 84 pages: chapter 5 (pages 161 to 192, encoding formats, schema evolution, RPC), the rest of chapter 12
  (500 to 530, change data capture and stream processing), and from chapter 3 the relational versus document
  comparison (67 to 83) and event sourcing (101 to 104).

  Left out: the graph query languages in chapter 3, chapter 11 (batch processing), chapter 13 (a philosophy of
  streaming systems), chapter 14 (ethics), and the tail ends of chapters 4, 8 and 9 (full-text and vector indexes,
  distributed transactions across systems, Byzantine faults, formal methods).
  Status: 25 of 290 pages in the first pass. Chapter 1 done, chapter 2 next from its first page. Resumes after K&R
  and A Tour of C++.

Dated entries are in the [reading log](../log.md).
