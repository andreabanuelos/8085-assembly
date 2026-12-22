; 8. ariketa
; Bubble sort: sorts the 10 bytes stored from 9000H in ascending order.
;
; D  -> falta diren bueltak
; E  -> konparazio kopurua buelta bakoitzean
; HL -> array-aren momentuko punteroa
; B  -> lehenengo balioa
; C  -> bigarren balioa
; A  -> konparatzeko laguntzailea

        MVI D,09H       ; behar ditugun bueltak

kanpo:
        LXI H,9000H     ; buelta bakoitza bukatzean berriz ere hasierara
        MVI E,09H       ; barne buklearen kontagailua

barru:
        MOV B,M
        INX H
        MOV C,M

        MOV A,C
        CMP B
        JC trukatu      ; bigarrena txikiagoa bada, trukatu

jarraitu:
        DCR E
        JZ hurrengo_kanpo
        JMP barru

trukatu:
        MOV M,B
        DCX H
        MOV M,C
        INX H
        JMP jarraitu

hurrengo_kanpo:
        DCR D
        JNZ kanpo

amaiera:
        HLT
