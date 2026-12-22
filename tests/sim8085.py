"""Tiny Intel 8085 interpreter: supports the instructions used in these exercises.

Not a full emulator: it runs the source directly (no machine code), which is
enough to check that each program leaves the right values in memory or ports.
"""
import re

REGS = "BCDEHLMA"


def parse_number(tok):
    tok = tok.strip().upper()
    if tok.endswith("H"):
        return int(tok[:-1], 16)
    return int(tok)


class CPU:
    def __init__(self, source, memory=None):
        self.mem = bytearray(0x10000)
        for addr, value in (memory or {}).items():
            self.mem[addr] = value
        self.r = dict.fromkeys("ABCDEHL", 0)
        self.sp, self.pc = 0xFFFF, 0
        self.z = self.cy = self.s = 0
        self.ports = {}
        self.program, self.labels = [], {}
        for line in source.splitlines():
            line = line.split(";")[0].strip()
            while ":" in line:
                label, line = line.split(":", 1)
                self.labels[label.strip()] = len(self.program)
                line = line.strip()
            if line:
                op, *rest = line.split(None, 1)
                args = [a.strip() for a in rest[0].split(",")] if rest else []
                self.program.append((op.upper(), args))

    # registers (M = memory at HL)
    def hl(self):
        return self.r["H"] << 8 | self.r["L"]

    def get(self, reg):
        return self.mem[self.hl()] if reg == "M" else self.r[reg]

    def set(self, reg, value):
        value &= 0xFF
        if reg == "M":
            self.mem[self.hl()] = value
        else:
            self.r[reg] = value

    def flags(self, value):
        self.z = int(value & 0xFF == 0)
        self.s = int(value & 0x80 != 0)

    def compare(self, value):
        self.cy = int(self.r["A"] < value)
        self.flags(self.r["A"] - value)

    def pair(self, name, value):
        if name == "SP":
            self.sp = value & 0xFFFF
        else:
            hi, lo = {"B": "BC", "D": "DE", "H": "HL"}[name]
            self.r[hi], self.r[lo] = value >> 8 & 0xFF, value & 0xFF

    def pair_value(self, name):
        hi, lo = {"B": "BC", "D": "DE", "H": "HL"}[name]
        return self.r[hi] << 8 | self.r[lo]

    def push(self, value):
        self.sp = (self.sp - 2) & 0xFFFF
        self.mem[self.sp], self.mem[self.sp + 1] = value & 0xFF, value >> 8

    def pop(self):
        value = self.mem[self.sp] | self.mem[self.sp + 1] << 8
        self.sp = (self.sp + 2) & 0xFFFF
        return value

    def run(self, max_steps=100_000, until=None):
        """Run until HLT, until `until(cpu)` is true, or max_steps."""
        for _ in range(max_steps):
            if until and until(self):
                return "until"
            if self.pc >= len(self.program):
                raise RuntimeError("ran past the end of the program (missing HLT?)")
            op, a = self.program[self.pc]
            self.pc += 1
            jump = {"JMP": True, "JZ": self.z, "JNZ": not self.z,
                    "JC": self.cy, "JNC": not self.cy}
            if op == "HLT":
                return "hlt"
            elif op == "NOP":
                pass
            elif op == "MVI":
                self.set(a[0], parse_number(a[1]))
            elif op == "MOV":
                self.set(a[0], self.get(a[1]))
            elif op == "LXI":
                self.pair(a[0], parse_number(a[1]))
            elif op == "LDA":
                self.r["A"] = self.mem[parse_number(a[0])]
            elif op == "STA":
                self.mem[parse_number(a[0])] = self.r["A"]
            elif op == "ADD":
                total = self.r["A"] + self.get(a[0])
                self.cy = int(total > 0xFF)
                self.r["A"] = total & 0xFF
                self.flags(total)
            elif op == "ANI":
                self.r["A"] &= parse_number(a[0])
                self.cy = 0
                self.flags(self.r["A"])
            elif op == "CMP":
                self.compare(self.get(a[0]))
            elif op == "CPI":
                self.compare(parse_number(a[0]))
            elif op in ("INR", "DCR"):
                value = self.get(a[0]) + (1 if op == "INR" else -1)
                self.set(a[0], value)
                self.flags(value)
            elif op in ("INX", "DCX"):
                self.pair(a[0], self.pair_value(a[0]) + (1 if op == "INX" else -1))
            elif op == "OUT":
                self.ports[parse_number(a[0])] = self.r["A"]
            elif op in jump:
                if jump[op]:
                    self.pc = self.labels[a[0]]
            elif op == "CALL":
                self.push(self.pc)
                self.pc = self.labels[a[0]]
            elif op == "RET":
                self.pc = self.pop()
            elif op == "PUSH" and a[0] == "PSW":
                self.push(self.r["A"] << 8 | self.z << 6 | self.cy)
            elif op == "POP" and a[0] == "PSW":
                value = self.pop()
                self.r["A"], self.z, self.cy = value >> 8, value >> 6 & 1, value & 1
            else:
                raise ValueError(f"unsupported instruction: {op} {a}")
        return "steps"
