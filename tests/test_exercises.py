"""Runs every exercise with sample data and checks the result.  Usage: python3 tests/test_exercises.py"""
import pathlib
import random
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sim8085 import CPU  # noqa: E402

EX = pathlib.Path(__file__).parent.parent / "exercises"
failures = 0


def load(name, memory=None):
    return CPU((EX / name).read_text(), memory)


def check(description, condition):
    global failures
    print(("PASS " if condition else "FAIL ") + description)
    failures += not condition


def array(values, start=0x9000):
    return {start + i: v for i, v in enumerate(values)}


# 1 and 2
for value in (0x03, 0x07, 0x20):
    cpu = load("01-store-if-less-than-7.asm", {0x9000: value})
    cpu.run()
    check(f"01: {value:02X}H -> 9010H = {cpu.mem[0x9010]:02X}H", cpu.mem[0x9010] == (value if value < 7 else 0))
    cpu = load("02-flag-if-7-or-more.asm", {0x9000: value})
    cpu.run()
    check(f"02: {value:02X}H -> 9010H = {cpu.mem[0x9010]:02X}H", cpu.mem[0x9010] == (0x0F if value >= 7 else 0))

# 3
data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
cpu = load("03-array-sum.asm", array(data))
cpu.run()
check(f"03: sum of {data} = {cpu.mem[0x9100]}", cpu.mem[0x9100] == sum(data))

# 4
for data in ([9, 7, 8, 3, 5, 6, 4, 10, 12, 11], [1, 5, 5, 5, 5, 5, 5, 5, 5, 5], [9, 9, 9, 9, 9, 9, 9, 9, 9, 2]):
    cpu = load("04-position-of-minimum.asm", array(data))
    check("04: program stops at HLT", cpu.run() == "hlt")
    check(f"04: minimum of {data} at position {cpu.mem[0x9100]}", cpu.mem[0x9100] == data.index(min(data)))

# 5 (infinite loop: stop when the port is written)
cpu = load("05-wait-for-value.asm", {0x9001: 0x00})
check("05: waits while 9001H != 03H", cpu.run(max_steps=500) == "steps" and 3 not in cpu.ports)
cpu.mem[0x9001] = 0x03
cpu.run(until=lambda c: 3 in c.ports)
check("05: outputs 01H on port 03H", cpu.ports.get(3) == 0x01)

# 6 (infinite loop: stop when the flag is cleared)
cpu = load("06-polling-subroutine.asm", {0x9001: 0xFF})
cpu.run(until=lambda c: c.mem[0x9001] == 0)
cpu.run(max_steps=50)
check("06: subroutine clears 9001H and returns to the loop", cpu.mem[0x9001] == 0 and cpu.sp == 0xFFFF)

# 7
random.seed(1)
data = [random.randrange(256) for _ in range(15)]
cpu = load("07-count-alarms.asm", array(data))
cpu.run()
expected = sum(1 for v in data if v & 0x40)
check(f"07: {expected} alarms -> port 05H = {cpu.ports.get(5)}", cpu.ports.get(5) == expected)

# 8
for data in ([5, 3, 9, 1, 7, 2, 8, 6, 4, 0], [10, 9, 8, 7, 6, 5, 4, 3, 2, 1], [random.randrange(256) for _ in range(10)]):
    cpu = load("08-bubble-sort.asm", array(data))
    cpu.run()
    result = list(cpu.mem[0x9000:0x900A])
    check(f"08: {data} -> {result}", result == sorted(data))

# 9
cpu = load("09-factorial.asm")
cpu.run()
check(f"09: 4! = {cpu.mem[0x9100]}", cpu.mem[0x9100] == 24)
for n in (1, 2, 3, 5):
    src = (EX / "09-factorial.asm").read_text().replace("MVI B,04H", f"MVI B,{n:02X}H")
    cpu = CPU(src)
    cpu.run()
    check(f"09: {n}! = {cpu.mem[0x9100]}", cpu.mem[0x9100] == [1, 1, 2, 6, 24, 120][n])

print("\nAll tests passed" if not failures else f"\n{failures} test(s) failed")
sys.exit(1 if failures else 0)
