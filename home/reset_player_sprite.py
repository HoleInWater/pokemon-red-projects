class Z80_home_reset_player_sprite:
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
        # LABEL: ResetPlayerSpriteData:
        self.HL = wSpriteStateData1
        # self.ResetPlayerSpriteData_ClearSpriteData()
        self.HL = wSpriteStateData2
        # self.ResetPlayerSpriteData_ClearSpriteData()
        self.A = 0x1
        # 	ld [wSpritePlayerStateData1PictureID], a

        # 	ld [wSpritePlayerStateData2ImageBaseOffset], a

        self.HL = wSpritePlayerStateData1YPixels
        # 	ld [hl], $3c     ; set Y screen pos

        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # 	ld [hl], $40     ; set X screen pos

        return
        # 

        # ; overwrites sprite data with zeroes

        # LABEL: ResetPlayerSpriteData_ClearSpriteData:
        self.BC = 0x10
        self.A = 0
        # Jump to FillMemory

