class Z80_engine_events_hidden_objects_pokecenter_pc:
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
        # LABEL: OpenPokemonCenterPC
        self.A = [wSpritePlayerStateData1FacingDirection]
        # Compare A with SPRITE_FACING_UP
        # 	ret nz

        # self.EnableAutoTextBoxDrawing()
        self.A = 1 << BIT_NO_AUTO_TEXT_BOX
        # 	ld [wAutoTextBoxDrawingControl], a

        # 	tx_pre_jump PokemonCenterPCText

        # 

        # LABEL: PokemonCenterPCText:
        # 	script_pokecenter_pc


