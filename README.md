An 8-Bit CPU Emulator usimg Python

A simple 8-bit CPU emulator built in Python to simulate the basic architecture of a microprocessor.

This project demonstrates how registers, memory, flags, and an instruction set work together inside a CPU.

Architecture Overview

- 4 General Purpose Registers: A, B, C, D
- 256 Bytes of Memory
- Program Counter (PC)
- Zero Flag (Z)
- Carry Flag (C)
- Custom 8-bit Instruction Set

Instruction Set

| Opcode | Instruction | Description |
|--------|------------|------------|
| 0x00   | NOP        | No operation |
| 0x01   | LDA #val   | Load immediate value into A |
| 0x02   | LDB #val   | Load immediate value into B |
| 0x10   | ADD A,B    | A = A + B |
| 0x11   | SUB A,B    | A = A - B |
| 0x20   | STA addr   | Store A into memory[addr] |
| 0x21   | LDA addr   | Load memory[addr] into A |
| 0x30   | INC A      | Increment A |
| 0x31   | DEC A      | Decrement A |
| 0x40   | JMP addr   | Jump to address |
| 0x41   | JZ addr    | Jump if Zero flag set |
| 0xE0   | OUT A      | Print value of A |
| 0xFF   | HALT       | Stop execution |


Features

- Arithmetic operations
- Memory read/write
- Conditional branching
- Flag updates (Zero & Carry)
- Step-by-step execution trace
- Loop demonstration program

Example Programs

 1
- Performs arithmetic operations
- Stores and retrieves memory
- Demonstrates flag behavior

 2
- Countdown loop (5 → 0)
- Demonstrates conditional jump

How to Run- 

python cpuemulator.py