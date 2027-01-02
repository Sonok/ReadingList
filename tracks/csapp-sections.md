# CS:APP, section by section

The [CS:APP reading plan](systems.md) as one list in reading order. Work down it and tick each line when it is read.
Page counts are the pages the plan counts for that line; they add up to 572. A note starting with "Only" says which
part of a section the plan counts. Reading the whole section instead is fine.

## Chapter 1: A Tour of Computer Systems

- [x] 1.1 to 1.10, the whole chapter (27 pages)

## Chapter 2: Representing and Manipulating Information

- [x] 2.1 to 2.1.2 Information Storage; Hexadecimal Notation; Data Sizes (8 pages)
- [x] 2.1.3 Addressing and Byte Ordering (2 pages) Only: little and big endian defined.
- [x] 2.1.6 Introduction to Boolean Algebra (1 page) Only: XOR as its own inverse; bit vectors as sets and masks.
- [x] 2.1.7 Bit-Level Operations in C (2 pages)
- [x] 2.1.8 Logical Operations in C (1 page)
- [x] 2.1.9 Shift Operations in C (2 pages)
- [ ] 2.2.3 Two's-Complement Encodings (3 pages) Only: definition, range and the important bit patterns.
- [ ] 2.2.4 Conversions between Signed and Unsigned (4 pages)
- [ ] 2.2.5 Signed versus Unsigned in C (2 pages)
- [ ] 2.2.6 Expanding the Bit Representation of a Number (4 pages) Only: zero and sign extension; order of conversion.
- [ ] 2.2.7 Truncating Numbers (2 pages)
- [ ] 2.2.8 Advice on Signed versus Unsigned (1 page)
- [ ] 2.3 to 2.3.1 Integer Arithmetic; Unsigned Addition (6 pages)
- [ ] 2.3.2 Two's-Complement Addition (4 pages) Only: the rule; examples, detecting overflow, practice problems.
- [ ] 2.3.3 to 2.3.4 Two's-Complement Negation; Unsigned Multiplication (2 pages)
- [ ] 2.3.5 Two's-Complement Multiplication (3 pages) Only: truncation and bit-level equivalence; checking for overflow, and the XDR vulnerability.
- [ ] 2.3.6 Multiplying by Constants (2 pages)
- [ ] 2.3.7 Dividing by Powers of 2 (4 pages)
- [ ] 2.3.8 Final Thoughts on Integer Arithmetic (2 pages)
- [ ] 2.4.1 Fractional Binary Numbers (2 pages)
- [ ] 2.4.2 IEEE Floating-Point Representation (3 pages)
- [ ] 2.4.3 Example Numbers (5 pages)
- [ ] 2.4.4 Rounding (2 pages)
- [ ] 2.4.5 Floating-Point Operations (1 page) Only: addition is not associative.
- [ ] 2.4.6 Floating Point in C (2 pages)
- [ ] 2.5 Summary (1 page)

## Chapter 3: Machine-Level Representation of Programs

