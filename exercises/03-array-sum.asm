; 3. ariketa
; Sum of the 10 bytes stored from 9000H; the result goes to 9100H.

        LXI H,9000H
        MVI C,0AH       ; C = 0AH = 10 irakurri nahi ditugun elementuak
        MVI A,00H       ; batuketa 0n hasieratuko dugu

loop:
        MOV B,M         ; HL-k apuntatzen duen balioa hartu eta B-n gorde
        ADD B           ; B-ko balioa A-ri gehitu, A delako gure akumuladorea
        INX H           ; HL gehitu hurrengo elementua irakurtzeko
        DCR C           ; kontadorean bat txikitu
        JNZ loop        ; kontadorea 0 ez den bitartean buklea jarraitu

        STA 9100H
        HLT
