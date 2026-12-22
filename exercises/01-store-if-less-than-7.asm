; 1. ariketa
; If the byte at 9000H is less than 07H, copy it to 9010H.

        LDA 9000H
        CPI 07H         ; A ez da aldatzen baina flag-ak bai
        JC txikiagoa    ; A 07h baino txikiagoa bada, salto txikiagora
        JMP amaiera

txikiagoa:
        STA 9010H

amaiera:
        HLT
