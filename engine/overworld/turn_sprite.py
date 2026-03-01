class Z80_engine_overworld_turn_sprite:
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
        # LABEL: UpdateSpriteFacingOffsetAndDelayMovement:
        self.H = HIGH(wSpriteStateData2)
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add $8

        self.L = self.A
        self.A = 0x7f  #  maximum movement delay
        # 	ld [hl], a ; x#SPRITESTATEDATA2_MOVEMENTDELAY

        self.H = (self.H - 1) & 0xFF  #  HIGH(wSpriteStateData1)
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add $9

        self.L = self.A
        self.A = [hld]  #  x#SPRITESTATEDATA1_FACINGDIRECTION
        self.B = self.A
        self.A = 0
        # 	ld [hld], a ; x#SPRITESTATEDATA1_ANIMFRAMECOUNTER

        # 	ld [hl], a ; x#SPRITESTATEDATA1_INTRAANIMFRAMECOUNTER

        # 	ldh a, [hCurrentSpriteOffset]

        # 	add SPRITESTATEDATA1_IMAGEINDEX

        self.L = self.A
        self.A = [hl]  #  x#SPRITESTATEDATA1_IMAGEINDEX
        self.A = self.A | self.B  #  or in the facing direction
        # 	ld [hld], a

        self.A = 0x2  #  delayed movement status
        # 	ld [hl], a ; x#SPRITESTATEDATA1_MOVEMENTSTATUS

        return

