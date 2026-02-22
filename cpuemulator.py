# Simple 8-bit CPU Emulator
class CPU8Bit:
    def __init__(self):
        self.registers = {'A': 0, 'B': 0, 'C': 0, 'D': 0}
        self.memory = [0] * 256
        self.pc = 0
        self.flags = {'Z': False, 'C': False}
        self.halted = False
        
    def load_program(self, program, start=0):
        for i, byte in enumerate(program):
            self.memory[start + i] = byte & 0xFF
        self.pc = start
        
    def fetch(self):
        byte = self.memory[self.pc]
        self.pc = (self.pc + 1) & 0xFF
        return byte
    
    def execute(self):
        opcode = self.fetch()
        if opcode == 0x00: return 'NOP'
        elif opcode == 0xFF:
            self.halted = True
            return 'HALT'
        elif opcode == 0x01:
            val = self.fetch()
            self.registers['A'] = val
            return f'LDA #{val}'
        elif opcode == 0x02:
            val = self.fetch()
            self.registers['B'] = val
            return f'LDB #{val}'
        elif opcode == 0x10:
            result = self.registers['A'] + self.registers['B']
            self.flags['C'] = result > 255
            self.registers['A'] = result & 0xFF
            self.flags['Z'] = self.registers['A'] == 0
            return f'ADD A,B -> A={self.registers["A"]}'
        elif opcode == 0x11:
            result = self.registers['A'] - self.registers['B']
            self.flags['C'] = result < 0
            self.registers['A'] = result & 0xFF
            self.flags['Z'] = self.registers['A'] == 0
            return f'SUB A,B -> A={self.registers["A"]}'
        elif opcode == 0x20:
            addr = self.fetch()
            self.memory[addr] = self.registers['A']
            return f'STA [{addr}]'
        elif opcode == 0x21:
            addr = self.fetch()
            self.registers['A'] = self.memory[addr]
            return f'LDA [{addr}] -> A={self.registers["A"]}'
        elif opcode == 0x30:
            self.registers['A'] = (self.registers['A'] + 1) & 0xFF
            self.flags['Z'] = self.registers['A'] == 0
            return f'INC A -> A={self.registers["A"]}'
        elif opcode == 0x31:
            self.registers['A'] = (self.registers['A'] - 1) & 0xFF
            self.flags['Z'] = self.registers['A'] == 0
            return f'DEC A -> A={self.registers["A"]}'
        elif opcode == 0x40:
            addr = self.fetch()
            self.pc = addr
            return f'JMP {addr}'
        elif opcode == 0x41:
            addr = self.fetch()
            if self.flags['Z']:
                self.pc = addr
                return f'JZ {addr} (taken)'
            return f'JZ {addr} (skip)'
        elif opcode == 0xE0:
            return f'OUT A = {self.registers["A"]} (0x{self.registers["A"]:02X}, bin:{self.registers["A"]:08b})'
        return f'??? (0x{opcode:02X})'
    
    def state(self):
        return f'PC:{self.pc:02X} A:{self.registers["A"]:02X} B:{self.registers["B"]:02X} Z:{int(self.flags["Z"])} C:{int(self.flags["C"])}'
    
    def run(self, max_cycles=100):
        cycles = 0
        print('=' * 65)
        print('           8-BIT CPU EMULATOR v1.0')
        print('=' * 65)
        print(f'Initial: {self.state()}')
        print('-' * 65)
        while not self.halted and cycles < max_cycles:
            pc_before = self.pc
            instr = self.execute()
            cycles += 1
            print(f'[{cycles:03d}] PC:{pc_before:02X} | {instr:30s} | {self.state()}')
        print('-' * 65)
        print(f'Done. Cycles: {cycles} | Final: {self.state()}')
        print('=' * 65)


# Demo: Calculate 25 + 17, subtract 10, store/load memory
program = [0x01,25, 0x02,17, 0x10, 0xE0, 0x02,10, 0x11, 0xE0, 0x20,0x80, 0x01,0, 0xE0, 0x21,0x80, 0xE0, 0x30, 0x30, 0xE0, 0xFF]
cpu = CPU8Bit()
cpu.load_program(program)
cpu.run()

print('\n' + '=' * 65)
print('           DEMO 2: Counting Loop (5 to 0)')
print('=' * 65)
loop = [0x01,5, 0xE0, 0x31, 0x41,8, 0x40,2, 0xFF]
cpu2 = CPU8Bit()
cpu2.load_program(loop)
cpu2.run()
