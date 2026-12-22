; 7. ariketa
; 15 machines, one status byte each from 9000H. Bit 6 = low-oil alarm.
; Count the active alarms and output the total on port 05H.

        LXI H,9000H
        MVI C,0FH       ; falta diren makinen kontadorea, 15ean hasten da
        MVI B,00H       ; alarma aktiboa duten makinen kontadorea

loop:
        MOV A,M
        ANI 40H         ; 6. bita uzten du bakarrik
        JZ hurrengoa    ; 0 bada, makina horrek ez du alarma aktibatuta
        INR B           ; bestela, kontadorea gehitu

hurrengoa:
        INX H
        DCR C           ; falta diren makinei bat kendu
        JNZ loop        ; C 0ra heldu ez bada, buklera bueltatu

        MOV A,B         ; aktibatuta dauden alarmen kopurua
        OUT 05H         ; 5. atakatik atera
        HLT
