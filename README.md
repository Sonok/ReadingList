# ReadingList

What I'm reading to get better at systems programming, quantitative development and research, and high-performance computing. Every book in progress is logged by page and charted, so the list shows what has been read, not only what is planned.

## Progress

[![Progress chart: percent complete over time for each book in progress](progress.png)](https://sonok.github.io/ReadingList/)

**[Open the interactive chart](https://sonok.github.io/ReadingList/)** to hover over any day and see what was read.

<!-- progress:start -->
| Book | Progress | | Unit | Last logged | Finish, 7-day rolling avg | Finish, 30-day rolling avg |
|---|---|---|---|---|---|---|
| [CS:APP](https://sonok.github.io/ReadingList/#CS%3AAPP) | `██░░░░░░░░░░░░░░░░░░` | 8% | 43 of 572 pages | Jan 1, 2027 | Jun 26, 2027 | Sep 4, 2027 |
| [K&R](https://sonok.github.io/ReadingList/#K%26R) | `█████████████░░░░░░░` | 65% | 155 of 238 pages | Dec 20, 2026 | Feb 4, 2027 | Feb 11, 2027 |
| [Quant Primer](https://sonok.github.io/ReadingList/#Quant%20Primer) | `█░░░░░░░░░░░░░░░░░░░` | 3% | 2 of 58 items | Oct 18, 2026 | no recent pace | no recent pace |
| [CP Handbook](https://sonok.github.io/ReadingList/#CP%20Handbook) | `██░░░░░░░░░░░░░░░░░░` | 11% | 30 of 279 pages | Oct 16, 2026 | Oct 17, 2027 | Feb 14, 2028 |
| [DDIA](https://sonok.github.io/ReadingList/#DDIA) | `█░░░░░░░░░░░░░░░░░░░` | 7% | 25 of 374 pages | Oct 10, 2026 | Aug 31, 2027 | Dec 8, 2027 |
| [A Tour of C++](https://sonok.github.io/ReadingList/#A%20Tour%20of%20C%2B%2B) | `░░░░░░░░░░░░░░░░░░░░` | 2% | 4 of 226 pages | Sep 29, 2026 | Mar 18, 2027 | Apr 13, 2027 |
| [TraderMath](https://sonok.github.io/ReadingList/#TraderMath) | `░░░░░░░░░░░░░░░░░░░░` | 0% | 0 of 137 problems | not started | no recent pace | no recent pace |

Each book name opens its own chart. Sorted by last logged. The two finish dates use rolling averages: 5.3 pages a day over the last 7 days and 3.7 pages a day over the last 30 days, counting only days outside the chart's shaded bands. A finish date also skips the band days still ahead. Both assume the page-count books are read in this order: K&R, A Tour of C++, CS:APP, DDIA, CP Handbook.
<!-- progress:end -->

Data lives in [progress.csv](progress.csv) and dated entries in the [reading log](log.md). After logging, `python3 scripts/plot_progress.py` redraws the chart and this table.

## Tracks

| Track | Focus | Reading now |
|---|---|---|
| [Systems engineering](tracks/systems.md) | C and C++ from the memory model up, and what the machine does underneath | K&R, A Tour of C++, CS:APP |
| [Quant dev](tracks/quant-dev.md) | C++ applied to trading: order books, concurrency, pricing code | TraderMath problems |
| [Quant trading / research](tracks/quant-research.md) | Probability, statistics, and markets | Quant Primer |
| [Tech](tracks/tech.md) | Algorithms and data systems | CP Handbook, DDIA |
| [HPC and ML inference](tracks/hpc.md) | Computer architecture, parallel and GPU programming, fast inference | CMSC411 in spring 2027 |

## Coursework

University of Maryland courses for spring 2027 that go with the tracks.

| Course | Title | Track |
|---|---|---|
| CMSC411 | Computer Systems Architecture | [HPC and ML inference](tracks/hpc.md) |
| CMSC764 / AMSC764 | Advanced Numerical Optimization (graduate) | [quant research](tracks/quant-research.md) |
| MATH611 | Combinatorics (graduate) | [quant research](tracks/quant-research.md) |

## Milestones for 2027

| By | Finish |
|---|---|
| February 15 | K&R, and CS:APP chapters 1 to 3 (the system overview, data representation, machine-level code) |
| May 31 | A Tour of C++, and the rest of the CS:APP selection |

## Goal: five books by December 31, 2027

1. The C Programming Language (K&R)
2. A Tour of C++
3. Designing Data-Intensive Applications
4. Competitive Programmer's Handbook
5. An Interview Primer for Quantitative Finance

The chart above tracks all five.

## Priority order

### Tier 1: reading now

| | Title | Author | Track |
|---|---|---|---|
| [~] | The C Programming Language (2nd ed.) | Brian Kernighan, Dennis Ritchie | [systems](tracks/systems.md) |
| [~] | A Tour of C++ | Bjarne Stroustrup | [systems](tracks/systems.md) |
| [~] | Computer Systems: A Programmer's Perspective (3rd ed.), 572-page selection | Randal Bryant, David O'Hallaron | [systems](tracks/systems.md) |
| [~] | Competitive Programmer's Handbook (draft, Aug 2019) | Antti Laaksonen | [tech](tracks/tech.md) |
| [~] | An Interview Primer for Quantitative Finance | Dirk Bester | [quant research](tracks/quant-research.md) |

### Tier 2: next

| | Title | Author | Track |
|---|---|---|---|
| [~] | A Practical Guide to Quantitative Finance Interviews | Xinfeng Zhou | [quant research](tracks/quant-research.md) |
| [~] | Designing Data-Intensive Applications (2nd ed.), 374-page selection | Martin Kleppmann, Chris Riccomini | [tech](tracks/tech.md) |
| [ ] | An Introduction to Statistical Learning with Applications in Python | James, Witten, Hastie, Tibshirani, Taylor | [quant research](tracks/quant-research.md) |
| [ ] | The Theory of Poker | David Sklansky | [quant research](tracks/quant-research.md) |
| [~] | Quant coding problems (50 problems) | TraderMath | [quant dev](tracks/quant-dev.md) |
| [ ] | Developer courses (137 coding problems) | TraderMath | [quant dev](tracks/quant-dev.md) |
| [ ] | Computer Architecture: A Quantitative Approach (6th ed.) | John Hennessy, David Patterson | [hpc](tracks/hpc.md) |
| [ ] | Essays on building and working with AI agents (3 free reads) | Anthropic, Simon Willison | [tech](tracks/tech.md) |

### Tier 3: later

| | Title | Author | Track |
|---|---|---|---|
| [ ] | Introduction to C++ for Financial Engineers: An Object-Oriented Approach | Daniel J. Duffy | [quant dev](tracks/quant-dev.md) |
| [ ] | Programming Massively Parallel Processors (4th ed.) | Wen-mei Hwu, David Kirk, Izzat El Hajj | [hpc](tracks/hpc.md) |
| [ ] | Performance Analysis and Tuning on Modern CPUs | Denis Bakhvalov | [hpc](tracks/hpc.md) |
| [ ] | AI Engineering | Chip Huyen | [tech](tracks/tech.md) |
| [ ] | An Illustrated Guide to AI Agents | Maarten Grootendorst, Jay Alammar | [tech](tracks/tech.md) |
| [ ] | A Philosophy of Software Design (2nd ed.) | John Ousterhout | [tech](tracks/tech.md) |
| [ ] | Introduction to Mathematical Statistics (7th ed., 2012) | Robert V. Hogg, Joseph McKean, Allen T. Craig | [quant research](tracks/quant-research.md) |
| [ ] | Python for Data Analysis (3rd ed.) | Wes McKinney | [quant research](tracks/quant-research.md) |
| [ ] | Trading and Exchanges: Market Microstructure for Practitioners | Larry Harris | [quant research](tracks/quant-research.md) |
| [ ] | Paul Wilmott on Quantitative Finance | Paul Wilmott | [quant research](tracks/quant-research.md) |
| [ ] | Quant Job Interview Questions and Answers | Mark Joshi, Nick Denson, Andrew Downes | [quant research](tracks/quant-research.md) |
| [ ] | Heard on the Street: Quantitative Questions from Wall Street Job Interviews | Timothy Falcon Crack | [quant research](tracks/quant-research.md) |

## Conventions

- `[ ]` not started, `[~]` in progress, `[x]` done.
- Each item is tagged `(Tier N)` in its track file, with one line on why it is on the list and a status line once started.
- Within a track, items are in the order they should be read.
