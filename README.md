# Intel 8085 assembly exercises

![tests](https://github.com/andreabanuelos/8085-assembly/actions/workflows/tests.yml/badge.svg)
![Assembly](https://img.shields.io/badge/Assembly-Intel%208085-0071C5)

Lab exercises in **Intel 8085 assembly** from the Computer Structure course
(*Konputagailuen Egitura*) at **UPV/EHU**, 1st year, 2025/26: conditionals,
loops over arrays, I/O ports, polling, subroutines with the stack, bit masks,
sorting and multiplication without a multiply instruction.
Comments are in Basque.

| # | Exercise | Concepts |
| --- | --- | --- |
| 1 | [Copy a byte if it is less than 7](exercises/01-store-if-less-than-7.asm) | `CPI`, carry flag, conditional jump |
| 2 | [Write a flag if a byte is 7 or more](exercises/02-flag-if-7-or-more.asm) | `JNC` |
| 3 | [Sum of a 10-byte array](exercises/03-array-sum.asm) | `HL` as a pointer, counter loop |
| 4 | [Position of the minimum in an array](exercises/04-position-of-minimum.asm) | tracking value and index |
| 5 | [Wait for a value, then write to a port](exercises/05-wait-for-value.asm) | busy waiting, `OUT` |
| 6 | [Polling with a subroutine](exercises/06-polling-subroutine.asm) | `CALL`/`RET`, `PUSH`/`POP PSW` |
| 7 | [Count active alarms (bit 6) in 15 machines](exercises/07-count-alarms.asm) | bit masks with `ANI` |
| 8 | [Bubble sort](exercises/08-bubble-sort.asm) | nested loops, in-place swap |
| 9 | [Factorial with repeated addition](exercises/09-factorial.asm) | multiplication by addition |

Example — bubble sort (exercise 8):

```asm
barru:
        MOV B,M
        INX H
        MOV C,M

        MOV A,C
        CMP B
        JC trukatu      ; bigarrena txikiagoa bada, trukatu
```

## Testing

The exercises were written for an 8085 simulator. To check them automatically,
`tests/` has a small Python interpreter for the 8085 instructions they use.
It runs every program with sample data and checks memory and ports:

```bash
make test
```

```
PASS 03: sum of [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] = 55
PASS 04: minimum of [9, 7, 8, 3, 5, 6, 4, 10, 12, 11] at position 3
PASS 08: [5, 3, 9, 1, 7, 2, 8, 6, 4, 0] -> [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
PASS 09: 4! = 24
...
```

## Changes after the course

- Programs now end with `HLT` instead of `NOP`. In exercise 4 this fixes a real bug:
  after `NOP` the CPU kept running into the `eguneratu` routine and overwrote the result.
- Exercise 6 initialises the stack pointer before using `CALL` and `PUSH`.
- `CPI FFH` written as `CPI 0FFH` (a hex number must start with a digit, or the assembler reads it as a label).
- Each exercise in its own file, and added the tests.

## Author

Andrea Bañuelos
