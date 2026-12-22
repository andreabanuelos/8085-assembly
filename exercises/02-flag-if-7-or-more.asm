; 2. ariketa
; If the byte at 9000H is 07H or more, write 0FH to 9010H.

        LDA 9000H
        CPI 07H         ; A ez da aldatzen baina flag-ak bai
        JNC handiagoa   ; A 07h edo handiagoa bada, salto handiagora
        JMP amaiera

handiagoa:
        MVI A,0FH
        STA 9010H

amaiera:
        HLT
