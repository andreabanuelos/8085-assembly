; 6. ariketa
; Poll 9001H; when it becomes FFH, call a subroutine that clears it (forever).

        LXI SP,0FFFFH   ; pila hasieratu

loop:
        LDA 9001H
        CPI 0FFH        ; konparatu FFH-rekin (bit guztiak 1ean)
        JNZ loop        ; FFH ez bada, buklearekin jarraitu

        CALL arreta     ; gorde helbidea PC pilan
        JMP loop

arreta:
        PUSH PSW        ; A eta flag-ak gorde
        MVI A,00H
        STA 9001H
        POP PSW         ; A-ren balio originala berreskuratu
        RET             ; programa nagusira bueltatu