- [ ] 3.2 to 3.2.1 Machine-Level Code (2 pages)
- [ ] 3.2.2 Code Examples (3 pages)
- [ ] 3.2.3 Notes on Formatting (2 pages)
- [ ] 3.3 Data Formats (2 pages)
- [ ] 3.4 Accessing Information (1 page)
- [ ] 3.4.1 Operand Specifiers (2 pages)
- [ ] 3.4.2 Data Movement Instructions (4 pages)
- [ ] 3.4.3 Data Movement Example (3 pages)
- [ ] 3.4.4 Pushing and Popping Stack Data (2 pages)
- [ ] 3.5 to 3.5.1 Arithmetic and Logical Operations; Load Effective Address (3 pages)
- [ ] 3.5.2 to 3.5.3 Unary and Binary Operations; Shift Operations (2 pages)
- [ ] 3.5.4 Discussion (1 page)
- [ ] 3.5.5 Special Arithmetic Operations (3 pages)
- [ ] 3.6 to 3.6.1 Control; Condition Codes (2 pages)
- [ ] 3.6.2 Accessing the Condition Codes (3 pages)
- [ ] 3.6.3 Jump Instructions (2 pages)
- [ ] 3.6.4 Jump Instruction Encodings (2 pages)
- [ ] 3.6.5 Implementing Conditional Branches with Conditional Control (4 pages)
- [ ] 3.6.6 Implementing Conditional Branches with Conditional Moves (6 pages)
- [ ] 3.6.7 Loops (8 pages) Only: do-while and while loops; the for-loop part is left out.
- [ ] 3.6.8 Switch Statements (5 pages)
- [ ] 3.7 to 3.7.1 Procedures; The Run-Time Stack (3 pages)
- [ ] 3.7.2 Control Transfer (4 pages)
- [ ] 3.7.3 Data Transfer (3 pages)
- [ ] 3.7.4 Local Storage on the Stack (3 pages)
- [ ] 3.7.5 Local Storage in Registers (2 pages)
- [ ] 3.7.6 Recursive Procedures (2 pages)
- [ ] 3.8 to 3.8.1 Array Allocation and Access; Basic Principles (2 pages)
- [ ] 3.8.2 Pointer Arithmetic (1 page)
- [ ] 3.8.3 Nested Arrays (2 pages)
- [ ] 3.8.4 Fixed-Size Arrays (2 pages)
- [ ] 3.9 to 3.9.1 Heterogeneous Data Structures; Structures (2 pages) Only: layout and field offsets; field access in machine code.
- [ ] 3.9.2 Unions (4 pages)
- [ ] 3.9.3 Data Alignment (3 pages)
- [ ] 3.10 to 3.10.1 Combining Control and Data; Understanding Pointers (3 pages)
- [ ] 3.10.2 Life in the Real World: Using the gdb Debugger (1 page)
- [ ] 3.10.3 Out-of-Bounds Memory References and Buffer Overflow (3 pages) Only: the mechanism.
- [ ] 3.10.4 Thwarting Buffer Overflow Attacks (2 pages) Only: stack corruption detection (the canary).
- [ ] 3.10.5 Supporting Variable-Size Stack Frames (3 pages)
- [ ] 3.11 Floating-Point Code: introduction and the register set (3 pages)
- [ ] 3.11.1 Floating-Point Movement and Conversion Operations (2 pages) Only: the instructions.
- [ ] 3.11.2 Floating-Point Code in Procedures (1 page)
- [ ] 3.11.3 Floating-Point Arithmetic Operations (2 pages)
- [ ] 3.11.4 Defining and Using Floating-Point Constants (1 page)
- [ ] 3.11.5 Using Bitwise Operations in Floating-Point Code (1 page)
- [ ] 3.11.6 Floating-Point Comparison Operations (3 pages)
- [ ] 3.11.7 to 3.12 Observations about Floating-Point Code and Summary (1 page)

## Chapter 5: Optimizing Program Performance

- [ ] Chapter opening (2 pages)
- [ ] 5.1 Capabilities and Limitations of Optimizing Compilers (4 pages)
- [ ] 5.2 Expressing Program Performance (2 pages)
- [ ] 5.3 Program Example (4 pages)
- [ ] 5.4 Eliminating Loop Inefficiencies (4 pages)
- [ ] 5.5 Reducing Procedure Calls (2 pages)
- [ ] 5.6 Eliminating Unneeded Memory References (3 pages)
- [ ] 5.7 Understanding Modern Processors (1 page)
- [ ] 5.7.1 Overall Operation (5 pages)
- [ ] 5.7.2 Functional Unit Performance (2 pages)
- [ ] 5.7.3 An Abstract Model of Processor Operation (6 pages)
- [ ] 5.8 Loop Unrolling (5 pages)
- [ ] 5.9 to 5.9.1 Enhancing Parallelism; Multiple Accumulators (5 pages)
- [ ] 5.9.2 Reassociation Transformation (4 pages) The second set of data-flow graphs is left out.
- [ ] 5.10 Summary of Results for Optimizing Combining Code (1 page)
- [ ] 5.11 to 5.11.1 Some Limiting Factors; Register Spilling (1 page)
- [ ] 5.11.2 Branch Prediction and Misprediction Penalties (4 pages)
- [ ] 5.12 to 5.12.1 Understanding Memory Performance; Load Performance (2 pages)
- [ ] 5.12.2 Store Performance (6 pages)
- [ ] 5.13 Life in the Real World: Performance Improvement Techniques (1 page)
- [ ] 5.14 to 5.14.1 Identifying and Eliminating Performance Bottlenecks; Program Profiling (3 pages)
- [ ] 5.14.2 Using a Profiler to Guide Optimization (3 pages)
- [ ] 5.15 Summary (1 page)

