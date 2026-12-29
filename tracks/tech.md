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

  Reading plan, 374 pages, in this order:

  | Order | Sections | Pages | Topic |
  |---|---|---|---|
  | 1 | Chapter 1 | 1 to 25 | Trade-offs in data systems: operational versus analytical, cloud versus self-hosted, distributed versus single-node |
  | 2 | Chapter 2 | 33 to 56 | Latency and percentiles, reliability, scalability, maintainability |
  | 3 | Chapter 3, two sections | 67 to 83, 101 to 104 | Relational versus document models, event sourcing |
  | 4 | Chapter 4, through data storage for analytics | 115 to 144, 150 | Log-structured storage and LSM-trees, B-trees, column-oriented storage and data warehouses |
  | 5 | Chapter 5 | 161 to 192 | Encoding formats, schema evolution, RPC |
  | 6 | Chapter 6 | 197 to 243 | Replication: single-leader, multi-leader, leaderless, replication lag, concurrent writes |
  | 7 | Chapter 7 | 251 to 272 | Sharding by key range and by hash, rebalancing, request routing |
  | 8 | Chapter 8, through two-phase commit | 277 to 327, 335 to 336 | ACID, isolation levels, serializability, two-phase commit |
  | 9 | Chapter 9, through distributed locks and leases | 345 to 376, 388 | Unreliable networks, clocks, process pauses, fencing |
  | 10 | Chapter 10 | 401 to 442 | Linearizability, logical clocks, consensus |
  | 11 | Chapter 12 | 487 to 530 | Message brokers, log-based event streams, change data capture, stream processing |

  Left out: the graph query languages in chapter 3, chapter 11 (batch processing), chapter 13 (a philosophy of
  streaming systems), chapter 14 (ethics), and the tail ends of chapters 4, 8 and 9 (full-text and vector indexes,
  distributed transactions across systems, Byzantine faults, formal methods).
  Status: 25 of 374 pages. Chapter 1 done, chapter 2 next from its first page. Resumes after K&R and A Tour of C++.
- [ ] **Essays on building and working with AI agents** (Tier 2)
  Short, free reads on how agents are orchestrated and how to work with coding agents. They go before AI Engineering.
  - [ ] [Building effective agents](https://www.anthropic.com/research/building-effective-agents), Anthropic.
    The common orchestration patterns, and when a single agent is the better choice.
  - [ ] [How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system), Anthropic.
    A case study of a lead agent directing subagents, with the trade-offs.
  - [ ] [Simon Willison on AI-assisted programming](https://simonwillison.net/tags/ai-assisted-programming/).
    A running record of what works in practice. Ongoing, so it is read from time to time and not finished.
- [ ] **AI Engineering** by Chip Huyen, 1st edition (Tier 3)
  Building applications on top of foundation models: evaluation, prompting, retrieval and agents, finetuning, and
  inference optimization. The inference chapter also goes with the [HPC and ML inference track](hpc.md).
- [ ] **An Illustrated Guide to AI Agents** by Maarten Grootendorst and Jay Alammar, 1st edition (Tier 3)
  How agents built on language models work: tools, memory, planning, and multi-agent systems, with a small agent
  built from scratch. Goes deeper on agents than the one chapter in AI Engineering, so it is read after it.
  Selective plan, about 150 of the 400 print pages, in this order:

  | Step | Read | Covers |
  |---|---|---|
  | 1 | Chapter 1 | What an agent is, and the terms the other chapters use |
  | 2 | Chapter 4, context engineering section | Deciding what goes into the model's context |
  | 3 | Chapter 5 | Tool use, the Model Context Protocol, skills |
  | 4 | Chapter 7 | Evaluating agents: outcomes, trajectories, reliability, building evals |
  | 5 | Chapter 8 | Multi-agent systems and orchestration, deep research agents |
  | 6 | Chapter 10, building code agents section | How coding agents are put together |

  Left out: chapters 2 and 3 (how language models and reasoning models work internally), the rest of chapter 4
  (short-term and long-term memory), chapter 6 (planning and reflection), chapter 9 (multi-modal models), and the
  code-model half of chapter 10.
- [ ] **A Philosophy of Software Design, 2nd edition** by John Ousterhout (Tier 3)
  What makes code simple or complex: deep modules, information hiding, and recognizing a poor design. For judging
  code as well as writing it.

Dated entries are in the [reading log](../log.md).
