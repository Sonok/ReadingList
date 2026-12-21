# Systems engineering

C and C++ from the memory model up, and what the machine does underneath the code.

- [~] **The C Programming Language, 2nd edition** by Brian Kernighan and Dennis Ritchie (Tier 1)
  The memory model underneath C++: pointers, arrays, and how data is laid out. Read first because layout decides real
  performance in ways big-O hides. For a few hundred elements, an array's O(n) insert is a memmove over contiguous memory
  and often beats a skip list's pointer chasing and allocations.
  Status: page 156 of 238 (65%), section 8.5 in chapter 8, The UNIX System Interface. Chapters 1 to 7 done.
- [~] **A Tour of C++** by Bjarne Stroustrup (Tier 1)
  Fast, authoritative overview of modern C++. Next after K&R.
  Plan: one pass. Chapters 1 to 8 (core language) at one chapter per sitting with a small program each. Chapters 9 onward
  (standard library) at two per sitting, with one Codeforces problem solved using that chapter's library feature.
  Status: page 5 of 226, section 1.4.
- [~] **Computer Systems: A Programmer's Perspective, 3rd edition** by Randal Bryant and David O'Hallaron (Tier 1)
  Machine-level code, linking, the memory hierarchy, virtual memory, and concurrency. Chapter 6 (caches and locality)
  is the follow-up to K&R's memory model: it explains why contiguous memory wins.
  Plan: a selective read, not cover to cover. The selection started from the readings of CMU's 15-213, the course the
  book was written for, and was then adjusted for performance-sensitive C and C++ work after going through the book's
  outline and chapter summaries. Pages are from the third global edition.

  Reading plan, 623 pages, in this order:

  | Order | Sections | Pages | Topic |
  |---|---|---|---|
  | 1 | Chapter 1 | 37 to 63 | The whole system in one pass: compilation, processes, virtual memory, files |
  | 2 | 2.1 to 2.4 | 70 to 161 | Bytes and byte order, integer representation and arithmetic, floating point |
  | 3 | 3.2 to 3.10 | 205 to 328 | What C becomes: registers, control flow, the stack and procedure calls, arrays, structs and alignment, buffer overflows |
  | 4 | Chapter 5 | 534 to 604 | Performance: what the compiler cannot optimize, how an out-of-order processor runs code, branch misprediction, profiling |
  | 5 | 6.2 to 6.6 | 640 to 683 | Locality, the memory hierarchy, caches, and cache-friendly code |
  | 6 | 7.1 to 7.10 | 707 to 736 | Linking, loading and shared libraries |
  | 7 | 8.1 to 8.5 | 759 to 816 | Exceptions and system calls, processes, context switches, fork and exec, signals |
  | 8 | 9.1 to 9.9, 9.11 | 839 to 900, 906 to 910 | Virtual memory: page tables, the TLB, memory mapping, how malloc works, common memory bugs |
  | 9 | 10.1 to 10.11 | 926 to 948 | Unix I/O: file descriptors, short counts, sharing, redirection |
  | 10 | 11.1 to 11.4 | 954 to 983 | Networking: the client-server model, IP addresses and ports, the sockets interface |
  | 11 | 12.1 to 12.7 | 1009 to 1065 | Concurrency: processes, I/O multiplexing, threads, synchronization, parallelism, thread safety, races, deadlocks |

  Left out: chapter 4 (building a processor in a hardware description language, covered by CMSC411), 3.11
  (floating-point machine code), 6.1 (storage technologies), 7.11 to 7.14, 8.6, 9.10 (garbage collection), 11.5 and
  11.6 (web servers).
  Status: 37 of 623 pages, chapter 1 done, in 2.1.3, the show_bytes paragraph on page 80 next.

Possible later addition (Tier 3, not scheduled): networking basics beyond CS:APP chapter 11, from chapters 1 and 3 of
Computer Networking: A Top-Down Approach (Kurose and Ross) and Beej's Guide to Network Programming.

Dated entries are in the [reading log](../log.md).
