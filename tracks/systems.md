# Systems engineering

C and C++ from the memory model up, and what the machine does underneath the code.

- [~] **The C Programming Language, 2nd edition** by Brian Kernighan and Dennis Ritchie (Tier 1)
  The memory model underneath C++: pointers, arrays, and how data is laid out. Read first because layout decides real
  performance in ways big-O hides. For a few hundred elements, an array's O(n) insert is a memmove over contiguous memory
  and often beats a skip list's pointer chasing and allocations.
  Status: page 139 of 238 (58%), section 7.3 Variable-length Argument Lists. Chapters 1 to 6 done.
- [~] **A Tour of C++** by Bjarne Stroustrup (Tier 1)
  Fast, authoritative overview of modern C++. Next after K&R.
  Plan: one pass. Chapters 1 to 8 (core language) at one chapter per sitting with a small program each. Chapters 9 onward
  (standard library) at two per sitting, with one Codeforces problem solved using that chapter's library feature.
  Status: page 5 of 226, section 1.4.
- [ ] **Computer Systems: A Programmer's Perspective, 3rd edition** by Randal Bryant and David O'Hallaron (Tier 3)
  Machine-level code, linking, the memory hierarchy, virtual memory, and concurrency. Chapter 6 (caches and locality)
  is the follow-up to K&R's memory model: it explains why contiguous memory wins.
  Plan: a selective read, not cover to cover. The selection follows the readings of CMU's 15-213, the course the book
  was written for, cut down to what a C and C++ programmer needs. Pages are from the third global edition.

  First pass, 413 pages:

  | Order | Sections | Pages | Topic |
  |---|---|---|---|
  | 1 | Chapter 1 | 37 to 63 | The whole system in one pass: compilation, processes, virtual memory, files |
  | 2 | 3.2 to 3.10 | 205 to 328 | What C becomes: registers, control flow, the stack and procedure calls, arrays and structs, buffer overflows |
  | 3 | 6.2 to 6.6 | 640 to 683 | Locality, the memory hierarchy, caches, and cache-friendly code |
  | 4 | 8.1 to 8.5 | 759 to 816 | Exceptions, processes, fork and exec, signals |
  | 5 | 9.1 to 9.8 | 839 to 874 | Virtual memory: page tables, address translation, the TLB, memory mapping |
  | 6 | 9.9 and 9.11 | 875 to 900, 906 to 910 | How malloc works, and common memory bugs in C |
  | 7 | 10.1 to 10.11 | 926 to 948 | Unix I/O: file descriptors, sharing, redirection |
  | 8 | 11.1 to 11.4 | 954 to 983 | Networking: the client-server model, IP addresses and ports, the sockets interface |
  | 9 | 12.1 to 12.5 | 1009 to 1048 | Concurrency with processes and threads, shared variables, synchronization |

  Second pass, 207 pages: 2.1 to 2.4 (pages 70 to 161, integer and floating-point representation and arithmetic),
  chapter 5 (534 to 604, optimizing program performance), 7.1 to 7.9 (707 to 733, linking and loading), 12.6 to 12.7
  (1049 to 1065, parallelism and thread safety).

  Left out: chapter 4 (processor design, covered by CMSC411), 3.11 (floating-point machine code), 11.5 and 11.6 (web
  servers), 6.1 (storage technologies).

Dated entries are in the [reading log](../log.md).
