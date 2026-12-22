; 4. ariketa
; Position (0-9) of the smallest of the 10 bytes stored from 9000H -> 9100H.

        LXI H,9000H
        MOV B,M         ; arrayaren lehenengo elementua txikiena bezala gordeko dugu B-n
        MVI C,00H       ; momentuz txikienaren posizioa 0 da
        INX H           ; hurrengo elementura goaz
        MVI D,01H       ; momentuko posizioa 1-en hasten da
        MVI E,09H       ; 9 elementu falta zaizkigu erreparatzeko

loop:
        MOV A,M         ; momentuko elementua A-n irakurriko dugu
        CMP B           ; gordetako txikienarekin konparatu (flag-ak aldatzen dira)
        JC eguneratu    ; txikiagoa bada, eguneratu-ra salto egin

jarraitu:
        INX H           ; hurrengo elementura
        INR D           ; posizio bat gehitu
        DCR E           ; falta diren elementuei bat kendu
        JNZ loop        ; elementuak geratzen badira, jarraitu buklean

amaiera:
        MOV A,C         ; C-n txikienaren posizioa gordeta geratuko da
        STA 9100H
        HLT

eguneratu:
        MOV B,A         ; elementu berria minimoa izatera pasatu
        MOV C,D         ; bere posizioa ere eguneratu
        JMP jarraitu    ; buklera bueltatu