## Chapter 6: The Memory Hierarchy

- [ ] Chapter opening (1 page)
- [ ] 6.1.2 Disk Storage (2 pages) Only: accessing disks (memory-mapped I/O, DMA, interrupts).
- [ ] 6.2 Locality (2 pages)
- [ ] 6.2.1 to 6.2.2 Locality of References to Program Data; Locality of Instruction Fetches (2 pages)
- [ ] 6.2.3 Summary of Locality (1 page)
- [ ] 6.3 The Memory Hierarchy (1 page)
- [ ] 6.3.1 Caching in the Memory Hierarchy (4 pages)
- [ ] 6.3.2 Summary of Memory Hierarchy Concepts (1 page)
- [ ] 6.4 to 6.4.1 Cache Memories; Generic Cache Memory Organization (2 pages)
- [ ] 6.4.2 Direct-Mapped Caches (7 pages)
- [ ] 6.4.3 Set Associative Caches (2 pages)
- [ ] 6.4.4 Fully Associative Caches (3 pages)
- [ ] 6.4.5 Issues with Writes (1 page)
- [ ] 6.4.6 to 6.4.7 Anatomy of a Real Cache Hierarchy; Performance Impact of Cache Parameters (2 pages)
- [ ] 6.5 Writing Cache-Friendly Code (6 pages)
- [ ] 6.6 to 6.6.1 Putting It Together; The Memory Mountain (3 pages)
- [ ] 6.6.2 Rearranging Loops to Increase Spatial Locality (4 pages)
- [ ] 6.6.3 Exploiting Locality in Your Programs (1 page)

## Chapter 7: Linking

- [ ] 7.1 Compiler Drivers (1 page)
- [ ] 7.2 Static Linking (1 page)
- [ ] 7.3 Object Files (1 page)
- [ ] 7.4 Relocatable Object Files (1 page)
- [ ] 7.5 Symbols and Symbol Tables (4 pages)
- [ ] 7.6 Symbol Resolution (1 page)
- [ ] 7.6.1 How Linkers Resolve Duplicate Symbol Names (4 pages)
- [ ] 7.6.2 Linking with Static Libraries (3 pages) Only: the definition, then archives, ar and the libvector example.
- [ ] 7.6.3 How Linkers Use Static Libraries to Resolve References (1 page)
- [ ] 7.7 Relocation (1 page)
- [ ] 7.7.1 Relocation Entries (1 page)
- [ ] 7.8 Executable Object Files (2 pages)
- [ ] 7.9 Loading Executable Object Files (1 page)
- [ ] 7.10 Dynamic Linking with Shared Libraries (3 pages)
- [ ] 7.11 Loading and Linking Shared Libraries from Applications (2 pages) Only: the idea and the dlopen interface.
- [ ] 7.12 Position-Independent Code (PIC) (3 pages)
- [ ] 7.13 Library Interpositioning (1 page)
- [ ] 7.13.1 to 7.13.2 Compile-Time and Link-Time Interpositioning (2 pages)
- [ ] 7.13.3 Run-Time Interpositioning (3 pages)
- [ ] 7.14 Tools for Manipulating Object Files (1 page)
- [ ] 7.15 Summary (same page)

## Chapter 8: Exceptional Control Flow

