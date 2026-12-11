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

Dated entries are in the [reading log](../log.md).
