class Z80_engine_menus_draw_badges:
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
        # LABEL: DrawBadges
        # ; Draw 4x2 gym leader faces, with the faces replaced by

        # ; badges if they are owned. Used in the player status screen.

        # 

        # ; In Japanese versions, names are displayed above faces.

        # ; Instead of removing relevant code, the name graphics were erased.

        # 

        # ; Tile ids for face/badge graphics.

        self.DE = wBadgeOrFaceTiles
        self.HL = .FaceBadgeTiles
        self.BC = NUM_BADGES
        # self.CopyData()
        # 

        # ; Booleans for each badge.

        self.HL = wTempObtainedBadgesBooleans
        self.BC = NUM_BADGES
        self.A = 0
        # self.FillMemory()
        # 

        # ; Alter these based on owned badges.

        self.DE = wTempObtainedBadgesBooleans
        self.HL = wBadgeOrFaceTiles
        self.A = [wObtainedBadges]
        self.B = self.A
        self.C = NUM_BADGES
        # .CheckBadge

        # 	srl b

        # Jump to nc, .NextBadge
        self.A = [hl]
        # 	add 4 ; Badge graphics are after each face

        # 	ld [hl], a

        self.A = 1
        # 	ld [de], a

        # .NextBadge

        self.HL = (self.HL + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .CheckBadge
        # 

        # ; Draw two rows of badges.

        self.HL = wBadgeNumberTile
        self.A = 0xd8  #  [1]
        # 	ld [hli], a

        # 	ld [hl], $60 ; First name

        # 

        # 	hlcoord 2, 11

        self.DE = wTempObtainedBadgesBooleans
        # self..DrawBadgeRow()
        # 

        # 	hlcoord 2, 14

        self.DE = wTempObtainedBadgesBooleans + 4
        # 	; fallthrough

        # 

        # .DrawBadgeRow

        # ; Draw 4 badges.

        # 

        self.C = 4
        # .DrawBadge

        # Stack operation: push de
        # Stack operation: push hl
        # 

        # ; Badge no.

        self.A = [wBadgeNumberTile]
        # 	ld [hli], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [wBadgeNumberTile], a

        # 

        # ; Names aren't printed if the badge is owned.

        self.A = [de]
        self.A = self.A & self.A
        self.A = [wBadgeNameTile]
        # Jump to nz, .SkipName
        # self..PlaceTiles()
        # Jump to .PlaceBadge
        # 

        # .SkipName

        self.A = (self.A + 1) & 0xFF
        self.A = (self.A + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # 

        # .PlaceBadge

        # 	ld [wBadgeNameTile], a

        self.DE = SCREEN_WIDTH - 1
        self.HL = (self.HL + DE) & 0xFF
        self.A = [wBadgeOrFaceTiles]
        # self..PlaceTiles()
        self.HL = (self.HL + DE) & 0xFF
        # self..PlaceTiles()
        # 

        # ; Shift badge array back one byte.

        # Stack operation: push bc
        self.HL = wBadgeOrFaceTiles + 1
        self.DE = wBadgeOrFaceTiles
        self.BC = NUM_BADGES
        # self.CopyData()
        # Stack operation: pop bc
        # 

        # Stack operation: pop hl
        self.DE = 4
        self.HL = (self.HL + DE) & 0xFF
        # 

        # Stack operation: pop de
        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .DrawBadge
        return
        # 

        # .PlaceTiles

        # 	ld [hli], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [hl], a

        self.A = (self.A + 1) & 0xFF
        return
        # 

        # .FaceBadgeTiles

        # 	db $20, $28, $30, $38, $40, $48, $50, $58

        # 

        # LABEL: GymLeaderFaceAndBadgeTileGraphics
        # 	INCBIN "gfx/trainer_card/badges.2bpp"


