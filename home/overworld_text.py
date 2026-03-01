class Z80_home_overworld_text:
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
        # LABEL: TextScriptEndingText:
        # 	text_end

        # 

        # LABEL: TextScriptEnd:
        self.HL = TextScriptEndingText
        return
        # 

        # LABEL: ExclamationText:
        # 	text_far _ExclamationText

        # 	text_end

        # 

        # LABEL: GroundRoseText:
        # 	text_far _GroundRoseText

        # 	text_end

        # 

        # LABEL: BoulderText:
        # 	text_far _BoulderText

        # 	text_end

        # 

        # LABEL: MartSignText:
        # 	text_far _MartSignText

        # 	text_end

        # 

        # LABEL: PokeCenterSignText:
        # 	text_far _PokeCenterSignText

        # 	text_end

        # 

        # LABEL: PickUpItemText:
        # 	text_asm

        # 	predef PickUpItem

        # Jump to TextScriptEnd

