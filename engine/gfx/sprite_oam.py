class Z80_engine_gfx_sprite_oam:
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
        # LABEL: PrepareOAMData:
        # ; Determine OAM data for currently visible

        # ; sprites and write it to wShadowOAM.

        # 

        self.A = [wUpdateSpritesEnabled]
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .updateEnabled
        # 

        # Compare A with -1
        # 	ret nz

        # 	ld [wUpdateSpritesEnabled], a

        # Jump to HideSprites
        # 

        # .updateEnabled

        self.A = 0
        # 	ldh [hOAMBufferOffset], a

        # 

        # .spriteLoop

        # 	ldh [hSpriteOffset2], a

        # 

        self.D = HIGH(wSpriteStateData1)
        # 	ldh a, [hSpriteOffset2]

        self.E = self.A
        self.A = [de]  #  [x#SPRITESTATEDATA1_PICTUREID]
        self.A = self.A & self.A
        # Jump to z, .nextSprite
        # 

        self.E = (self.E + 1) & 0xFF
        self.E = (self.E + 1) & 0xFF
        self.A = [de]  #  [x#SPRITESTATEDATA1_IMAGEINDEX]
        # 	ld [wSavedSpriteImageIndex], a

        # Compare A with $ff  #  off-screen (don't draw)
        # Jump to nz, .visible
        # 

        # self.GetSpriteScreenXY()
        # Jump to .nextSprite
        # 

        # .visible

        # Compare A with $a0  #  is the sprite unchanging like an item ball or boulder?
        # Jump to c, .usefacing
        # 

        # ; unchanging

        self.A = self.A & $F
        # 	add $10 ; skip to the second half of the table which doesn't account for facing direction

        # Jump to .next
        # 

        # .usefacing

        self.A = self.A & $F
        # 

        # .next

        self.L = self.A
        # 

        # ; get sprite priority

        # Stack operation: push de
        self.D = (self.D + 1) & 0xFF
        self.A = self.E
        # 	add $5

        self.E = self.A
        self.A = [de]  #  [x#SPRITESTATEDATA2_GRASSPRIORITY]
        self.A = self.A & $80
        # 	ldh [hSpritePriority], a ; temp store sprite priority

        # Stack operation: pop de
        # 

        # ; read the entry from the table

        self.H = 0
        self.BC = SpriteFacingAndAnimationTable
        self.HL = (self.HL + HL) & 0xFF
        self.HL = (self.HL + HL) & 0xFF
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.C = self.A
        self.A = [hli]
        self.B = self.A
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # 

        # self.GetSpriteScreenXY()
        # 

        # 	ldh a, [hOAMBufferOffset]

        self.E = self.A
        self.D = HIGH(wShadowOAM)
        # 

        # .tileLoop

        # 	ldh a, [hSpriteScreenY]   ; temp for sprite Y position

        # 	add $10                  ; Y=16 is top of screen (Y=0 is invisible)

        # 	add [hl]                 ; add Y offset from table

        # 	ld [de], a               ; write new sprite OAM Y position

        self.HL = (self.HL + 1) & 0xFF
        # 	ldh a, [hSpriteScreenX]   ; temp for sprite X position

        # 	add $8                   ; X=8 is left of screen (X=0 is invisible)

        # 	add [hl]                 ; add X offset from table

        self.E = (self.E + 1) & 0xFF
        # 	ld [de], a               ; write new sprite OAM X position

        self.E = (self.E + 1) & 0xFF
        self.A = [bc]  #  read pattern number offset (accommodates orientation (offset 0,4 or 8) and animation (offset 0 or $80))
        self.BC = (self.BC + 1) & 0xFF
        # Stack operation: push bc
        self.B = self.A
        # 

        self.A = [wSavedSpriteImageIndex]
        # 	swap a                   ; high nybble determines sprite used (0 is always player sprite, next are some npcs)

        self.A = self.A & $F
        # 

        # 	; Sprites $a and $b have one face (and therefore 4 tiles instead of 12).

        # 	; As a result, sprite $b's tile offset is less than normal.

        # Compare A with $b
        # Jump to nz, .notFourTileSprite
        self.A = 0xa * 12 + 4
        # Jump to .next2
        # 

        # .notFourTileSprite

        # 	; a *= 12

        # 	sla a

        # 	sla a

        self.C = self.A
        # 	sla a

        # 	add c

        # 

        # .next2

        # 	add b ; add the tile offset from the table (based on frame and facing direction)

        # Stack operation: pop bc
        # 	ld [de], a ; tile id

        self.HL = (self.HL + 1) & 0xFF
        self.E = (self.E + 1) & 0xFF
        self.A = [hl]
        # 	bit BIT_SPRITE_UNDER_GRASS, a

        # Jump to z, .skipPriority
        # 	ldh a, [hSpritePriority]

        self.A = self.A | [HL]
        # .skipPriority

        self.HL = (self.HL + 1) & 0xFF
        # 	ld [de], a

        self.E = (self.E + 1) & 0xFF
        # 	bit BIT_END_OF_OAM_DATA, a

        # Jump to z, .tileLoop
        # 

        self.A = self.E
        # 	ldh [hOAMBufferOffset], a

        # 

        # .nextSprite

        # 	ldh a, [hSpriteOffset2]

        # 	add $10

        # Compare A with LOW($100)
        # Jump to nz, .spriteLoop
        # 

        # 	; Clear unused OAM.

        # 	ldh a, [hOAMBufferOffset]

        self.L = self.A
        self.H = HIGH(wShadowOAM)
        self.DE = 0x4
        self.B = 0xa0
        self.A = [wMovementFlags]
        # 	bit BIT_LEDGE_OR_FISHING, a

        self.A = 0xa0
        # Jump to z, .clear
        # 

        # ; Don't clear the last 4 entries because they are used for the shadow in the

        # ; jumping down ledge animation and the rod in the fishing animation.

        self.A = 0x90
        # 

        # .clear

        # Compare A with l
        # 	ret z

        # 	ld [hl], b

        self.HL = (self.HL + DE) & 0xFF
        # Jump to .clear
        # 

        # LABEL: GetSpriteScreenXY
        self.E = (self.E + 1) & 0xFF
        self.E = (self.E + 1) & 0xFF
        self.A = [de]  #  [x#SPRITESTATEDATA1_YPIXELS]
        # 	ldh [hSpriteScreenY], a

        self.E = (self.E + 1) & 0xFF
        self.E = (self.E + 1) & 0xFF
        self.A = [de]  #  [x#SPRITESTATEDATA1_XPIXELS]
        # 	ldh [hSpriteScreenX], a

        self.A = 4
        # 	add e

        self.E = self.A
        # 	ldh a, [hSpriteScreenY]

        # 	add 4

        self.A = self.A & $F0
        # 	ld [de], a ; [x#SPRITESTATEDATA1_YADJUSTED]

        self.E = (self.E + 1) & 0xFF
        # 	ldh a, [hSpriteScreenX]

        self.A = self.A & $F0
        # 	ld [de], a  ; [x#SPRITESTATEDATA1_XADJUSTED]

        return

