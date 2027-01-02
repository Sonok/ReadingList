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
  book was written for. On 2026-12-31 the whole book was gone through again, section by section from the text, and
  each part was rated on one test: does it explain how C and C++ code runs, or what decides its speed and
  correctness, on a real machine? The plan keeps what rated core or worth reading and drops derivations, history,
  repeated worked examples and reference detail. Pages are from the third global edition.

  Reading plan, 572 pages, in this order (507 pages before the 2026-12-31 review, 623 before 2026-12-30):

  | Order | Sections | Pages | Topic |
  |---|---|---|---|
  | 1 | Chapter 1 | 37 to 63 | The whole system in one pass: compilation, processes, virtual memory, files |
  | 2 | 2.1.1 to 2.1.3 (start), 2.1.6 (bit vectors as sets), 2.1.7 to 2.1.9, 2.2.3 to 2.2.8, 2.3.1 to 2.3.8, 2.4.1 to 2.4.6, 2.5 | 70 to 79, 88, 90 to 94, 100 to 102, 106 to 114, 116 to 126, 128 to 133, 135 to 144, 146 to 157, 159 to 162 | Hex, word size and byte order, bit-level operations and shifts, two's complement, signed against unsigned, sign extension and truncation, what overflow does and how to detect it, multiplying and dividing by shifts, IEEE floating point, its limits and rounding |
  | 3 | 3.2 to 3.6.6, 3.6.7 (do-while and while), 3.6.8, 3.7 to 3.8.4, 3.9, 3.10.1 to 3.10.3, 3.10.4 (stack protector), 3.10.5, 3.11 (without the conversion examples), 3.12 | 206 to 248, 250 to 263, 269 to 297, 301, 303, 305 to 318, 323 to 324, 326 to 333, 337 to 345 | What C becomes: reading compiler output, registers and operands, arithmetic, condition codes, branches against conditional moves, loops, jump tables, the stack and procedure calls, arrays, structs, unions and alignment, buffer overflows, the frame pointer, floating-point code |
  | 4 | Chapter 5 opening, 5.1 to 5.14 (without the second set of data-flow graphs in 5.9.2) | 532 to 578, 581 to 604 | Performance: what the compiler cannot optimize, how an out-of-order processor runs code, loop unrolling and parallel accumulators, branch misprediction, load and store cost, profiling |
  | 5 | Chapter 6 opening, 6.1.2 (how a device read works), 6.2 to 6.6 | 616, 634 to 635, 640 to 664, 666 to 675, 677 to 683 | Memory-mapped I/O, direct memory access and interrupts; locality, the memory hierarchy, cache organization, cache-friendly code, the memory mountain |
  | 6 | 7.1 to 7.7.1, 7.8 to 7.15 | 707 to 720, 722 to 726, 731 to 738, 740 to 749 | Linking: symbols and symbol resolution, static libraries, relocation entries, executables and loading, shared libraries, position-independent code, library interposition |
  | 7 | Chapter 8 opening, 8.1 to 8.4.3 (start), 8.4.5 (start), 8.4.6, 8.5, 8.5.1, 8.5.3, 8.5.4, 8.5.5 (the handler guidelines), 8.7, 8.8 | 758 to 780, 786, 789 to 791, 793 to 794, 798 to 802, 805, 822 to 823 | Exceptions, interrupts and system calls, user and kernel mode, context switches, fork, exec and wait, what a signal is and the rules for a safe handler |
  | 8 | Chapter 9 opening, 9.1 to 9.9.1, 9.9.3 to 9.9.14, 9.11.1 to 9.11.5, 9.11.8 to 9.11.10, 9.12 | 838 to 878, 880 to 901, 906 to 908, 910 to 911 | Virtual memory: page tables, the TLB, multi-level tables, page faults, memory mapping and copy-on-write, how malloc works down to a full implementation, common memory bugs |
  | 9 | 10.4, 10.5 (interface and the read and write loops), 10.8, 10.9, 10.12 | 931 to 936, 942 to 946, 949 | Unix I/O: short counts and the loops that handle them, how the kernel represents open files, sharing, redirection |
  | 10 | 11.2, 11.3 (without 11.3.2), 11.4.1 to 11.4.6, 11.4.7 (start), 11.4.8, 11.4.9, the aside on closed connections in 11.6 | 955 to 962, 965 to 974, 978 to 983, 1000 | Networking: how data crosses networks, IP addresses and byte order, connections and ports, the sockets calls, a working echo client and server |
  | 11 | Chapter 12 opening, 12.1 to 12.7 | 1008 to 1065 | Concurrency: processes, I/O multiplexing and event loops, threads, what threads share, races, semaphores and mutexes, producer-consumer and readers-writers, a thread pool, parallel speedup, thread safety, deadlock |

  Sections seldom start at the top of a page, so a range can begin a few lines before its first page or end a few
  lines after its last. In chapter 2, the boxed principles and the examples are read and the passages marked as
  derivations are skipped.

  Left out: chapter 4 (building a processor in a hardware control language; pipelining and processor implementation
  come from CMSC411), and inside the other chapters the pages that are derivation, history, a repeated worked example
  or reference detail. Chapter 2: the remaining byte-order examples, string and code representation, the Boolean
  algebra refresher, the type tables of 2.2.1 and 2.2.2, the proofs behind integer arithmetic, the history of IEEE 754.
  Chapter 3: 3.1, the for-loop restatement in 3.6.7, 3.8.5, exploit history and address randomization in 3.10.4, the
  conversion examples in 3.11.1. Chapter 5: the second set of data-flow graphs in 5.9.2. Chapter 6: 6.1 apart from
  two pages. Chapter 7: 7.7.2 (relocation arithmetic worked by hand). Chapter 8: waitpid status detail, 8.4.4, 8.5.2,
  the signal-handling practice from page 806 on, 8.6. Chapter 9: 9.9.2, 9.10 (garbage collection), 9.11.6 and 9.11.7.
  Chapter 10: 10.1 to 10.3 (covered by K&R chapter 8), the Rio source, 10.6, 10.7, 10.10, 10.11. Chapter 11: 11.1,
  11.3.2, the rest of 11.4.7, 11.5 and 11.6 (web servers). Chapter 12: only its summary.
  Status: 42 of 572 pages, chapter 1 done, chapter 2 read through the start of 2.1.3 and 2.1.7 to 2.1.9. Next is 2.2.3 (two's-complement encodings, stopping after Figure 2.14), then 2.2.4. The part of 2.1.6 on bit vectors as sets and masks (page 88) is still open.

Possible later addition (Tier 3, not scheduled): networking basics beyond CS:APP chapter 11, from chapters 1 and 3 of
Computer Networking: A Top-Down Approach (Kurose and Ross) and Beej's Guide to Network Programming.

Dated entries are in the [reading log](../log.md).
