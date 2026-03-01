class Z80_engine_overworld_player_animations:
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
        # LABEL: EnterMapAnim:
        # self.InitFacingDirectionList()
        self.A = 0xec
        # 	ld [wSpritePlayerStateData1YPixels], a

        # self.Delay3()
        # Stack operation: push hl
        # self.GBFadeInFromWhite()
        self.HL = wStatusFlags7
        # 	bit BIT_USED_FLY, [hl]

        # 	res BIT_USED_FLY, [hl]

        # Jump to nz, .flyAnimation
        self.A = SFX_TELEPORT_ENTER_1
        # self.PlaySound()
        self.HL = wStatusFlags6
        # 	bit BIT_DUNGEON_WARP, [hl]

        # 	res BIT_DUNGEON_WARP, [hl]

        # Stack operation: pop hl
        # Jump to nz, .dungeonWarpAnimation
        # self.PlayerSpinWhileMovingDown()
        self.A = SFX_TELEPORT_ENTER_2
        # self.PlaySound()
        # self.IsPlayerStandingOnWarpPadOrHole()
        self.A = self.B
        self.A = self.A & self.A
        # Jump to nz, .done
        # ; if the player is not standing on a warp pad or hole

        self.HL = wPlayerSpinInPlaceAnimFrameDelay
        self.A = 0
        # 	ld [hli], a ; wPlayerSpinInPlaceAnimFrameDelay

        self.A = (self.A + 1) & 0xFF
        # 	ld [hli], a ; wPlayerSpinInPlaceAnimFrameDelayDelta

        self.A = 0x8
        # 	ld [hli], a ; wPlayerSpinInPlaceAnimFrameDelayEndValue

        # 	ld [hl], $ff ; wPlayerSpinInPlaceAnimSoundID

        self.HL = wFacingDirectionList
        # self.PlayerSpinInPlace()
        # .restoreDefaultMusic

        # self.PlayDefaultMusic()
        # .done

        # Jump to RestoreFacingDirectionAndYScreenPos
        # .dungeonWarpAnimation

        self.C = 50
        # self.DelayFrames()
        # self.PlayerSpinWhileMovingDown()
        # Jump to .done
        # .flyAnimation

        # Stack operation: pop hl
        self.DE = BirdSprite
        self.HL = vNPCSprites
        # 	lb bc, BANK(BirdSprite), $0c

        # self.CopyVideoData()
        # self.LoadBirdSpriteGraphics()
        self.A = SFX_FLY
        # self.PlaySound()
        self.HL = wFlyAnimUsingCoordList
        self.A = 0  #  is using coord list
        # 	ld [hli], a ; wFlyAnimUsingCoordList

        self.A = 12
        # 	ld [hli], a ; wFlyAnimCounter

        # 	ld [hl], $8 ; wFlyAnimBirdSpriteImageIndex (facing right)

        self.DE = FlyAnimationEnterScreenCoords
        # self.DoFlyAnimation()
        # self.LoadPlayerSpriteGraphics()
        # Jump to .restoreDefaultMusic
        # 

        # LABEL: FlyAnimationEnterScreenCoords
        # ; y, x pairs

        # ; This is the sequence of screen coordinates used by the overworld

        # ; Fly animation when the player is entering a map.

        # 	db $05, $98

        # 	db $0F, $90

        # 	db $18, $88

        # 	db $20, $80

        # 	db $27, $78

        # 	db $2D, $70

        # 	db $32, $68

        # 	db $36, $60

        # 	db $39, $58

        # 	db $3B, $50

        # 	db $3C, $48

        # 	db $3C, $40

        # 

        # LABEL: PlayerSpinWhileMovingDown
        self.HL = wPlayerSpinWhileMovingUpOrDownAnimDeltaY
        self.A = 0x10
        # 	ld [hli], a ; wPlayerSpinWhileMovingUpOrDownAnimDeltaY

        self.A = 0x3c
        # 	ld [hli], a ; wPlayerSpinWhileMovingUpOrDownAnimMaxY

        # self.GetPlayerTeleportAnimFrameDelay()
        # 	ld [hl], a ; wPlayerSpinWhileMovingUpOrDownAnimFrameDelay

        # Jump to PlayerSpinWhileMovingUpOrDown
        # 

        # LABEL: _LeaveMapAnim:
        # self.InitFacingDirectionList()
        # self.IsPlayerStandingOnWarpPadOrHole()
        self.A = self.B
        self.A = self.A & self.A
        # Jump to z, .playerNotStandingOnWarpPadOrHole
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, LeaveMapThroughHoleAnim
        # .spinWhileMovingUp

        self.A = SFX_TELEPORT_EXIT_1
        # self.PlaySound()
        self.HL = wPlayerSpinWhileMovingUpOrDownAnimDeltaY
        self.A = -$10
        # 	ld [hli], a ; wPlayerSpinWhileMovingUpOrDownAnimDeltaY

        self.A = 0xec
        # 	ld [hli], a ; wPlayerSpinWhileMovingUpOrDownAnimMaxY

        # self.GetPlayerTeleportAnimFrameDelay()
        # 	ld [hl], a ; wPlayerSpinWhileMovingUpOrDownAnimFrameDelay

        # self.PlayerSpinWhileMovingUpOrDown()
        # self.IsPlayerStandingOnWarpPadOrHole()
        self.A = self.B
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .playerStandingOnWarpPad
        # ; if not standing on a warp pad, there is an extra delay

        self.C = 10
        # self.DelayFrames()
        # .playerStandingOnWarpPad

        # self.GBFadeOutToWhite()
        # Jump to RestoreFacingDirectionAndYScreenPos
        # .playerNotStandingOnWarpPadOrHole

        self.A = 0x4
        # self.StopMusic()
        self.A = [wStatusFlags6]
        # 	bit BIT_ESCAPE_WARP, a

        # Jump to z, .flyAnimation
        # ; if going to the last used pokemon center

        self.HL = wPlayerSpinInPlaceAnimFrameDelay
        self.A = 16
        # 	ld [hli], a ; wPlayerSpinInPlaceAnimFrameDelay

        self.A = -1
        # 	ld [hli], a ; wPlayerSpinInPlaceAnimFrameDelayDelta

        self.A = 0
        # 	ld [hli], a ; wPlayerSpinInPlaceAnimFrameDelayEndValue

        # 	ld [hl], SFX_TELEPORT_EXIT_2 ; wPlayerSpinInPlaceAnimSoundID

        self.HL = wFacingDirectionList
        # self.PlayerSpinInPlace()
        # Jump to .spinWhileMovingUp
        # .flyAnimation

        # self.LoadBirdSpriteGraphics()
        self.HL = wFlyAnimUsingCoordList
        self.A = 0xff  #  is not using coord list (flap in place)
        # 	ld [hli], a ; wFlyAnimUsingCoordList

        self.A = 8
        # 	ld [hli], a ; wFlyAnimCounter

        # 	ld [hl], $c ; wFlyAnimBirdSpriteImageIndex

        # self.DoFlyAnimation()
        self.A = SFX_FLY
        # self.PlaySound()
        self.HL = wFlyAnimUsingCoordList
        self.A = 0  #  is using coord list
        # 	ld [hli], a ; wFlyAnimUsingCoordList

        self.A = 0xc
        # 	ld [hli], a ; wFlyAnimCounter

        # 	ld [hl], $c ; wFlyAnimBirdSpriteImageIndex (facing right)

        self.DE = FlyAnimationScreenCoords1
        # self.DoFlyAnimation()
        self.C = 40
        # self.DelayFrames()
        self.HL = wFlyAnimCounter
        self.A = 11
        # 	ld [hli], a ; wFlyAnimCounter

        # 	ld [hl], $8 ; wFlyAnimBirdSpriteImageIndex (facing left)

        self.DE = FlyAnimationScreenCoords2
        # self.DoFlyAnimation()
        # self.GBFadeOutToWhite()
        # Jump to RestoreFacingDirectionAndYScreenPos
        # 

        # LABEL: FlyAnimationScreenCoords1
        # ; y, x pairs

        # ; This is the sequence of screen coordinates used by the first part

        # ; of the Fly overworld animation.

        # 	db $3C, $48

        # 	db $3C, $50

        # 	db $3B, $58

        # 	db $3A, $60

        # 	db $39, $68

        # 	db $37, $70

        # 	db $37, $78

        # 	db $33, $80

        # 	db $30, $88

        # 	db $2D, $90

        # 	db $2A, $98

        # 	db $27, $A0

        # 

        # LABEL: FlyAnimationScreenCoords2
        # ; y, x pairs

        # ; This is the sequence of screen coordinates used by the second part

        # ; of the Fly overworld animation.

        # 	db $1A, $90

        # 	db $19, $80

        # 	db $17, $70

        # 	db $15, $60

        # 	db $12, $50

        # 	db $0F, $40

        # 	db $0C, $30

        # 	db $09, $20

        # 	db $05, $10

        # 	db $00, $00

        # 

        # 	db $F0, $00

        # 

        # LABEL: LeaveMapThroughHoleAnim
        self.A = 0xff
        # 	ld [wUpdateSpritesEnabled], a ; disable UpdateSprites

        # 	; shift upper half of player's sprite down 8 pixels and hide lower half

        self.A = [wShadowOAMSprite00TileID]
        # 	ld [wShadowOAMSprite02TileID], a

        self.A = [wShadowOAMSprite01TileID]
        # 	ld [wShadowOAMSprite03TileID], a

        self.A = 0xa0
        # 	ld [wShadowOAMSprite00YCoord], a

        # 	ld [wShadowOAMSprite01YCoord], a

        self.C = 2
        # self.DelayFrames()
        # 	; hide upper half of player's sprite

        self.A = 0xa0
        # 	ld [wShadowOAMSprite02YCoord], a

        # 	ld [wShadowOAMSprite03YCoord], a

        # self.GBFadeOutToWhite()
        self.A = 0x1
        # 	ld [wUpdateSpritesEnabled], a ; enable UpdateSprites

        # Jump to RestoreFacingDirectionAndYScreenPos
        # 

        # LABEL: DoFlyAnimation
        self.A = [wFlyAnimBirdSpriteImageIndex]
        # 	xor $1 ; make the bird flap its wings

        # 	ld [wFlyAnimBirdSpriteImageIndex], a

        # 	ld [wSpritePlayerStateData1ImageIndex], a

        # self.Delay3()
        self.A = [wFlyAnimUsingCoordList]
        # Compare A with $ff
        # Jump to z, .skipCopyingCoords  #  if the bird is flapping its wings in place
        self.HL = wSpritePlayerStateData1YPixels
        self.A = [de]
        self.DE = (self.DE + 1) & 0xFF
        # 	ld [hli], a ; y

        self.HL = (self.HL + 1) & 0xFF
        self.A = [de]
        self.DE = (self.DE + 1) & 0xFF
        # 	ld [hl], a ; x

        # .skipCopyingCoords

        self.A = [wFlyAnimCounter]
        self.A = (self.A - 1) & 0xFF
        # 	ld [wFlyAnimCounter], a

        # Jump to nz, DoFlyAnimation
        return
        # 

        # LABEL: LoadBirdSpriteGraphics
        self.DE = BirdSprite
        self.HL = vNPCSprites
        # 	lb bc, BANK(BirdSprite), 12

        # self.CopyVideoData()
        self.DE = BirdSprite tile 12  #  moving animation sprite
        self.HL = vNPCSprites2
        # 	lb bc, BANK(BirdSprite), 12

        # Jump to CopyVideoData
        # 

        # LABEL: InitFacingDirectionList
        self.A = [wSpritePlayerStateData1ImageIndex]  #  (image index is locked to standing images)
        # 	ld [wSavedPlayerFacingDirection], a

        self.A = [wSpritePlayerStateData1YPixels]
        # 	ld [wSavedPlayerScreenY], a

        self.HL = PlayerSpinningFacingOrder
        self.DE = wFacingDirectionList
        self.BC = 4
        # self.CopyData()
        self.A = [wSpritePlayerStateData1ImageIndex]  #  (image index is locked to standing images)
        self.HL = wFacingDirectionList
        # ; find the place in the list that matches the current facing direction

        # .loop

        # Compare A with [hl]
        self.HL = (self.HL + 1) & 0xFF
        # Jump to nz, .loop
        self.HL = (self.HL - 1) & 0xFF
        return
        # 

        # LABEL: PlayerSpinningFacingOrder
        # ; The order of the direction the player's sprite is facing when teleporting

        # ; away. Creates a spinning effect.

        # 	db SPRITE_FACING_DOWN, SPRITE_FACING_LEFT, SPRITE_FACING_UP, SPRITE_FACING_RIGHT

        # 

        # LABEL: SpinPlayerSprite
        # ; copy the current value from the list into the sprite data and rotate the list

        self.A = [hl]
        # 	ld [wSpritePlayerStateData1ImageIndex], a ; (image index is locked to standing images)

        # Stack operation: push hl
        self.HL = wFacingDirectionList
        self.DE = wFacingDirectionList - 1
        self.BC = 4
        # self.CopyData()
        self.A = [wFacingDirectionList - 1]
        # 	ld [wFacingDirectionList + 3], a

        # Stack operation: pop hl
        return
        # 

        # LABEL: PlayerSpinInPlace
        # self.SpinPlayerSprite()
        self.A = [wPlayerSpinInPlaceAnimFrameDelay]
        self.C = self.A
        self.A = self.A & $3
        # Jump to nz, .skipPlayingSound
        # ; when the last delay was a multiple of 4, play a sound if there is one

        self.A = [wPlayerSpinInPlaceAnimSoundID]
        # Compare A with $ff
        # self.nz, PlaySound()
        # .skipPlayingSound

        self.A = [wPlayerSpinInPlaceAnimFrameDelayDelta]
        # 	add c

        # 	ld [wPlayerSpinInPlaceAnimFrameDelay], a

        self.C = self.A
        self.A = [wPlayerSpinInPlaceAnimFrameDelayEndValue]
        # Compare A with c
        # 	ret z

        # self.DelayFrames()
        # Jump to PlayerSpinInPlace
        # 

        # LABEL: PlayerSpinWhileMovingUpOrDown
        # self.SpinPlayerSprite()
        self.A = [wPlayerSpinWhileMovingUpOrDownAnimDeltaY]
        self.C = self.A
        self.A = [wSpritePlayerStateData1YPixels]
        # 	add c

        # 	ld [wSpritePlayerStateData1YPixels], a

        self.C = self.A
        self.A = [wPlayerSpinWhileMovingUpOrDownAnimMaxY]
        # Compare A with c
        # 	ret z

        self.A = [wPlayerSpinWhileMovingUpOrDownAnimFrameDelay]
        self.C = self.A
        # self.DelayFrames()
        # Jump to PlayerSpinWhileMovingUpOrDown
        # 

        # LABEL: RestoreFacingDirectionAndYScreenPos
        self.A = [wSavedPlayerScreenY]
        # 	ld [wSpritePlayerStateData1YPixels], a

        self.A = [wSavedPlayerFacingDirection]
        # 	ld [wSpritePlayerStateData1ImageIndex], a ; (image index is locked to standing images)

        return
        # 

        # ; if SGB, 2 frames, else 3 frames

        # LABEL: GetPlayerTeleportAnimFrameDelay
        self.A = [wOnSGB]
        # 	xor $1

        self.A = (self.A + 1) & 0xFF
        self.A = (self.A + 1) & 0xFF
        return
        # 

        # LABEL: IsPlayerStandingOnWarpPadOrHole:
        self.B = 0
        self.HL = WarpPadAndHoleData
        self.A = [wCurMapTileset]
        self.C = self.A
        # .loop

        self.A = [hli]
        # Compare A with $ff
        # Jump to z, .done
        # Compare A with c
        # Jump to nz, .nextEntry
        # 	lda_coord 8, 9

        # Compare A with [hl]
        # Jump to z, .foundMatch
        # .nextEntry

        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .loop
        # .foundMatch

        self.HL = (self.HL + 1) & 0xFF
        self.B = [hl]
        # .done

        self.A = self.B
        # 	ld [wStandingOnWarpPadOrHole], a

        return
        # 

        # INCLUDE "data/tilesets/warp_pad_hole_tile_ids.asm"

        # 

        # LABEL: FishingAnim
        self.C = 10
        # self.DelayFrames()
        self.HL = wMovementFlags
        # 	set BIT_LEDGE_OR_FISHING, [hl]

        self.DE = RedSprite
        self.HL = vNPCSprites tile $00
        # 	lb bc, BANK(RedSprite), 12

        # self.CopyVideoData()
        self.A = 0x4
        self.HL = RedFishingTiles
        # self.LoadAnimSpriteGfx()
        self.A = [wSpritePlayerStateData1ImageIndex]
        self.C = self.A
        self.B = 0x0
        self.HL = FishingRodOAM
        self.HL = (self.HL + BC) & 0xFF
        self.DE = wShadowOAMSprite39
        self.BC = 0x4
        # self.CopyData()
        self.C = 100
        # self.DelayFrames()
        self.A = [wRodResponse]
        self.A = self.A & self.A
        self.HL = NoNibbleText
        # Jump to z, .done
        # Compare A with $2
        self.HL = NothingHereText
        # Jump to z, .done
        # 

        # ; there was a bite

        # 

        # ; shake the player's sprite vertically

        self.B = 10
        # .loop

        self.HL = wSpritePlayerStateData1YPixels
        # self..ShakePlayerSprite()
        self.HL = wShadowOAMSprite39
        # self..ShakePlayerSprite()
        # self.Delay3()
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        # 

        # ; If the player is facing up, hide the fishing rod so it doesn't overlap with

        # ; the exclamation bubble that will be shown next.

        self.A = [wSpritePlayerStateData1ImageIndex]  #  (image index is locked to standing images)
        # Compare A with SPRITE_FACING_UP
        # Jump to nz, .skipHidingFishingRod
        self.A = 0xa0
        # 	ld [wShadowOAMSprite39YCoord], a

        # 

        # .skipHidingFishingRod

        self.HL = wEmotionBubbleSpriteIndex
        self.A = 0
        # 	ld [hli], a ; player's sprite

        # 	ld [hl], a ; EXCLAMATION_BUBBLE

        # 	predef EmotionBubble

        # 

        # ; If the player is facing up, unhide the fishing rod.

        self.A = [wSpritePlayerStateData1ImageIndex]  #  (image index is locked to standing images)
        # Compare A with SPRITE_FACING_UP
        # Jump to nz, .skipUnhidingFishingRod
        self.A = 0x44
        # 	ld [wShadowOAMSprite39YCoord], a

        # 

        # .skipUnhidingFishingRod

        self.HL = ItsABiteText
        # 

        # .done

        # self.PrintText()
        self.HL = wMovementFlags
        # 	res BIT_LEDGE_OR_FISHING, [hl]

        # self.LoadFontTilePatterns()
        return
        # 

        # .ShakePlayerSprite

        self.A = [hl]
        # 	xor $1

        # 	ld [hl], a

        return
        # 

        # LABEL: NoNibbleText
        # 	text_far _NoNibbleText

        # 	text_end

        # 

        # LABEL: NothingHereText
        # 	text_far _NothingHereText

        # 	text_end

        # 

        # LABEL: ItsABiteText
        # 	text_far _ItsABiteText

        # 	text_end

        # 

        # LABEL: FishingRodOAM
        # ; specifies how the fishing rod should be drawn on the screen

        # 	dbsprite  9, 11,  4,  3, $fd, 0         ; down

        # 	dbsprite  9,  8,  4,  4, $fd, 0         ; up

        # 	dbsprite  8, 10,  0,  0, $fe, 0         ; left

        # 	dbsprite 11, 10,  0,  0, $fe, OAM_XFLIP ; right

        # 

        # MACRO fishing_gfx

        # 	dw \1

        # 	db \2

        # 	db BANK(\1)

        # 	dw vNPCSprites tile \3

        # ENDM

        # 

        # LABEL: RedFishingTiles
        # 	fishing_gfx RedFishingTilesFront, 2, $02

        # 	fishing_gfx RedFishingTilesBack,  2, $06

        # 	fishing_gfx RedFishingTilesSide,  2, $0a

        # 	fishing_gfx RedFishingRodTiles,   3, $fd

        # 

        # LABEL: _HandleMidJump:
        self.A = [wPlayerJumpingYScreenCoordsIndex]
        self.C = self.A
        self.A = (self.A + 1) & 0xFF
        # Compare A with $10
        # Jump to nc, .finishedJump
        # 	ld [wPlayerJumpingYScreenCoordsIndex], a

        self.B = 0
        self.HL = PlayerJumpingYScreenCoords
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # 	ld [wSpritePlayerStateData1YPixels], a

        return
        # .finishedJump

        self.A = [wWalkCounter]
        # Compare A with 0
        # 	ret nz

        # self.UpdateSprites()
        # self.Delay3()
        self.A = 0
        # 	ldh [hJoyHeld], a

        # 	ldh [hJoyPressed], a

        # 	ldh [hJoyReleased], a

        # 	ld [wPlayerJumpingYScreenCoordsIndex], a

        self.HL = wMovementFlags
        # 	res BIT_LEDGE_OR_FISHING, [hl]

        self.HL = wStatusFlags5
        # 	res BIT_SCRIPTED_MOVEMENT_STATE, [hl]

        self.A = 0
        # 	ld [wJoyIgnore], a

        return
        # 

        # LABEL: PlayerJumpingYScreenCoords
        # ; Sequence of y screen coordinates for player's sprite when jumping over a ledge.

        # 	db $38, $36, $34, $32, $31, $30, $30, $30, $31, $32, $33, $34, $36, $38, $3C, $3C


