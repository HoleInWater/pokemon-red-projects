class Z80_home_predef_text:
    def __init__(self):
        self.A = 0
        self.B = 0
        self.C = 0
        self.D = 0
        self.E = 0
        self.H = 0
        self.L = 0
        self.HL = 0
        self.DE = 0
        self.BC = 0
        self.memory = [0] * 65536

    def run(self):
        # LABEL: PrintPredefTextID:
        # 	ldh [hTextID], a

        self.HL = TextPredefs
        # self.SetMapTextPointer()
        self.HL = wTextPredefFlag
        # 	set BIT_TEXT_PREDEF, [hl]

        # self.DisplayTextID()
        # 

        # LABEL: RestoreMapTextPointer:
        self.HL = wCurMapTextPtr
        # 	ldh a, [hSavedMapTextPtr]

        # 	ld [hli], a

        # 	ldh a, [hSavedMapTextPtr + 1]

        # 	ld [hl], a

        return
        # 

        # LABEL: SetMapTextPointer:
        self.A = [wCurMapTextPtr]
        # 	ldh [hSavedMapTextPtr], a

        self.A = [wCurMapTextPtr + 1]
        # 	ldh [hSavedMapTextPtr + 1], a

        self.A = self.L
        # 	ld [wCurMapTextPtr], a

        self.A = self.H
        # 	ld [wCurMapTextPtr + 1], a

        return
        # 

        # INCLUDE "data/text_predef_pointers.asm"


