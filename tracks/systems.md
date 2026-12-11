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
  Plan: a selective read, not cover to cover. The selection started from the readings of CMU's 15-213, the course the
  book was written for, and was then adjusted for performance-sensitive C and C++ work after going through the book's
  outline and chapter summaries. Pages are from the third global edition.

  First pass, 479 pages, in this order:

  | Order | Sections | Pages | Topic |
  |---|---|---|---|
  | 1 | Chapter 1 | 37 to 63 | The whole system in one pass: compilation, processes, virtual memory, files |
  | 2 | 3.2 to 3.10 | 205 to 328 | What C becomes: registers, control flow, the stack and procedure calls, arrays, structs and alignment, buffer overflows |
  | 3 | Chapter 5 | 534 to 604 | Performance: what the compiler cannot optimize, how an out-of-order processor runs code, branch misprediction, profiling |
  | 4 | 6.2 to 6.6 | 640 to 683 | Locality, the memory hierarchy, caches, and cache-friendly code |
  | 5 | 8.1 to 8.5.4 | 759 to 801 | Exceptions and system calls, processes, context switches, fork and exec, signal basics |
  | 6 | 9.1 to 9.9, 9.11 | 839 to 900, 906 to 910 | Virtual memory: page tables, the TLB, memory mapping, how malloc works, common memory bugs |
  | 7 | 10.1 to 10.11 | 926 to 948 | Unix I/O: file descriptors, short counts, sharing, redirection |
  | 8 | 11.1 to 11.4 | 954 to 983 | Networking: the client-server model, IP addresses and ports, the sockets interface |
  | 9 | 12.1 to 12.5, 12.7 | 1009 to 1048, 1056 to 1065 | Concurrency: processes, I/O multiplexing, threads, synchronization, thread safety, races, deadlocks |

  Second pass, 144 pages: 2.1 to 2.4 (pages 70 to 161, bytes, integers and floating point), 7.1 to 7.10 (707 to 736,
  linking, loading and shared libraries), 8.5.5 to 8.5.7 (802 to 816, writing signal handlers), 12.6 (1049 to 1055,
  threads for parallelism).

  Left out: chapter 4 (building a processor in a hardware description language, covered by CMSC411), 3.11
  (floating-point machine code), 6.1 (storage technologies), 7.11 to 7.14, 8.6, 9.10 (garbage collection), 11.5 and
  11.6 (web servers).
- [ ] **Computer Networking: A Top-Down Approach, 8th edition** by James Kurose and Keith Ross (Tier 3)
  The concepts a networks course teaches. Chapters 1 and 3 only: how the Internet is put together, where delay and
  loss come from, and the transport layer (UDP, reliable delivery, TCP, congestion control). Read around CS:APP
  chapter 11, which covers the sockets interface but not the protocols underneath it.
- [ ] **Beej's Guide to Network Programming** by Brian Hall (Tier 3)
  Short, free, hands-on guide to sockets in C, covering both TCP and UDP. The practical half of the networking basics:
  write a client and a server for each. Read after K&R and CS:APP chapter 11.

Dated entries are in the [reading log](../log.md).
