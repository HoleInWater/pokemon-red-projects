class Z80_engine_events_hidden_objects_indigo_plateau_hq:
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
        # LABEL: PrintIndigoPlateauHQText
        self.A = [wSpritePlayerStateData1FacingDirection]
        # Compare A with SPRITE_FACING_UP
        # 	ret nz

        # self.EnableAutoTextBoxDrawing()
        # 	tx_pre_jump IndigoPlateauHQText

        # 

        # LABEL: IndigoPlateauHQText:
        # 	text_far _IndigoPlateauHQText

        # 	text_end


