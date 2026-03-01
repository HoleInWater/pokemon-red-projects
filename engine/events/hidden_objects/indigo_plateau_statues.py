class Z80_engine_events_hidden_objects_indigo_plateau_statues:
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
        # LABEL: IndigoPlateauStatues:
        # 	text_asm

        self.HL = IndigoPlateauStatuesText1
        # self.PrintText()
        self.A = [wXCoord]
        # 	bit 0, a ; even or odd?

        self.HL = IndigoPlateauStatuesText2
        # Jump to nz, .ok
        self.HL = IndigoPlateauStatuesText3
        # .ok

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: IndigoPlateauStatuesText1
        # 	text_far _IndigoPlateauStatuesText1

        # 	text_end

        # 

        # LABEL: IndigoPlateauStatuesText2
        # 	text_far _IndigoPlateauStatuesText2

        # 	text_end

        # 

        # LABEL: IndigoPlateauStatuesText3
        # 	text_far _IndigoPlateauStatuesText3

        # 	text_end


