; 5. ariketa
; Wait until 9001H holds 03H, then output 01H on port 03H (forever).

loop:
        LDA 9001H
        CPI 03H
        JNZ loop

        NOP
        NOP             ; 2 atzerapen baldin eta 03h bada

        MVI A,01H
        OUT 03H         ; A-ren balioa 3. atakatik atera
        JMP loop
