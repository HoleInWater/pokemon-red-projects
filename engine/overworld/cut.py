class Z80_engine_overworld_cut:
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
        # LABEL: UsedCut
        self.A = 0
        # 	ld [wActionResultOrTookBattleTurn], a ; initialise to failure value

        self.A = [wCurMapTileset]
        self.A = self.A & self.A  #  OVERWORLD
        # Jump to z, .overworld
        # Compare A with GYM
        # Jump to nz, .nothingToCut
        self.A = [wTileInFrontOfPlayer]
        # Compare A with $50  #  gym cut tree
        # Jump to nz, .nothingToCut
        # Jump to .canCut
        # .overworld

        self.A = (self.A - 1) & 0xFF
        self.A = [wTileInFrontOfPlayer]
        # Compare A with $3d  #  cut tree
        # Jump to z, .canCut
        # Compare A with $52  #  grass
        # Jump to z, .canCut
        # .nothingToCut

        self.HL = .NothingToCutText
        # Jump to PrintText
        # 

        # .NothingToCutText

        # 	text_far _NothingToCutText

        # 	text_end

        # 

        # .canCut

        # 	ld [wCutTile], a

        self.A = 1
        # 	ld [wActionResultOrTookBattleTurn], a ; used cut

        self.A = [wWhichPokemon]
        self.HL = wPartyMonNicks
        # self.GetPartyMonName()
        self.HL = wStatusFlags5
        # 	set BIT_NO_TEXT_DELAY, [hl]

        # self.GBPalWhiteOutWithDelay3()
        # self.ClearSprites()
        # self.RestoreScreenTilesAndReloadTilePatterns()
        self.A = SCREEN_HEIGHT_PX
        # 	ldh [hWY], a

        # self.Delay3()
        # self.LoadGBPal()
        # self.LoadCurrentMapView()
        # self.SaveScreenTilesToBuffer2()
        # self.Delay3()
        self.A = 0
        # 	ldh [hWY], a

        self.HL = UsedCutText
        # self.PrintText()
        # self.LoadScreenTilesFromBuffer2()
        self.HL = wStatusFlags5
        # 	res BIT_NO_TEXT_DELAY, [hl]

        self.A = 0xff
        # 	ld [wUpdateSpritesEnabled], a

        # self.InitCutAnimOAM()
        self.DE = CutTreeBlockSwaps
        # self.ReplaceTreeTileBlock()
        # self.RedrawMapView()
        # 	farcall AnimCut

        self.A = 0x1
        # 	ld [wUpdateSpritesEnabled], a

        self.A = SFX_CUT
        # self.PlaySound()
        self.A = 0x90
        # 	ldh [hWY], a

        # self.UpdateSprites()
        # Jump to RedrawMapView
        # 

        # LABEL: UsedCutText
        # 	text_far _UsedCutText

        # 	text_end

        # 

        # LABEL: InitCutAnimOAM
        self.A = 0
        # 	ld [wWhichAnimationOffsets], a

        self.A = %11100100
        # 	ldh [rOBP1], a

        self.A = [wCutTile]
        # Compare A with $52
        # Jump to z, .grass
        # ; tree

        self.DE = Overworld_GFX tile $2d  #  cuttable tree sprite top row
        self.HL = vChars1 tile $7c
        # 	lb bc, BANK(Overworld_GFX), 2

        # self.CopyVideoData()
        self.DE = Overworld_GFX tile $3d  #  cuttable tree sprite bottom row
        self.HL = vChars1 tile $7e
        # 	lb bc, BANK(Overworld_GFX), 2

        # self.CopyVideoData()
        # Jump to WriteCutOrBoulderDustAnimationOAMBlock
        # .grass

        self.HL = vChars1 tile $7c
        # self.LoadCutGrassAnimationTilePattern()
        self.HL = vChars1 tile $7d
        # self.LoadCutGrassAnimationTilePattern()
        self.HL = vChars1 tile $7e
        # self.LoadCutGrassAnimationTilePattern()
        self.HL = vChars1 tile $7f
        # self.LoadCutGrassAnimationTilePattern()
        # self.WriteCutOrBoulderDustAnimationOAMBlock()
        self.HL = wShadowOAMSprite36Attributes
        self.DE = 4
        self.A = 0x30
        self.C = self.E
        # .loop

        # 	ld [hl], a

        self.HL = (self.HL + DE) & 0xFF
        # 	xor $60

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: LoadCutGrassAnimationTilePattern
        self.DE = MoveAnimationTiles1 tile 6  #  tile depicting a leaf
        # 	lb bc, BANK(MoveAnimationTiles1), 1

        # Jump to CopyVideoData
        # 

        # LABEL: WriteCutOrBoulderDustAnimationOAMBlock
        # self.GetCutOrBoulderDustAnimationOffsets()
        self.A = 0x9
        self.DE = .OAMBlock
        # Jump to WriteOAMBlock
        # 

        # LABEL: .OAMBlock
        # ; tile ID, attributes

        # 	db $fc, OAM_PAL1

        # 	db $fd, OAM_PAL1

        # 	db $fe, OAM_PAL1

        # 	db $ff, OAM_PAL1

        # 

        # LABEL: GetCutOrBoulderDustAnimationOffsets
        self.HL = wSpritePlayerStateData1YPixels
        self.A = [hli]  #  player's sprite screen Y position
        self.B = self.A
        self.HL = (self.HL + 1) & 0xFF
        self.A = [hli]  #  player's sprite screen X position
        self.C = self.A  #  bc holds ypos/xpos of player's sprite
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]  #  a holds direction of player (00: down, 04: up, 08: left, 0C: right)
        # 	srl a

        self.E = self.A
        self.D = 0x0  #  de holds direction (00: down, 02: up, 04: left, 06: right)
        self.A = [wWhichAnimationOffsets]
        self.A = self.A & self.A
        self.HL = CutAnimationOffsets
        # Jump to z, .next
        self.HL = BoulderDustAnimationOffsets
        # .next

        self.HL = (self.HL + DE) & 0xFF
        self.E = [hl]
        self.HL = (self.HL + 1) & 0xFF
        self.D = [hl]
        self.A = self.B
        # 	add d

        self.B = self.A
        self.A = self.C
        # 	add e

        self.C = self.A
        return
        # 

        # LABEL: CutAnimationOffsets
        # ; Each pair represents the x and y pixels offsets from the player of where the cut tree animation should be drawn

        # 	db  8, 36 ; player is facing down

        # 	db  8,  4 ; player is facing up

        # 	db -8, 20 ; player is facing left

        # 	db 24, 20 ; player is facing right

        # 

        # LABEL: BoulderDustAnimationOffsets
        # ; Each pair represents the x and y pixels offsets from the player of where the cut tree animation should be drawn

        # ; These offsets represent 2 blocks away from the player

        # 	db  8,  52 ; player is facing down

        # 	db  8, -12 ; player is facing up

        # 	db -24, 20 ; player is facing left

        # 	db 40,  20 ; player is facing right

        # 

        # LABEL: ReplaceTreeTileBlock
        # ; Determine the address of the tile block that contains the tile in front of the

        # ; player (i.e. where the tree is) and replace it with the corresponding tile

        # ; block that doesn't have the tree.

        # Stack operation: push de
        self.A = [wCurMapWidth]
        # 	add 6

        self.C = self.A
        self.B = 0
        self.D = 0
        self.HL = wCurrentTileBlockMapViewPointer
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        self.HL = (self.HL + BC) & 0xFF
        self.A = [wSpritePlayerStateData1FacingDirection]
        self.A = self.A & self.A
        # Jump to z, .down
        # Compare A with SPRITE_FACING_UP
        # Jump to z, .up
        # Compare A with SPRITE_FACING_LEFT
        # Jump to z, .left
        # ; right

        self.A = [wXBlockCoord]
        self.A = self.A & self.A
        # Jump to z, .centerTileBlock
        # Jump to .rightOfCenter
        # .down

        self.A = [wYBlockCoord]
        self.A = self.A & self.A
        # Jump to z, .centerTileBlock
        # Jump to .belowCenter
        # .up

        self.A = [wYBlockCoord]
        self.A = self.A & self.A
        # Jump to z, .aboveCenter
        # Jump to .centerTileBlock
        # .left

        self.A = [wXBlockCoord]
        self.A = self.A & self.A
        # Jump to z, .leftOfCenter
        # Jump to .centerTileBlock
        # .belowCenter

        self.HL = (self.HL + BC) & 0xFF
        # .centerTileBlock

        self.HL = (self.HL + BC) & 0xFF
        # .aboveCenter

        self.E = 0x2
        self.HL = (self.HL + DE) & 0xFF
        # Jump to .next
        # .leftOfCenter

        self.E = 0x1
        self.HL = (self.HL + BC) & 0xFF
        self.HL = (self.HL + DE) & 0xFF
        # Jump to .next
        # .rightOfCenter

        self.E = 0x3
        self.HL = (self.HL + BC) & 0xFF
        self.HL = (self.HL + DE) & 0xFF
        # .next

        # Stack operation: pop de
        self.A = [hl]
        self.C = self.A
        # .loop ; find the matching tile block in the array

        self.A = [de]
        self.DE = (self.DE + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        # Compare A with $ff
        # 	ret z

        # Compare A with c
        # Jump to nz, .loop
        self.DE = (self.DE - 1) & 0xFF
        self.A = [de]  #  replacement tile block from matching array entry
        # 	ld [hl], a

        return
        # 

        # INCLUDE "data/tilesets/cut_tree_blocks.asm"


