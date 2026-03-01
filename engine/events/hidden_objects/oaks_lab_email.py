class Z80_engine_events_hidden_objects_oaks_lab_email:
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
        # LABEL: DisplayOakLabEmailText
        self.A = [wSpritePlayerStateData1FacingDirection]
        # Compare A with SPRITE_FACING_UP
        # 	ret nz

        # self.EnableAutoTextBoxDrawing()
        # 	tx_pre_jump OakLabEmailText

        # 

        # LABEL: OakLabEmailText:
        # 	text_far _OakLabEmailText

        # 	text_end