- [ ] Chapter opening (1 page)
- [ ] 8.1 Exceptions (1 page)
- [ ] 8.1.1 Exception Handling (2 pages)
- [ ] 8.1.2 Classes of Exceptions (3 pages)
- [ ] 8.1.3 Exceptions in Linux/x86-64 Systems (3 pages)
- [ ] 8.2 to 8.2.2 Processes: the abstraction, Logical Control Flow, Concurrent Flows (2 pages)
- [ ] 8.2.3 Private Address Space (1 page)
- [ ] 8.2.4 User and Kernel Modes (1 page)
- [ ] 8.2.5 Context Switches (1 page)
- [ ] 8.3 System Call Error Handling (1 page)
- [ ] 8.4 to 8.4.1 Process Control; Obtaining Process IDs (1 page)
- [ ] 8.4.2 Creating and Terminating Processes (4 pages)
- [ ] 8.4.3 Reaping Child Processes (2 pages) Only: zombies, reaping and what waitpid does by default.
- [ ] 8.4.5 Loading and Running Programs (1 page) Only: what execve does.
- [ ] 8.4.6 Using fork and execve to Run Programs (3 pages) Only: the minimal shell.
- [ ] 8.5 Signals (1 page)
- [ ] 8.5.1 Signal Terminology (1 page)
- [ ] 8.5.3 Receiving Signals (2 pages)
- [ ] 8.5.4 Blocking and Unblocking Signals (2 pages)
- [ ] 8.5.5 Writing Signal Handlers (2 pages) Only: why handlers are hard and the guidelines G0 to G5.
- [ ] 8.7 Tools for Manipulating Processes (1 page)
- [ ] 8.8 Summary (1 page)

## Chapter 9: Virtual Memory

- [ ] Chapter opening (1 page)
- [ ] 9.1 to 9.2 Physical and Virtual Addressing; Address Spaces (2 pages)
- [ ] 9.3 VM as a Tool for Caching: virtual and physical pages (1 page)
- [ ] 9.3.1 DRAM Cache Organization (1 page)
- [ ] 9.3.2 to 9.3.4 Page Tables; Page Hits; Page Faults (3 pages)
- [ ] 9.3.5 to 9.3.6 Allocating Pages; Locality to the Rescue Again (1 page)
- [ ] 9.4 VM as a Tool for Memory Management (1 page)
- [ ] 9.5 VM as a Tool for Memory Protection (1 page)
- [ ] 9.6 Address Translation: page numbers, offsets, hits and faults (4 pages)
- [ ] 9.6.1 to 9.6.2 Integrating Caches and VM; Speeding Up Address Translation with a TLB (2 pages)
- [ ] 9.6.3 Multi-Level Page Tables (2 pages)
- [ ] 9.6.4 Putting It Together: End-to-End Address Translation (4 pages)
- [ ] 9.7 to 9.7.1 Case Study: The Intel Core i7/Linux Memory System; Core i7 Address Translation (3 pages)
- [ ] 9.7.2 Linux Virtual Memory System (5 pages)
- [ ] 9.8 Memory Mapping: file-backed and anonymous areas, swap (1 page)
- [ ] 9.8.1 Shared Objects Revisited (2 pages)
- [ ] 9.8.2 The fork Function Revisited (1 page)
- [ ] 9.8.3 The execve Function Revisited (same page)
- [ ] 9.8.4 User-Level Memory Mapping with the mmap Function (2 pages)
- [ ] 9.9 Dynamic Memory Allocation: the heap, explicit and implicit allocators (1 page)
- [ ] 9.9.1 The malloc and free Functions (3 pages)
- [ ] 9.9.3 Allocator Requirements and Goals (2 pages)
- [ ] 9.9.4 Fragmentation (1 page)
- [ ] 9.9.5 Implementation Issues (same page)
- [ ] 9.9.6 Implicit Free Lists (2 pages)
- [ ] 9.9.7 to 9.9.10 Placing Allocated Blocks; Splitting Free Blocks; Getting Additional Heap Memory; Coalescing Free Blocks (2 pages)
- [ ] 9.9.11 Coalescing with Boundary Tags (3 pages)
- [ ] 9.9.12 Putting It Together: Implementing a Simple Allocator (8 pages)
- [ ] 9.9.13 Explicit Free Lists (1 page)
- [ ] 9.9.14 Segregated Free Lists (3 pages)
- [ ] 9.11 to 9.11.5 Common Memory-Related Bugs, first five: bad pointers, uninitialized memory, stack overflow, wrong sizeof, off-by-one (3 pages)
- [ ] 9.11.8 to 9.11.9 Referencing Nonexistent Variables; Referencing Data in Free Heap Blocks (1 page)
- [ ] 9.11.10 Introducing Memory Leaks (1 page)
- [ ] 9.12 Summary (same page)

