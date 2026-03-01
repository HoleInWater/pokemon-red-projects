class Z80_engine_battle_ghost_marowak_anim:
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
        # LABEL: MarowakAnim
        # ; animate the ghost being unveiled as a Marowak

        self.A = 0xe4
        # 	ldh [rOBP1], a

        # self.CopyMonPicFromBGToSpriteVRAM()  #  cover the BG ghost pic with a sprite ghost pic that looks the same
        # ; now that the ghost pic is being displayed using sprites, clear the ghost pic from the BG tilemap

        # 	hlcoord 12, 0

        # 	lb bc, 7, 7

        # self.ClearScreenArea()
        # self.Delay3()
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a ; disable BG transfer so we don't see the Marowak too soon

        # ; replace ghost pic with Marowak in BG

        self.A = RESTLESS_SOUL
        # 	ld [wChangeMonPicEnemyTurnSpecies], a

        self.A = 0x1
        # 	ldh [hWhoseTurn], a

        # 	callfar ChangeMonPic

        #  ; alternate between black and light gray 8 times.

        #  ; this makes the ghost's body appear to flash

        self.D = 0x80
        # self.FlashSprite8Times()
        # .fadeOutGhostLoop

        self.C = 10
        # self.DelayFrames()
        # 	ldh a, [rOBP1]

        # 	sla a

        # 	sla a

        # 	ldh [rOBP1], a

        # Jump to nz, .fadeOutGhostLoop
        # self.ClearSprites()
        # self.CopyMonPicFromBGToSpriteVRAM()  #  copy Marowak pic from BG to sprite VRAM
        self.B = 0xe4
        # .fadeInMarowakLoop

        self.C = 10
        # self.DelayFrames()
        # 	ldh a, [rOBP1]

        # 	srl b

        # 	rra

        # 	srl b

        # 	rra

        # 	ldh [rOBP1], a

        self.A = self.B
        self.A = self.A & self.A
        # Jump to nz, .fadeInMarowakLoop
        self.A = 0x1
        # 	ldh [hAutoBGTransferEnabled], a ; enable BG transfer so the BG Marowak pic will be visible after the sprite one is cleared

        # self.Delay3()
        # Jump to ClearSprites
        # 

        # ; copies a mon pic's  from background VRAM to sprite VRAM and sets up OAM

        # LABEL: CopyMonPicFromBGToSpriteVRAM
        self.DE = vFrontPic
        self.HL = vSprites
        self.BC = 7 * 7
        # self.CopyVideoData()
        self.A = 0x10
        # 	ld [wBaseCoordY], a

        self.A = 0x70
        # 	ld [wBaseCoordX], a

        self.HL = wShadowOAM
        # 	lb bc, 6, 6

        self.D = 0x8
        # .oamLoop

        # Stack operation: push bc
        self.A = [wBaseCoordY]
        self.E = self.A
        # .oamInnerLoop

        self.A = self.E
        # 	add $8

        self.E = self.A
        # 	ld [hli], a

        self.A = [wBaseCoordX]
        # 	ld [hli], a

        self.A = self.D
        # 	ld [hli], a

        self.A = OAM_PAL1
        # 	ld [hli], a

        self.D = (self.D + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .oamInnerLoop
        self.D = (self.D + 1) & 0xFF
        self.A = [wBaseCoordX]
        # 	add $8

        # 	ld [wBaseCoordX], a

        # Stack operation: pop bc
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .oamLoop
        return

