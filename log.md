# Reading log

Dated entries for each book in progress. Page counts are pages finished. The chart and table in the [README](README.md) are drawn from [progress.csv](progress.csv).

## The C Programming Language (K&R)

- 2026-09-29: Started, read to page 13.
- 2026-09-30: To page 18.
- 2026-10-06: To page 28.
- 2026-10-09: To page 36, finished chapter 1.
- 2026-10-11: To page 41 (through 2.6), then read 2.8 through 2.12 with 2.7 skipped.
- 2026-10-12: Backfilled 2.7, chapter 2 done, then to page 56.
- 2026-10-13: To page 61, chapter 3 done.
- 2026-10-16: To page 66, 4.2 done.
- 2026-10-17: To page 71, 4.3 done (reverse Polish calculator).
- 2026-10-18: To page 76, 4.8 done.
- 2026-11-12: To page 77.
- 2026-11-13: To page 82, chapter 4 done (4.9 to 4.11: initialization, recursion, preprocessor).
- 2026-11-14: To page 85, into chapter 5.
- 2026-11-15: To page 88.
- 2026-11-16: To page 89, 5.3 done.
- 2026-11-18: To page 92, 5.4 done (address arithmetic, alloc and afree), then to page 95, 5.5 done (strcpy, strcmp).
- 2026-11-19: To page 98, 5.6 done (line sort with pointer arrays).
- 2026-11-20: To page 103, 5.7 to 5.9 done (multi-dimensional arrays, pointer array initialization, pointers vs. multi-dimensional arrays) and into 5.10.
- 2026-11-23: To page 105, 5.10 done (command-line arguments, find with -x and -n flags).
- 2026-11-24: To page 108, 5.11 done (pointers to functions).
- 2026-11-25: To page 113, chapter 5 done; 5.12 read for the declaration-reading rule and const placement, then to page 115, 6.1 done (basics of structures).
- 2026-11-26: To page 117, 6.2 done (structures and functions, the -> operator and its precedence).
- 2026-12-05: To page 121, 6.3 keyword counter read (arrays of structures: keytab, binsearch and getword).
- 2026-12-06: To page 123, 6.3 done and into 6.4 (pointers to structures: binsearch rewritten with pointers, one-past-the-end address).
- 2026-12-07: To page 127, 6.4 done and into 6.5 (self-referential structures: word-frequency binary tree with addtree and treeprint, talloc and strdup on malloc, alignment and void *).
- 2026-12-08: To page 129, 6.5 and 6.6 done (table lookup: hash table as an array of linked lists, hash, lookup and install, strdup as malloc plus copy with its NULL check, and #define forever for (;;)), then to page 130, 6.7 done (typedef: the new name sits where a variable name would, aliases for function-pointer types like PFI, and its two uses, portability and documentation), then to page 134, chapter 6 done (6.8 unions with a type tag kept alongside, 6.9 bit-fields against the mask idioms for flags).
- 2026-12-11: To page 136, 7.1 done (standard input and output: redirection with < and >, pipes, and the program unchanged either way), then to page 138, 7.2 done (formatted output: printf conversions, printf("%s", s) over printf(s), and sprintf into a buffer that must be big enough).
- 2026-12-12: To page 139, 7.3 done (variable-length argument lists: minprintf with va_list, va_start, va_arg and va_end, and va_arg as a macro that takes a type name), then to page 141, 7.4 done (formatted input: scanf, sscanf and fscanf, every argument a pointer, the h, l and L size prefixes, field widths and assignment suppression).
- 2026-12-13: To page 144, 7.5 done (file access: fopen turning a file name into a FILE pointer, getc and putc, fclose, cat over named files, and stdin, stdout and stderr as streams opened before main; stdio buffering and why stderr is unbuffered), then to page 145, 7.6 done (error handling: cat rewritten to report on stderr so messages survive redirection, exit and the status the shell sees, return against exit, ferror and feof, and fflush).
- 2026-12-15: To page 151, 7.7 and 7.8 done, finishing chapter 7 (line input and output: fgets and fputs, why fgets keeps the newline and gets is unsafe; string functions, running other programs with system, malloc, calloc and free and what may be freed, rand and RAND_MAX; file descriptors and the cost of a system call), to the start of chapter 8.
- 2026-12-18: To page 153, 8.1 and 8.2 done (file descriptors as small integers standing for open files, with 0, 1 and 2 set up by the shell and redirected by it without the program knowing; read and write, their return values, and why buffer size sets the number of system calls; a buffered getchar built on read with static variables), to 8.3 (open, creat, close, unlink).
- 2026-12-20: To page 155, 8.3 done (open with its flags and creat with permission bits in octal, descriptor numbers handed out lowest free first, close, unlink removing a name rather than the open file; a cp built from them, and an error function that forwards its arguments with va_list and vfprintf), then to page 156, 8.4 done (lseek setting the file position directly, appending with an offset from the end, and a get function reading from any position), to 8.5 (an implementation of fopen and getc).

## A Tour of C++

- 2026-09-28: Pages 1 to 3.
- 2026-09-29: Page 4.

## Computer Systems: A Programmer's Perspective

- 2026-12-11: Started. 1.1 and 1.2 done (information is bits plus context; how a source file becomes an executable through the preprocessor, compiler, assembler and linker), to the start of 1.3 on page 42. 5 of 623 pages.
- 2026-12-12: To page 45, 1.3 done (why knowing the compilation system pays off: performance, link-time errors, security holes) and into 1.4 (the shell running hello; hardware organization: buses, I/O devices, main memory, and the processor with its program counter, registers and ALU). 8 of 623 pages.
- 2026-12-13: To page 47, 1.4 done (the four things a processor does: load, store, operate and jump; running hello traced through the hardware, from the typed command to the string on the display) and at the start of 1.5 (caches matter). 10 of 623 pages.
- 2026-12-14: Through page 50, 1.5 and 1.6 done (caches matter: small fast SRAM caches between the processor and the slower DRAM main memory, and why SRAM is static and DRAM needs refreshing; the memory hierarchy, where each level holds copies of data fetched from the slower level below it, from registers down to remote storage), and into the opening of 1.7 (the operating system manages the hardware). 14 of 623 pages.
- 2026-12-15: Through page 53, 1.7.1 and 1.7.2 done (processes, context switching and what state is saved and restored, the kernel and system calls, threads), to virtual memory on page 54. 17 of 623 pages.
- 2026-12-16: Through page 59, 1.7.3 to 1.9.1 done, talked through aloud (virtual memory and the layout of a process address space, files, networks as another I/O device, Amdahl's law), to concurrency and parallelism in 1.9.2. 23 of 623 pages.
- 2026-12-20: Through page 61, thread-level concurrency in 1.9.2 done (uniprocessors against multiprocessors, with multi-core and hyperthreading as two kinds of multiprocessor; a multi-core chip as cores with private registers, L1 and L2 caches sharing an L3 cache and main memory; hyperthreading as one core holding two sets of registers and program counters over shared execution hardware, switching between threads every cycle where a context switch costs about 20,000), then through page 63, chapter 1 done (instruction-level parallelism: pipelining and superscalar processors finishing more than one instruction a cycle; SIMD, one instruction operating on several values at once; 1.9.3 on abstractions, with the instruction set architecture hiding the processor, files hiding I/O devices, virtual memory hiding memory, processes hiding all three and the virtual machine hiding the whole computer; the chapter summary), to chapter 2 on page 70. 27 of 623 pages.
- 2026-12-21: Through page 77, 2.1.1 and 2.1.2 done (the chapter's opening on unsigned, two's-complement and floating-point encodings, with integer overflow that stays associative against floating-point rounding that does not; hexadecimal notation and converting between hex, binary and decimal; word size as the width of a pointer, which caps the virtual address space at 2^w bytes; the sizes of the C data types on 32-bit and 64-bit programs, with float at 4 bytes and double at 8), then through page 79 and partway down page 80, into 2.1.3 (addressing and byte ordering: a multi-byte object addressed by its lowest byte; little endian storing the least significant byte first against big endian, with the order inside each value reversed and nothing else; where byte order shows, in network data converted with htonl and its relatives, in disassembly where 43 0b 20 00 is the constant 0x200b43, and in casts and unions that view an object as raw bytes), to the show_bytes paragraph on page 80. 37 of 623 pages.
- 2026-12-30: Cut the reading plan from 623 to 507 pages after going through the section list: out go the remaining byte-order examples in 2.1.3, Boolean algebra and bit operations, the proofs behind integer arithmetic, and later the profiler case study, relocation, signal-handler writing, the allocator's full code and the I/O helper packages. Pages read stay at 37. Next is 2.1.9 (shift operations) on page 93. 37 of 507 pages.
- 2026-12-31: Pages 93 and 94, 2.1.9 done (shift operations: left shift drops the high bits and fills with zeros for signed and unsigned alike; right shift is logical for unsigned, filling with zeros, and arithmetic for signed, filling with copies of the sign bit so a negative number stays negative; a left shift is correct until the leftmost bit changes; shifting by the word size or more is undefined, and addition binds tighter than shifts), to 2.2.3 (two's-complement encodings) on page 100. 39 of 507 pages. Then revised the reading plan from 507 to 572 pages after rating every section of the book from its text. Back in: bit-level operations, what integer overflow does and how to detect it, the floating-point example numbers, unions, the frame pointer, floating-point machine code, profiling, relocation entries, position-independent code and library interposition, the rules for safe signal handlers, the allocator implementation, and the read and write loops that handle short counts. Out: practice-problem pages that repeat a point, processor history, the for-loop restatement, exploit history, waitpid and signal-sending detail, and the parts of chapter 10 that K&R chapter 8 covers. Pages read stay at 39. Next is page 88 (bit vectors as sets and masks), then 2.1.7 and 2.1.8 on pages 90 to 92, then 2.2.3 on page 100. 39 of 572 pages.
- 2027-01-01: The part of 2.1.6 on bit vectors as sets and masks, then 2.1.7 and 2.1.8 done (bit-level operations in C: the XOR swap, why it works from a ^ a = 0 and why it zeroes a value when both pointers are the same address, which is the bug in reversing an odd-length array; masks, x & 0xFF for the low byte, ~0 as all ones at any word size; setting and clearing bits with x | m and x & ~m, and building OR and XOR from those in Practice Problem 2.13; logical operators against bitwise ones, and short-circuit evaluation). Side questions: int is 4 bytes and a pointer 8 on a 64-bit machine, a register holds bits and the type only picks the instruction, memory aliasing. Next is 2.2.3 (two's-complement encodings). 43 of 572 pages.

## Competitive Programmer's Handbook

- 2026-10-16: To page 30 of 279, reading from the start of the book.

## Designing Data-Intensive Applications

- 2026-10-04: To page 23, chapter 1 done.
- 2026-10-10: To page 38, into chapter 2.
- 2026-12-11: Switched to a selective reading plan of 374 pages, counted as pages read and not by page number. Chapter 1 (25 pages) counts as done; chapter 2 restarts from its first page.

## An Interview Primer for Quantitative Finance

- 2026-10-18: Questions 1 (two dice) and 4 (Python negative indexing) solved and checked. 2 of 58 items.

## A Practical Guide to Quantitative Finance Interviews

- 2026-10-01: Chapter 2 at 17 of 37 problems, chapter 4 at 11 of 40.
- 2026-10-03: Section 3.1 done (limits and derivatives).