## Chapter 10: System-Level I/O

- [ ] 10.4 Reading and Writing Files (2 pages)
- [ ] 10.5 to 10.5.1 Robust Reading and Writing with the Rio Package: overview, and the interface of rio_readn and rio_writen (1 page)
- [ ] 10.5.2 Rio Buffered Input Functions (3 pages) Only: interface, Figure 10.4 and the usage example (through Figure 10.6).
- [ ] 10.8 Sharing Files (3 pages)
- [ ] 10.9 I/O Redirection (2 pages)
- [ ] 10.12 Summary (1 page)

## Chapter 11: Network Programming

- [ ] 11.2 Networks (5 pages)
- [ ] 11.3 The Global IP Internet (1 page)
- [ ] 11.3.1 IP Addresses (2 pages)
- [ ] 11.3.3 Internet Connections (3 pages)
- [ ] 11.4 to 11.4.6 The Sockets Interface: road map, socket address structures, socket, connect, bind, listen, accept (5 pages)
- [ ] 11.4.7 Host and Service Conversion (2 pages) Only: what getaddrinfo does and returns.
- [ ] 11.4.8 Helper Functions for the Sockets Interface (2 pages)
- [ ] 11.4.9 Example Echo Client and Server (4 pages)
- [ ] 11.6 The Tiny Web Server (1 page) Only: aside on prematurely closed connections (SIGPIPE and EPIPE).

## Chapter 12: Concurrent Programming

- [ ] Chapter opening (1 page)
- [ ] 12.1 to 12.1.2 Concurrent Programming with Processes (4 pages)
- [ ] 12.2 Concurrent Programming with I/O Multiplexing (3 pages)
- [ ] 12.2.1 A Concurrent Event-Driven Server Based on I/O Multiplexing (5 pages)
- [ ] 12.2.2 Pros and Cons of I/O Multiplexing (1 page)
- [ ] 12.3 to 12.3.1 Concurrent Programming with Threads; Thread Execution Model (1 page)
- [ ] 12.3.2 Posix Threads (1 page)
- [ ] 12.3.3 to 12.3.7 Pthreads reference: Creating, Terminating, Reaping, Detaching and Initializing Threads (3 pages)
- [ ] 12.3.8 A Concurrent Server Based on Threads (1 page)
- [ ] 12.4 to 12.4.3 Shared Variables in Threaded Programs (3 pages)
- [ ] 12.5 Synchronizing Threads with Semaphores (4 pages)
- [ ] 12.5.1 Progress Graphs (2 pages)
- [ ] 12.5.2 Semaphores (1 page)
- [ ] 12.5.3 Using Semaphores for Mutual Exclusion (2 pages)
- [ ] 12.5.4 Using Semaphores to Schedule Shared Resources (4 pages)
- [ ] 12.5.5 A Concurrent Server Based on Prethreading, starting from the readers-writers solution that ends 12.5.4 (5 pages)
- [ ] 12.6 Using Threads for Parallelism (7 pages)
- [ ] 12.7 to 12.7.1 Other Concurrency Issues; Thread Safety (3 pages)
- [ ] 12.7.2 Reentrancy (1 page)
- [ ] 12.7.3 Using Existing Library Functions in Threaded Programs (1 page)
- [ ] 12.7.4 Races (2 pages)
- [ ] 12.7.5 Deadlocks (3 pages)
