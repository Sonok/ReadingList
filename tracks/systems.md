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

  Reading plan, 507 pages, in this order. Cut down from 623 pages on 2026-12-30, section by section, to drop
  derivations, long worked examples and library walkthroughs and keep what explains how C and C++ code runs:

  | Order | Sections | Pages | Topic |
  |---|---|---|---|
  | 1 | Chapter 1 | 37 to 63 | The whole system in one pass: compilation, processes, virtual memory, files |
  | 2 | 2.1.1 to 2.1.3 (start), 2.1.9, 2.2.3 to 2.2.8, 2.3.6 to 2.3.8, 2.4.1, 2.4.2, 2.4.4 to 2.4.6 | 70 to 79, 93 to 94, 100 to 119, 137 to 143, 144 to 150, 156 to 161 | Hex, word size and byte order, shifts, two's complement, signed against unsigned, sign extension and truncation, multiplying and dividing by shifts, IEEE floating point and rounding |
  | 3 | 3.2 to 3.5.4, 3.6.1 to 3.6.3, 3.6.5 to 3.6.8, 3.7, 3.8.1 to 3.8.3, 3.9.1, 3.9.3, 3.10.1 to 3.10.4 | 205 to 232, 236 to 242, 245 to 290, 291 to 295, 301 to 304, 309 to 311, 312 to 325 | What C becomes: registers, control flow and conditional moves, the stack and procedure calls, arrays, structs and alignment, buffer overflows |
  | 4 | 5.1 to 5.13 | 534 to 597 | Performance: what the compiler cannot optimize, how an out-of-order processor runs code, branch misprediction, load and store cost |
  | 5 | 6.2 to 6.6 | 640 to 683 | Locality, the memory hierarchy, caches, and cache-friendly code |
  | 6 | 7.1 to 7.6, 7.8 to 7.10 | 707 to 724, 731 to 736 | Linking: symbols and symbol resolution, static libraries, executables, loading and shared libraries |
  | 7 | 8.1 to 8.5.3 | 759 to 799 | Exceptions and system calls, processes, context switches, fork and exec, what a signal is |
  | 8 | 9.1 to 9.9.11, 9.9.13, 9.9.14, 9.11 | 839 to 889, 898 to 900, 906 to 910 | Virtual memory: page tables, the TLB, memory mapping, how malloc works, common memory bugs |
  | 9 | 10.1 to 10.4, 10.8 to 10.11 | 926 to 932, 942 to 948 | Unix I/O: file descriptors, short counts, sharing, redirection |
  | 10 | 11.1 to 11.4.6, 11.4.9 | 954 to 972, 980 to 983 | Networking: the client-server model, IP addresses and ports, the sockets interface |
  | 11 | 12.1 to 12.5.4, 12.6, 12.7 | 1009 to 1043, 1049 to 1065 | Concurrency: processes, I/O multiplexing, threads, synchronization, parallelism, thread safety, races, deadlocks |

  Left out: chapter 4 (building a processor in a hardware description language, covered by CMSC411), 3.11
  (floating-point machine code), 6.1 (storage technologies), 7.11 to 7.14, 8.6, 9.10 (garbage collection), 11.5 and
  11.6 (web servers).
  Also left out since 2026-12-30: the rest of 2.1.3 to 2.1.8 (byte-order examples, Boolean algebra, bit operations),
  2.2.1 and 2.2.2, 2.3.1 to 2.3.5 (the proofs behind integer addition and multiplication), 2.4.3, 3.5.5, 3.6.4, 3.8.4,
  3.8.5, 3.9.2 (unions), 3.10.5, 5.14 (the profiler case study), 7.7 (relocation), 8.5.4 to 8.5.7 (writing signal
  handlers), 9.9.12 (the allocator's full code), 10.5 to 10.7, 11.4.7, 11.4.8 and 12.5.5.
  Status: 39 of 507 pages, chapter 1 done, chapter 2 read through 2.1.9, 2.2.3 (two's-complement encodings) on page 100 next.

Possible later addition (Tier 3, not scheduled): networking basics beyond CS:APP chapter 11, from chapters 1 and 3 of
Computer Networking: A Top-Down Approach (Kurose and Ross) and Beej's Guide to Network Programming.

Dated entries are in the [reading log](../log.md).
