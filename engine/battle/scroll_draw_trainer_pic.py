class Z80_engine_battle_scroll_draw_trainer_pic:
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
        # LABEL: _ScrollTrainerPicAfterBattle
        # ; Load the enemy trainer's pic and scrolls it into

        # ; the screen from the right.

        self.A = 0
        # 	ld [wEnemyMonSpecies2], a

        self.B = SET_PAL_BATTLE
        # self.RunPaletteCommand()
        # 	callfar _LoadTrainerPic

        # 	hlcoord 19, 0

        self.C = 0x0
        # .scrollLoop

        self.C = (self.C + 1) & 0xFF
        self.A = self.C
        # Compare A with 7
        # 	ret z

        self.D = 0x0
        # Stack operation: push bc
        # Stack operation: push hl
        # .drawTrainerPicLoop

        # self.DrawTrainerPicColumn()
        self.HL = (self.HL + 1) & 0xFF
        self.A = 7
        # 	add d

        self.D = self.A
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .drawTrainerPicLoop
        self.C = 4
        # self.DelayFrames()
        # Stack operation: pop hl
        # Stack operation: pop bc
        self.HL = (self.HL - 1) & 0xFF
        # Jump to .scrollLoop
        # 

        # ; write one 7-tile column of the trainer pic to the tilemap

        # LABEL: DrawTrainerPicColumn
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        self.E = 7
        # .loop

        # 	ld [hl], d

        self.BC = 0xSCREEN_WIDT
        self.HL = (self.HL + BC) & 0xFF
        self.D = (self.D + 1) & 0xFF
        self.E = (self.E - 1) & 0xFF
        # Jump to nz, .loop
        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        return

