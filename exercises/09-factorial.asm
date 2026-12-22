; 9. ariketa
; Factorial of B using only additions (multiplication by repeated addition).
; 4! = 24 = 18H is stored in 9100H. Valid for 1 <= B <= 5 (fits in 8 bits).

        MVI B,04H
        MVI A,01H

factorial:
        MOV C,B
        DCR C
        JZ amaiera      ; B = 1 denean bukatu

        MOV D,A         ; D = orain arteko emaitza
        MOV C,B         ; C = zenbat aldiz batu
        MVI E,00H

biderketa:
        MOV A,E
        ADD D
        MOV E,A
        DCR C
        JNZ biderketa

        MOV A,E
        DCR B
        JMP factorial

amaiera:
        STA 9100H
        HLT
