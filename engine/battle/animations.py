class Z80_engine_battle_animations:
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
        # ; Draws a "frame block". Frame blocks are blocks of tiles that are put

        # ; together to form frames in battle animations.

        # LABEL: DrawFrameBlock
        self.L = self.C
        self.H = self.B
        self.A = [hli]
        # 	ld [wNumFBTiles], a

        self.A = [wFBDestAddr + 1]
        self.E = self.A
        self.A = [wFBDestAddr]
        self.D = self.A
        self.A = 0
        # 	ld [wFBTileCounter], a ; loop counter

        # .loop

        self.A = [wFBTileCounter]
        self.A = (self.A + 1) & 0xFF
        # 	ld [wFBTileCounter], a

        self.A = [wSubAnimTransform]
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .flipHorizontalAndVertical  #  SUBANIMTYPE_HVFLIP
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .flipHorizontalTranslateDown  #  SUBANIMTYPE_HFLIP
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .flipBaseCoords  #  SUBANIMTYPE_COORDFLIP
        # .noTransformation

        self.A = [wBaseCoordY]
        # 	add [hl]

        # 	ld [de], a ; store Y

        self.HL = (self.HL + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.A = [wBaseCoordX]
        # Jump to .finishCopying
        # .flipBaseCoords

        self.A = [wBaseCoordY]
        self.B = self.A
        self.A = 136
        self.A = (self.A - self.B) & 0xFF  #  flip Y base coordinate
        # 	add [hl] ; Y offset

        # 	ld [de], a ; store Y

        self.HL = (self.HL + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.A = [wBaseCoordX]
        self.B = self.A
        self.A = 168
        self.A = (self.A - self.B) & 0xFF  #  flip X base coordinate
        # .finishCopying ; finish copying values to OAM (when subanimation not transformed)

        # 	add [hl] ; X offset

        # 	ld [de], a ; store X

        self.HL = (self.HL + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.A = [hli]
        # 	add $31 ; base tile ID for battle animations

        # 	ld [de], a ; store tile ID

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hli]
        # 	ld [de], a ; store flags

        self.DE = (self.DE + 1) & 0xFF
        # Jump to .nextTile
        # .flipHorizontalAndVertical

        self.A = [wBaseCoordY]
        # 	add [hl] ; Y offset

        self.B = self.A
        self.A = 136
        self.A = (self.A - self.B) & 0xFF  #  flip Y coordinate
        # 	ld [de], a ; store Y

        self.HL = (self.HL + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.A = [wBaseCoordX]
        # 	add [hl] ; X offset

        self.B = self.A
        self.A = 168
        self.A = (self.A - self.B) & 0xFF  #  flip X coordinate
        # 	ld [de], a ; store X

        self.HL = (self.HL + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.A = [hli]
        # 	add $31 ; base tile ID for battle animations

        # 	ld [de], a ; store tile ID

        self.DE = (self.DE + 1) & 0xFF
        # ; toggle horizontal and vertical flip

        self.A = [hli]  #  flags
        self.A = self.A & self.A
        self.B = OAM_YFLIP | OAM_XFLIP
        # Jump to z, .storeFlags1
        # Compare A with OAM_XFLIP
        self.B = OAM_YFLIP
        # Jump to z, .storeFlags1
        # Compare A with OAM_YFLIP
        self.B = OAM_XFLIP
        # Jump to z, .storeFlags1
        self.B = 0
        # .storeFlags1

        self.A = self.B
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # Jump to .nextTile
        # .flipHorizontalTranslateDown

        self.A = [wBaseCoordY]
        # 	add [hl]

        # 	add 40 ; translate Y coordinate downwards

        # 	ld [de], a ; store Y

        self.HL = (self.HL + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.A = [wBaseCoordX]
        # 	add [hl]

        self.B = self.A
        self.A = 168
        self.A = (self.A - self.B) & 0xFF  #  flip X coordinate
        # 	ld [de], a ; store X

        self.HL = (self.HL + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.A = [hli]
        # 	add $31 ; base tile ID for battle animations

        # 	ld [de], a ; store tile ID

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hli]
        # 	bit B_OAM_XFLIP, a

        # Jump to nz, .disableHorizontalFlip
        # .enableHorizontalFlip

        # 	set B_OAM_XFLIP, a

        # Jump to .storeFlags2
        # .disableHorizontalFlip

        # 	res B_OAM_XFLIP, a

        # .storeFlags2

        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # .nextTile

        self.A = [wFBTileCounter]
        self.C = self.A
        self.A = [wNumFBTiles]
        # Compare A with c
        # Jump to nz, .loop  #  go back up if there are more tiles to draw
        # .afterDrawingTiles

        self.A = [wFBMode]
        # Compare A with FRAMEBLOCKMODE_02
        # Jump to z, .advanceFrameBlockDestAddr  #  skip delay and don't clean OAM buffer
        self.A = [wSubAnimFrameDelay]
        self.C = self.A
        # self.DelayFrames()
        self.A = [wFBMode]
        # Compare A with FRAMEBLOCKMODE_03
        # Jump to z, .advanceFrameBlockDestAddr  #  skip cleaning OAM buffer
        # Compare A with FRAMEBLOCKMODE_04
        # Jump to z, .done  #  skip cleaning OAM buffer and don't advance the frame block destination address
        self.A = [wAnimationID]
        # Compare A with GROWL
        # Jump to z, .resetFrameBlockDestAddr
        # self.AnimationCleanOAM()
        # .resetFrameBlockDestAddr

        self.HL = wShadowOAM
        self.A = self.L
        # 	ld [wFBDestAddr + 1], a

        self.A = self.H
        # 	ld [wFBDestAddr], a ; set destination address to beginning of OAM buffer

        return
        # .advanceFrameBlockDestAddr

        self.A = self.E
        # 	ld [wFBDestAddr + 1], a

        self.A = self.D
        # 	ld [wFBDestAddr], a

        # .done

        return
        # 

        # LABEL: PlayAnimation
        self.A = 0
        # 	ldh [hROMBankTemp], a ; it looks like nothing reads this

        # 	ld [wSubAnimTransform], a

        self.A = [wAnimationID]  #  get animation number
        self.A = (self.A - 1) & 0xFF
        self.L = self.A
        self.H = 0
        self.HL = (self.HL + HL) & 0xFF
        self.DE = AttackAnimationPointers  #  animation command stream pointers
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # .animationLoop

        # 	vc_hook Stop_reducing_move_anim_flashing_Thunderbolt

        self.A = [hli]
        # 	vc_hook_red Stop_reducing_move_anim_flashing_Reflect

        # 	vc_hook_blue Stop_reducing_move_anim_flashing_Self_Destruct

        # Compare A with -1
        # 	vc_hook_blue Stop_reducing_move_anim_flashing_Reflect

        # Jump to z, .AnimationOver
        # Compare A with FIRST_SE_ID  #  is this subanimation or a special effect?
        # Jump to c, .playSubanimation
        # .doSpecialEffect

        self.C = self.A
        self.DE = SpecialEffectPointers
        # .searchSpecialEffectTableLoop

        self.A = [de]
        # Compare A with c
        # Jump to z, .foundMatch
        self.DE = (self.DE + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        # Jump to .searchSpecialEffectTableLoop
        # .foundMatch

        self.A = [hli]
        # Compare A with NO_MOVE - 1  #  is there a sound to play?
        # Jump to z, .skipPlayingSound
        # 	ld [wAnimSoundID], a ; store sound

        # Stack operation: push hl
        # Stack operation: push de
        # self.GetMoveSound()
        # self.PlaySound()
        # Stack operation: pop de
        # Stack operation: pop hl
        # .skipPlayingSound

        # Stack operation: push hl
        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        self.L = self.A
        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        self.H = self.A
        self.DE = .nextAnimationCommand
        # Stack operation: push de
        # Jump to hl  #  jump to special effect function
        # .playSubanimation

        self.C = self.A
        self.A = self.A & %00111111
        # 	ld [wSubAnimFrameDelay], a

        self.A = 0
        # 	sla c

        # 	rla

        # 	sla c

        # 	rla

        # 	ld [wWhichBattleAnimTileset], a

        self.A = [hli]  #  sound
        # 	ld [wAnimSoundID], a ; store sound

        self.A = [hli]  #  subanimation ID
        self.C = self.L
        self.B = self.H
        self.L = self.A
        self.H = 0
        self.HL = (self.HL + HL) & 0xFF
        self.DE = SubanimationPointers
        self.HL = (self.HL + DE) & 0xFF
        self.A = self.L
        # 	ld [wSubAnimAddrPtr], a

        self.A = self.H
        # 	ld [wSubAnimAddrPtr + 1], a

        self.L = self.C
        self.H = self.B
        # Stack operation: push hl
        # 	ldh a, [rOBP0]

        # Stack operation: push af
        self.A = [wAnimPalette]
        # 	ldh [rOBP0], a

        # self.LoadMoveAnimationTiles()
        # 	vc_hook Reduce_move_anim_flashing_Mega_Punch_Self_Destruct_Explosion

        # self.LoadSubanimation()
        # self.PlaySubanimation()
        # 	vc_hook_red Stop_reducing_move_anim_flashing_Mega_Punch

        # 	vc_hook_blue Stop_reducing_move_anim_flashing_Mega_Punch_Explosion

        # Stack operation: pop af
        # 	vc_hook_red Stop_reducing_move_anim_flashing_Blizzard

        # 	ldh [rOBP0], a

        # .nextAnimationCommand

        # 	vc_hook_red Stop_reducing_move_anim_flashing_Hyper_Beam

        # 	vc_hook_blue Stop_reducing_move_anim_flashing_Bubblebeam_Hyper_Beam_Blizzard

        # Stack operation: pop hl
        # 	vc_hook Stop_reducing_move_anim_flashing_Guillotine

        # Jump to .animationLoop
        # .AnimationOver

        return
        # 

        # LABEL: LoadSubanimation
        # 	vc_hook Reduce_move_anim_flashing_Guillotine

        self.A = [wSubAnimAddrPtr + 1]
        # 	vc_hook Reduce_move_anim_flashing_Mega_Kick

        self.H = self.A
        # 	vc_hook_red Reduce_move_anim_flashing_Blizzard

        self.A = [wSubAnimAddrPtr]
        # 	vc_hook_red Reduce_move_anim_flashing_Self_Destruct

        self.L = self.A
        self.A = [hli]
        self.E = self.A
        # 	vc_hook Reduce_move_anim_flashing_Explosion

        self.A = [hl]
        # 	vc_hook Reduce_move_anim_flashing_Thunderbolt

        self.D = self.A  #  de = address of subanimation
        self.A = [de]
        # 	vc_hook_blue Reduce_move_anim_flashing_Rock_Slide

        self.B = self.A
        # 	vc_hook Reduce_move_anim_flashing_Spore

        self.A = self.A & %00011111
        # 	vc_hook Reduce_move_anim_flashing_Bubblebeam

        # 	ld [wSubAnimCounter], a ; number of frame blocks

        # 	vc_hook_red Reduce_move_anim_flashing_Rock_Slide

        # 	vc_hook_blue Reduce_move_anim_flashing_Self_Destruct

        self.A = self.B
        self.A = self.A & %11100000
        # Compare A with SUBANIMTYPE_ENEMY << 5
        # 	vc_hook_blue Reduce_move_anim_flashing_Blizzard

        # Jump to nz, .isNotType5
        # .isType5

        # self.GetSubanimationTransform2()
        # Jump to .saveTransformation
        # .isNotType5

        # 	vc_hook Reduce_move_anim_flashing_Hyper_Beam

        # self.GetSubanimationTransform1()
        # .saveTransformation

        # ; place the upper 3 bits of a into bits 0-2 of a before storing

        # 	srl a

        # 	swap a

        # 	ld [wSubAnimTransform], a

        # Compare A with SUBANIMTYPE_REVERSE
        self.HL = 0
        # Jump to nz, .storeSubentryAddr
        # ; if the animation is reversed, then place the initial subentry address at the end of the list of subentries

        self.A = [wSubAnimCounter]
        self.A = (self.A - 1) & 0xFF
        self.BC = 3
        # .loop

        self.HL = (self.HL + BC) & 0xFF
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .loop
        # .storeSubentryAddr

        self.DE = (self.DE + 1) & 0xFF
        self.HL = (self.HL + DE) & 0xFF
        self.A = self.L
        # 	ld [wSubAnimSubEntryAddr], a

        self.A = self.H
        # 	ld [wSubAnimSubEntryAddr + 1], a

        return
        # 

        # ; called if the subanimation type is not SUBANIMTYPE_ENEMY

        # ; sets the transform to SUBANIMTYPE_NORMAL if it's the player's turn

        # ; sets the transform to the subanimation type if it's the enemy's turn

        # LABEL: GetSubanimationTransform1
        # 	vc_hook Reduce_move_anim_flashing_Reflect

        self.B = self.A
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.A = self.B
        # 	ret nz

        self.A = 0  #  SUBANIMTYPE_NORMAL << 5
        return
        # 

        # ; called if the subanimation type is SUBANIMTYPE_ENEMY

        # ; sets the transform to SUBANIMTYPE_HFLIP if it's the player's turn

        # ; sets the transform to SUBANIMTYPE_NORMAL if it's the enemy's turn

        # LABEL: GetSubanimationTransform2
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.A = SUBANIMTYPE_HFLIP << 5
        # 	ret z

        self.A = 0  #  SUBANIMTYPE_NORMAL << 5
        return
        # 

        # ; loads tile patterns for battle animations

        # LABEL: LoadMoveAnimationTiles
        self.A = [wWhichBattleAnimTileset]
        # 	add a

        # 	add a

        self.HL = MoveAnimationTilesPointers
        self.E = self.A
        self.D = 0
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]
        # 	ld [wTempTilesetNumTiles], a ; number of tiles

        self.A = [hli]
        self.E = self.A
        self.A = [hl]
        self.D = self.A  #  de = address of tileset
        self.HL = vSprites tile $31
        self.B = BANK(MoveAnimationTiles0)  #  ROM bank
        self.A = [wTempTilesetNumTiles]
        self.C = self.A  #  number of tiles
        # Jump to CopyVideoData  #  load tileset
        # 

        # MACRO anim_tileset

        # 	db \1

        # 	dw \2

        # 	db -1 ; padding

        # ENDM

        # 

        # LABEL: MoveAnimationTilesPointers
        # 	; number of tiles, gfx pointer

        # 	anim_tileset 79, MoveAnimationTiles0

        # 	anim_tileset 79, MoveAnimationTiles1

        # 	anim_tileset 64, MoveAnimationTiles2

        # 

        # LABEL: MoveAnimationTiles0
        # LABEL: MoveAnimationTiles2
        # 	INCBIN "gfx/battle/move_anim_0.2bpp"

        # 

        # LABEL: MoveAnimationTiles1
        # 	INCBIN "gfx/battle/move_anim_1.2bpp"

        # 

        # LABEL: SlotMachineTiles2
        # IF DEF(_RED)

        # 	INCBIN "gfx/slots/red_slots_2.2bpp"

        # ENDC

        # IF DEF(_BLUE)

        # 	INCBIN "gfx/slots/blue_slots_2.2bpp"

        # ENDC

        # LABEL: SlotMachineTiles2End
        # 

        # LABEL: MoveAnimation
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        # Stack operation: push af
        # self.WaitForSoundToFinish()
        # self.SetAnimationPalette()
        self.A = [wAnimationID]
        self.A = self.A & self.A
        # Jump to z, .animationFinished
        # 

        # 	; if throwing a Poké Ball, skip the regular animation code

        # Compare A with TOSS_ANIM
        # Jump to nz, .moveAnimation
        self.DE = .animationFinished
        # Stack operation: push de
        # Jump to TossBallAnimation
        # 

        # .moveAnimation

        # 	; check if battle animations are disabled in the options

        self.A = [wOptions]
        # 	bit BIT_BATTLE_ANIMATION, a

        # Jump to nz, .animationsDisabled
        # self.ShareMoveAnimations()
        # self.PlayAnimation()
        # 	vc_hook_red Stop_reducing_move_anim_flashing_Bubblebeam_Mega_Kick

        # 	vc_hook_blue Stop_reducing_move_anim_flashing_Spore

        # Jump to .next4
        # .animationsDisabled

        self.C = 30
        # self.DelayFrames()
        # .next4

        # 	vc_hook_red Stop_reducing_move_anim_flashing

        # 	vc_hook_blue Stop_reducing_move_anim_flashing_Rock_Slide_Dream_Eater

        # self.PlayApplyingAttackAnimation()  #  shake the screen or flash the pic in and out (to show damage)
        # .animationFinished

        # self.WaitForSoundToFinish()
        self.A = 0
        # 	ld [wSubAnimSubEntryAddr], a

        # 	ld [wUnusedMoveAnimByte], a

        # 	ld [wSubAnimTransform], a

        self.A = (self.A - 1) & 0xFF  #  NO_MOVE - 1
        # 	ld [wAnimSoundID], a

        # Stack operation: pop af
        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        return
        # 

        # LABEL: ShareMoveAnimations
        # ; some moves just reuse animations from status conditions

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # 	ret z

        # 

        # 	; opponent's turn

        # 

        self.A = [wAnimationID]
        # 

        # Compare A with AMNESIA
        self.B = CONF_ANIM
        # Jump to z, .replaceAnim
        # 

        # Compare A with REST
        self.B = SLP_ANIM
        # 	ret nz

        # 

        # .replaceAnim

        self.A = self.B
        # 	ld [wAnimationID], a

        return
        # 

        # LABEL: PlayApplyingAttackAnimation
        # ; Generic animation that shows after the move's individual animation

        # ; Different animation depending on whether the move has an additional effect and on whose turn it is

        self.A = [wAnimationType]
        self.A = self.A & self.A
        # 	ret z

        self.A = (self.A - 1) & 0xFF
        # 	add a

        self.C = self.A
        self.B = 0
        self.HL = AnimationTypePointerTable
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # Jump to hl
        # 

        # LABEL: AnimationTypePointerTable
        # 	dw ShakeScreenVertically        ; enemy mon has used a damaging move without a side effect

        # 	dw ShakeScreenHorizontallyHeavy ; enemy mon has used a damaging move with a side effect

        # 	dw ShakeScreenHorizontallySlow  ; enemy mon has used a non-damaging move

        # 	dw BlinkEnemyMonSprite          ; player mon has used a damaging move without a side effect

        # 	dw ShakeScreenHorizontallyLight ; player mon has used a damaging move with a side effect

        # 	dw ShakeScreenHorizontallySlow2 ; player mon has used a non-damaging move

        # 

        # LABEL: ShakeScreenVertically
        # self.PlayApplyingAttackSound()
        self.B = 8
        # Jump to AnimationShakeScreenVertically
        # 

        # LABEL: ShakeScreenHorizontallyHeavy
        # self.PlayApplyingAttackSound()
        self.B = 8
        # Jump to AnimationShakeScreenHorizontallyFast
        # 

        # LABEL: ShakeScreenHorizontallySlow
        # 	lb bc, 6, 2

        # Jump to AnimationShakeScreenHorizontallySlow
        # 

        # LABEL: BlinkEnemyMonSprite
        # self.PlayApplyingAttackSound()
        # Jump to AnimationBlinkEnemyMon
        # 

        # LABEL: ShakeScreenHorizontallyLight
        # self.PlayApplyingAttackSound()
        self.B = 2
        # Jump to AnimationShakeScreenHorizontallyFast
        # 

        # LABEL: ShakeScreenHorizontallySlow2
        # 	lb bc, 3, 2

        # 

        # LABEL: AnimationShakeScreenHorizontallySlow
        # Stack operation: push bc
        # Stack operation: push bc
        # .loop1

        # 	ldh a, [rWX]

        self.A = (self.A + 1) & 0xFF
        # 	ldh [rWX], a

        self.C = 2
        # self.DelayFrames()
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop1
        # Stack operation: pop bc
        # .loop2

        # 	ldh a, [rWX]

        self.A = (self.A - 1) & 0xFF
        # 	ldh [rWX], a

        self.C = 2
        # self.DelayFrames()
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop2
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, AnimationShakeScreenHorizontallySlow
        return
        # 

        # LABEL: SetAnimationPalette
        self.A = [wOnSGB]
        self.A = self.A & self.A
        self.A = 0xe4
        # Jump to z, .notSGB
        self.A = 0xf0
        # 	ld [wAnimPalette], a

        self.B = 0xe4
        self.A = [wAnimationID]
        # Compare A with TRADE_BALL_DROP_ANIM
        # Jump to c, .next
        # Compare A with TRADE_BALL_POOF_ANIM + 1
        # Jump to nc, .next
        self.B = 0xf0
        # .next

        self.A = self.B
        # 	ldh [rOBP0], a

        self.A = 0x6c
        # 	ldh [rOBP1], a

        return
        # .notSGB

        self.A = 0xe4
        # 	ld [wAnimPalette], a

        # 	vc_hook Reduce_move_anim_flashing_Dream_Eater

        # 	ldh [rOBP0], a

        self.A = 0x6c
        # 	ldh [rOBP1], a

        return
        # 

        # LABEL: PlaySubanimation
        self.A = [wAnimSoundID]
        # Compare A with NO_MOVE - 1
        # Jump to z, .skipPlayingSound
        # self.GetMoveSound()
        # self.PlaySound()
        # .skipPlayingSound

        self.HL = wShadowOAM
        self.A = self.L
        # 	ld [wFBDestAddr + 1], a

        self.A = self.H
        # 	ld [wFBDestAddr], a

        self.A = [wSubAnimSubEntryAddr + 1]
        self.H = self.A
        self.A = [wSubAnimSubEntryAddr]
        self.L = self.A
        # .loop

        # Stack operation: push hl
        self.C = [hl]  #  frame block ID
        self.B = 0
        self.HL = FrameBlockPointers
        self.HL = (self.HL + BC) & 0xFF
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.C = self.A
        self.A = [hli]
        self.B = self.A
        # Stack operation: pop hl
        self.HL = (self.HL + 1) & 0xFF
        # Stack operation: push hl
        self.E = [hl]  #  base coordinate ID
        self.D = 0
        self.HL = FrameBlockBaseCoords  #  base coordinate table
        self.HL = (self.HL + DE) & 0xFF
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]
        # 	ld [wBaseCoordY], a

        self.A = [hl]
        # 	ld [wBaseCoordX], a

        # Stack operation: pop hl
        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]  #  frame block mode
        # 	ld [wFBMode], a

        # self.DrawFrameBlock()
        # self.DoSpecialEffectByAnimationId()  #  run animation-specific function (if there is one)
        self.A = [wSubAnimCounter]
        self.A = (self.A - 1) & 0xFF
        # 	ld [wSubAnimCounter], a

        # 	ret z

        self.A = [wSubAnimSubEntryAddr + 1]
        self.H = self.A
        self.A = [wSubAnimSubEntryAddr]
        self.L = self.A
        self.A = [wSubAnimTransform]
        # Compare A with SUBANIMTYPE_REVERSE
        self.BC = 3
        # Jump to nz, .nextSubanimationSubentry
        self.BC = -3
        # .nextSubanimationSubentry

        self.HL = (self.HL + BC) & 0xFF
        self.A = self.H
        # 	ld [wSubAnimSubEntryAddr + 1], a

        self.A = self.L
        # 	ld [wSubAnimSubEntryAddr], a

        # Jump to .loop
        # 

        # LABEL: AnimationCleanOAM
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        # Stack operation: push af
        # self.DelayFrame()
        # self.ClearSprites()
        # Stack operation: pop af
        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        return
        # 

        # ; this runs after each frame block is drawn in a subanimation

        # ; it runs a particular special effect based on the animation ID

        # LABEL: DoSpecialEffectByAnimationId
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        self.A = [wAnimationID]
        self.HL = AnimationIdSpecialEffects
        self.DE = 3
        # self.IsInArray()
        # Jump to nc, .done
        self.HL = (self.HL + 1) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        self.DE = .done
        # Stack operation: push de
        # Jump to hl
        # .done

        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        return
        # 

        # INCLUDE "data/battle_anims/special_effects.asm"

        # 

        # LABEL: DoBallTossSpecialEffects
        self.A = [wCurItem]
        # Compare A with ULTRA_BALL + 1  #  is it a Master Ball or Ultra Ball?
        # Jump to nc, .skipFlashingEffect
        # .flashingEffect ; do a flashing effect if it's Master Ball or Ultra Ball

        # 	ldh a, [rOBP0]

        # 	xor %00111100 ; complement colors 1 and 2

        # 	ldh [rOBP0], a

        # .skipFlashingEffect

        self.A = [wSubAnimCounter]
        # Compare A with 11  #  is it the beginning of the subanimation?
        # Jump to nz, .skipPlayingSound
        # ; if it is the beginning of the subanimation, play a sound

        self.A = SFX_BALL_TOSS
        # self.PlaySound()
        # .skipPlayingSound

        self.A = [wIsInBattle]
        # Compare A with 2  #  is it a trainer battle?
        # Jump to z, .isTrainerBattle
        self.A = [wPokeBallAnimData]
        # Compare A with $10  #  is the enemy pokemon the Ghost Marowak?
        # 	ret nz

        # ; if the enemy pokemon is the Ghost Marowak, make it dodge during the last 3 frames

        self.A = [wSubAnimCounter]
        # Compare A with 3
        # Jump to z, .moveGhostMarowakLeft
        # Compare A with 2
        # Jump to z, .moveGhostMarowakLeft
        # Compare A with 1
        # 	ret nz

        # .moveGhostMarowakLeft

        # 	hlcoord 17, 0

        self.DE = 20
        # 	lb bc, 7, 7

        # .loop

        # Stack operation: push hl
        # Stack operation: push bc
        # self.AnimCopyRowRight()  #  move row of tiles left
        # Stack operation: pop bc
        # Stack operation: pop hl
        self.HL = (self.HL + DE) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        self.A = %00001000
        # 	ldh [rAUD1SWEEP], a ; Channel 1 sweep register

        return
        # .isTrainerBattle ; if it's a trainer battle, shorten the animation by one frame

        self.A = [wSubAnimCounter]
        # Compare A with 3
        # 	ret nz

        self.A = (self.A - 1) & 0xFF
        # 	ld [wSubAnimCounter], a

        return
        # 

        # LABEL: DoBallShakeSpecialEffects
        self.A = [wSubAnimCounter]
        # Compare A with 4  #  is it the beginning of a shake?
        # Jump to nz, .skipPlayingSound
        # ; if it is the beginning of a shake, play a sound and wait 2/3 of a second

        self.A = SFX_TINK
        # self.PlaySound()
        self.C = 40
        # self.DelayFrames()
        # .skipPlayingSound

        self.A = [wSubAnimCounter]
        self.A = (self.A - 1) & 0xFF
        # 	ret nz

        # ; if it's the end of the ball shaking subanimation, check if more shakes are left and restart the subanimation

        self.A = [wNumShakes]  #  number of shakes
        self.A = (self.A - 1) & 0xFF  #  decrement number of shakes
        # 	ld [wNumShakes], a

        # 	ret z

        # ; if there are shakes left, restart the subanimation

        self.A = [wSubAnimSubEntryAddr]
        self.L = self.A
        self.A = [wSubAnimSubEntryAddr + 1]
        self.H = self.A
        self.DE = -(4 * 3)  #  4 subentries and 3 bytes per subentry
        self.HL = (self.HL + DE) & 0xFF
        self.A = self.L
        # 	ld [wSubAnimSubEntryAddr], a

        self.A = self.H
        # 	ld [wSubAnimSubEntryAddr + 1], a

        self.A = 5  #  number of subentries in the ball shaking subanimation plus one
        # 	ld [wSubAnimCounter], a

        return
        # 

        # ; plays a sound after the second frame of the poof animation

        # LABEL: DoPoofSpecialEffects
        self.A = [wSubAnimCounter]
        # Compare A with 5
        # 	ret nz

        self.A = SFX_BALL_POOF
        # Jump to PlaySound
        # 

        # LABEL: DoRockSlideSpecialEffects
        self.A = [wSubAnimCounter]
        # Compare A with 12
        # 	ret nc

        # Compare A with 8
        # Jump to nc, .shakeScreen
        # Compare A with 1
        # Jump to z, AnimationFlashScreen  #  if it's the end of the subanimation, flash the screen
        return
        # ; if the subanimation counter is between 8 and 11, shake the screen horizontally and vertically

        # .shakeScreen

        self.B = 1
        # 	predef PredefShakeScreenHorizontally ; shake horizontally

        self.B = 1
        # 	predef_jump PredefShakeScreenVertically ; shake vertically

        # 

        # LABEL: FlashScreenEveryEightFrameBlocks
        self.A = [wSubAnimCounter]
        self.A = self.A & 7  #  is the subanimation counter exactly 8?
        # self.z, AnimationFlashScreen()  #  if so, flash the screen
        return
        # 

        # ; flashes the screen if the subanimation counter is divisible by 4

        # LABEL: FlashScreenEveryFourFrameBlocks
        self.A = [wSubAnimCounter]
        self.A = self.A & 3
        # self.z, AnimationFlashScreen()
        return
        # 

        # ; used for Explosion and Selfdestruct

        # LABEL: DoExplodeSpecialEffects
        self.A = [wSubAnimCounter]
        # Compare A with 1  #  is it the end of the subanimation?
        # Jump to nz, FlashScreenEveryFourFrameBlocks
        # ; if it's the end of the subanimation, make the attacking pokemon disappear

        # 	hlcoord 1, 5

        # Jump to AnimationHideMonPic  #  make pokemon disappear
        # 

        # ; flashes the screen when subanimation counter is 1 modulo 4

        # LABEL: DoBlizzardSpecialEffects
        self.A = [wSubAnimCounter]
        # Compare A with 13
        # Jump to z, AnimationFlashScreen
        # Compare A with 9
        # Jump to z, AnimationFlashScreen
        # Compare A with 5
        # Jump to z, AnimationFlashScreen
        # Compare A with 1
        # Jump to z, AnimationFlashScreen
        return
        # 

        # ; flashes the screen at 3 points in the subanimation

        # ; unused

        # LABEL: FlashScreenUnused
        self.A = [wSubAnimCounter]
        # Compare A with 14
        # Jump to z, AnimationFlashScreen
        # Compare A with 9
        # Jump to z, AnimationFlashScreen
        # Compare A with 2
        # Jump to z, AnimationFlashScreen
        return
        # 

        # ; function to make the pokemon disappear at the beginning of the animation

        # LABEL: TradeHidePokemon
        self.A = [wSubAnimCounter]
        # Compare A with 6
        # 	ret nz

        self.A = 2 * SCREEN_WIDTH + 7
        # Jump to ClearMonPicFromTileMap  #  make pokemon disappear
        # 

        # ; function to make a shaking pokeball jump up at the end of the animation

        # LABEL: TradeShakePokeball
        self.A = [wSubAnimCounter]
        # Compare A with 1
        # 	ret nz

        # ; if it's the end of the animation, make the ball jump up

        self.DE = BallMoveDistances1
        # .loop

        self.HL = wShadowOAM
        self.BC = 4
        # .innerLoop

        self.A = [de]
        # Compare A with $ff
        # Jump to z, .done
        # 	add [hl] ; add to Y value of OAM entry

        # 	ld [hl], a

        self.HL = (self.HL + BC) & 0xFF
        self.A = self.L
        # Compare A with 4 * 4  #  there are 4 entries, each 4 bytes
        # Jump to nz, .innerLoop
        self.DE = (self.DE + 1) & 0xFF
        # Stack operation: push bc
        # self.Delay3()
        # Stack operation: pop bc
        # Jump to .loop
        # .done

        # self.AnimationCleanOAM()
        self.A = SFX_TRADE_MACHINE
        # Jump to PlaySound
        # 

        # LABEL: BallMoveDistances1
        # 	db -12, -12, -8

        # 	db -1 ; end

        # 

        # ; function to make the pokeball jump up

        # LABEL: TradeJumpPokeball
        self.DE = BallMoveDistances2
        # .loop

        self.HL = wShadowOAM
        self.BC = 4
        # .innerLoop

        self.A = [de]
        # Compare A with $ff
        # Jump to z, ClearScreen
        # 	add [hl]

        # 	ld [hl], a

        self.HL = (self.HL + BC) & 0xFF
        self.A = self.L
        # Compare A with 4 * 4  #  there are 4 entries, each 4 bytes
        # Jump to nz, .innerLoop
        self.DE = (self.DE + 1) & 0xFF
        # Stack operation: push de
        self.A = [de]
        # Compare A with 12
        # Jump to z, .playSound
        # Compare A with $ff
        # Jump to nz, .skipPlayingSound
        # .playSound ; play sound if next move distance is 12 or this is the last one

        self.A = SFX_SWAP
        # self.PlaySound()
        # .skipPlayingSound

        # Stack operation: push bc
        self.C = 5
        # self.DelayFrames()
        # Stack operation: pop bc
        # 	ldh a, [hSCX] ; background scroll X

        self.A = (self.A - 8) & 0xFF  #  scroll to the left
        # 	ldh [hSCX], a

        # Stack operation: pop de
        # Jump to .loop
        # 

        # LABEL: BallMoveDistances2
        # 	db 11, 12, -12, -7, 7, 12, -8, 8

        # 	db -1 ; end

        # 

        # ; this function copies the current musical note graphic

        # ; so that there are two musical notes flying towards the defending pokemon

        # LABEL: DoGrowlSpecialEffects
        self.HL = wShadowOAM
        self.DE = wShadowOAMSprite04
        self.BC = 0x10
        # self.CopyData()  #  copy the musical note graphic
        self.A = [wSubAnimCounter]
        self.A = (self.A - 1) & 0xFF
        # self.z, AnimationCleanOAM()  #  clean up at the end of the subanimation
        return
        # 

        # ; this is associated with Tail Whip, but Tail Whip doesn't use any subanimations

        # LABEL: TailWhipAnimationUnused
        self.A = 1
        # 	ld [wSubAnimCounter], a

        self.C = 20
        # Jump to DelayFrames
        # 

        # INCLUDE "data/battle_anims/special_effect_pointers.asm"

        # 

        # LABEL: AnimationDelay10
        self.C = 10
        # Jump to DelayFrames
        # 

        # ; calls a function with the turn flipped from player to enemy or vice versa

        # ; input - hl - address of function to call

        # LABEL: CallWithTurnFlipped
        # 	ldh a, [hWhoseTurn]

        # Stack operation: push af
        # 	xor 1

        # 	ldh [hWhoseTurn], a

        self.DE = .returnAddress
        # Stack operation: push de
        # Jump to hl
        # .returnAddress

        # Stack operation: pop af
        # 	ldh [hWhoseTurn], a

        return
        # 

        # ; flashes the screen for an extended period (48 frames)

        # LABEL: AnimationFlashScreenLong
        self.A = 3  #  cycle through the palettes 3 times
        # 	ld [wFlashScreenLongCounter], a

        self.A = [wOnSGB]  #  running on SGB?
        self.A = self.A & self.A
        self.HL = FlashScreenLongMonochrome
        # Jump to z, .loop
        self.HL = FlashScreenLongSGB
        # .loop

        # Stack operation: push hl
        # .innerLoop

        self.A = [hli]
        # Compare A with 1
        # Jump to z, .endOfPalettes
        # 	ldh [rBGP], a

        # self.FlashScreenLongDelay()
        # Jump to .innerLoop
        # .endOfPalettes

        self.A = [wFlashScreenLongCounter]
        self.A = (self.A - 1) & 0xFF
        # 	ld [wFlashScreenLongCounter], a

        # Stack operation: pop hl
        # Jump to nz, .loop
        # 	vc_hook_red Stop_reducing_move_anim_flashing_Psychic

        return
        # 

        # ; BG palettes

        # LABEL: FlashScreenLongMonochrome
        # 	dc 3, 3, 2, 1

        # 	dc 3, 3, 3, 2

        # 	dc 3, 3, 3, 3

        # 	dc 3, 3, 3, 2

        # 	dc 3, 3, 2, 1

        # 	dc 3, 2, 1, 0

        # 	dc 2, 1, 0, 0

        # 	dc 1, 0, 0, 0

        # 	dc 0, 0, 0, 0

        # 	dc 1, 0, 0, 0

        # 	dc 2, 1, 0, 0

        # 	dc 3, 2, 1, 0

        # 	db 1 ; end

        # 

        # ; BG palettes

        # LABEL: FlashScreenLongSGB
        # 	dc 3, 3, 2, 0

        # 	dc 3, 3, 3, 0

        # 	dc 3, 3, 3, 3

        # 	dc 3, 3, 3, 0

        # 	dc 3, 3, 2, 0

        # 	dc 3, 2, 1, 0

        # 	dc 2, 1, 0, 0

        # 	dc 1, 0, 0, 0

        # 	dc 0, 0, 0, 0

        # 	dc 1, 0, 0, 0

        # 	dc 2, 1, 0, 0

        # 	dc 3, 2, 1, 0

        # 	db 1 ; end

        # 

        # ; causes a delay of 2 frames for the first cycle

        # ; causes a delay of 1 frame for the second and third cycles

        # LABEL: FlashScreenLongDelay
        self.A = [wFlashScreenLongCounter]
        # Compare A with 4  #  never true since [wFlashScreenLongCounter] starts at 3
        self.C = 4
        # Jump to z, .delayFrames
        # Compare A with 3
        self.C = 2
        # Jump to z, .delayFrames
        # Compare A with 2  #  nothing is done with this
        self.C = 1
        # .delayFrames

        # Jump to DelayFrames
        # 

        # LABEL: AnimationFlashScreen
        # 	ldh a, [rBGP]

        # Stack operation: push af  #  save initial palette
        self.A = %00011011  #  0, 1, 2, 3 (inverted colors)
        # 	ldh [rBGP], a

        self.C = 2
        # self.DelayFrames()
        self.A = 0  #  white out background
        # 	ldh [rBGP], a

        self.C = 2
        # self.DelayFrames()
        # Stack operation: pop af
        # 	ldh [rBGP], a ; restore initial palette

        return
        # 

        # LABEL: AnimationDarkScreenPalette
        # ; Changes the screen's palette to a dark palette.

        # 	lb bc, $6f, $6f

        # Jump to SetAnimationBGPalette
        # 

        # LABEL: AnimationDarkenMonPalette
        # ; Darkens the mon sprite's palette.

        # 	lb bc, $f9, $f4

        # Jump to SetAnimationBGPalette
        # 

        # LABEL: AnimationUnusedPalette1
        # 	lb bc, $fe, $f8

        # Jump to SetAnimationBGPalette
        # 

        # LABEL: AnimationUnusedPalette2
        # 	lb bc, $ff, $ff

        # Jump to SetAnimationBGPalette
        # 

        # LABEL: AnimationResetScreenPalette
        # ; Restores the screen's palette to the normal palette.

        # 	lb bc, $e4, $e4

        # Jump to SetAnimationBGPalette
        # 

        # LABEL: AnimationUnusedPalette3
        # 	lb bc, $00, $00

        # Jump to SetAnimationBGPalette
        # 

        # LABEL: AnimationLightScreenPalette
        # ; Changes the screen to use a palette with light colors.

        # 	lb bc, $90, $90

        # Jump to SetAnimationBGPalette
        # 

        # LABEL: AnimationUnusedPalette4
        # 	lb bc, $40, $40

        # 

        # LABEL: SetAnimationBGPalette
        self.A = [wOnSGB]
        self.A = self.A & self.A
        self.A = self.B
        # Jump to z, .next
        self.A = self.C
        # .next

        # 	ldh [rBGP], a

        return
        # 

        self.B = 0x5
        # 

        # LABEL: AnimationShakeScreenVertically
        # 	predef_jump PredefShakeScreenVertically

        # 

        # LABEL: AnimationShakeScreen
        # ; Shakes the screen for a while. Used in Earthquake/Fissure/etc. animations.

        self.B = 0x8
        # 

        # LABEL: AnimationShakeScreenHorizontallyFast
        # 	predef_jump PredefShakeScreenHorizontally

        # 

        # LABEL: AnimationWaterDropletsEverywhere
        # ; Draws water droplets all over the screen and makes them

        # ; scroll. It's hard to describe, but it's the main animation

        # ; in Surf/Mist/Toxic.

        self.A = 0
        # 	ld [wWhichBattleAnimTileset], a

        # self.LoadMoveAnimationTiles()
        self.D = 32
        self.A = -16
        # 	ld [wBaseCoordX], a

        self.A = 0x71
        # 	ld [wDropletTile], a

        # .loop

        self.A = 16
        # 	ld [wBaseCoordY], a

        self.A = 0
        # 	ld [wUnusedWaterDropletsByte], a

        # self._AnimationWaterDroplets()
        self.A = 24
        # 	ld [wBaseCoordY], a

        self.A = 32
        # 	ld [wUnusedWaterDropletsByte], a

        # self._AnimationWaterDroplets()
        self.D = (self.D - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: _AnimationWaterDroplets
        self.HL = wShadowOAM
        # .loop

        self.A = [wBaseCoordY]
        # 	ld [hli], a ; Y

        self.A = [wBaseCoordX]
        # 	add 27

        # 	ld [wBaseCoordX], a

        # 	ld [hli], a ; X

        self.A = [wDropletTile]
        # 	ld [hli], a ; tile

        self.A = 0
        # 	ld [hli], a ; attribute

        self.A = [wBaseCoordX]
        # Compare A with 144
        # Jump to c, .loop
        self.A = (self.A - 168) & 0xFF
        # 	ld [wBaseCoordX], a

        self.A = [wBaseCoordY]
        # 	add 16

        # 	ld [wBaseCoordY], a

        # Compare A with 112
        # Jump to c, .loop
        # self.AnimationCleanOAM()
        # Jump to DelayFrame
        # 

        # LABEL: AnimationSlideMonUp
        # ; Slides the mon's sprite upwards.

        self.C = 7
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # 	hlcoord 1, 6

        # 	decoord 1, 5

        self.A = 0x30
        # Jump to z, .next
        # 	hlcoord 12, 1

        # 	decoord 12, 0

        self.A = 0xff
        # .next

        # 	ld [wSlideMonUpBottomRowLeftTile], a

        # Jump to _AnimationSlideMonUp
        # 

        # LABEL: AnimationSlideMonDown
        # ; Slides the mon's sprite down out of the screen.

        self.A = 0  #  TILEMAP_MON_PIC
        # self.GetTileIDList()
        # .loop

        # self.GetMonSpriteTileMapPointerFromRowCount()
        # Stack operation: push bc
        # Stack operation: push de
        # self.CopyPicTiles()
        # self.Delay3()
        # self.AnimationHideMonPic()
        # Stack operation: pop de
        # Stack operation: pop bc
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: AnimationSlideMonOff
        # ; Slides the mon's sprite off the screen horizontally.

        self.E = 8
        self.A = 3
        # 	ld [wSlideMonDelay], a

        # Jump to _AnimationSlideMonOff
        # 

        # LABEL: AnimationSlideEnemyMonOff
        # ; Slides the enemy mon off the screen horizontally.

        self.HL = AnimationSlideMonOff
        # Jump to CallWithTurnFlipped
        # 

        # LABEL: _AnimationSlideMonUp
        # Stack operation: push de
        # Stack operation: push hl
        # Stack operation: push bc
        # 

        # ; In each iteration, slide up all rows but the top one (which is overwritten).

        self.B = 6
        # .slideLoop

        # Stack operation: push bc
        # Stack operation: push de
        # Stack operation: push hl
        self.BC = 7
        # self.CopyData()
        # ; Note that de and hl are popped in the same order they are pushed, swapping

        # ; their values. When CopyData is called, hl points to a tile 1 row below

        # ; the one de points to. To maintain this relationship, after swapping, we add 2

        # ; rows to hl so that it is 1 row below again.

        # Stack operation: pop de
        # Stack operation: pop hl
        self.BC = SCREEN_WIDTH * 2
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop bc
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .slideLoop
        # 

        # ; Fill in the bottom row of the mon pic with the next row's tile IDs.

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # 	hlcoord 1, 11

        # Jump to z, .next
        # 	hlcoord 12, 6

        # .next

        self.A = [wSlideMonUpBottomRowLeftTile]
        self.A = (self.A + 1) & 0xFF
        # 	ld [wSlideMonUpBottomRowLeftTile], a

        self.C = 7
        # .fillBottomRowLoop

        # 	ld [hli], a

        # 	add 7

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .fillBottomRowLoop
        # 

        self.C = 2
        # self.DelayFrames()
        # Stack operation: pop bc
        # Stack operation: pop hl
        # Stack operation: pop de
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, _AnimationSlideMonUp
        return
        # 

        # LABEL: ShakeEnemyHUD_WritePlayerMonPicOAM
        # ; Writes the OAM entries for a copy of the player mon's pic in OAM.

        # ; The top 5 rows are reproduced in OAM, although only 2 are actually needed.

        self.A = 0x10
        # 	ld [wBaseCoordX], a

        self.A = 0x30
        # 	ld [wBaseCoordY], a

        self.HL = wShadowOAM
        self.D = 0
        self.C = 7
        # .loop

        self.A = [wBaseCoordY]
        self.E = self.A
        self.B = 5
        # .innerLoop

        # self.BattleAnimWriteOAMEntry()
        self.D = (self.D + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .innerLoop
        self.C = (self.C - 1) & 0xFF
        # 	ret z

        self.D = (self.D + 1) & 0xFF
        self.D = (self.D + 1) & 0xFF
        self.A = [wBaseCoordX]
        # 	add 8

        # 	ld [wBaseCoordX], a

        # Jump to .loop
        # 

        # LABEL: BattleAnimWriteOAMEntry
        # ; Y coordinate = e (increased by 8 each call, before the write to OAM)

        # ; X coordinate = [wBaseCoordX]

        # ; tile = d

        # ; attributes = 0

        self.A = self.E
        # 	add 8

        self.E = self.A
        # 	ld [hli], a

        self.A = [wBaseCoordX]
        # 	ld [hli], a

        self.A = self.D
        # 	ld [hli], a

        self.A = 0
        # 	ld [hli], a

        return
        # 

        # LABEL: AdjustOAMBlockXPos
        self.L = self.E
        self.H = self.D
        # 

        # LABEL: AdjustOAMBlockXPos2
        self.DE = 4
        # .loop

        self.A = [wCoordAdjustmentAmount]
        self.B = self.A
        self.A = [hl]
        # 	add b

        # Compare A with 168
        # Jump to c, .skipPuttingEntryOffScreen
        # ; put off-screen if X >= 168

        self.HL = (self.HL - 1) & 0xFF
        self.A = 160
        # 	ld [hli], a

        # .skipPuttingEntryOffScreen

        # 	ld [hl], a

        self.HL = (self.HL + DE) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: AdjustOAMBlockYPos
        self.L = self.E
        self.H = self.D
        # 

        # LABEL: AdjustOAMBlockYPos2
        self.DE = 4
        # .loop

        self.A = [wCoordAdjustmentAmount]
        self.B = self.A
        self.A = [hl]
        # 	add b

        # Compare A with 112
        # Jump to c, .skipSettingPreviousEntrysAttribute
        self.HL = (self.HL - 1) & 0xFF
        self.A = 160  #  bug, sets previous OAM entry's attribute
        # 	ld [hli], a

        # .skipSettingPreviousEntrysAttribute

        # 	ld [hl], a

        self.HL = (self.HL + DE) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: AnimationBlinkEnemyMon
        # ; Make the enemy mon's sprite blink on and off for a second or two

        self.HL = AnimationBlinkMon
        # Jump to CallWithTurnFlipped
        # 

        # LABEL: AnimationBlinkMon
        # ; Make the mon's sprite blink on and off for a second or two.

        # Stack operation: push af
        self.C = 6
        # .loop

        # Stack operation: push bc
        # self.AnimationHideMonPic()
        self.C = 5
        # self.DelayFrames()
        # self.AnimationShowMonPic()
        self.C = 5
        # self.DelayFrames()
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        # Stack operation: pop af
        return
        # 

        # LABEL: AnimationFlashMonPic
        # ; Flashes the mon's sprite on and off

        self.A = [wBattleMonSpecies]
        # 	ld [wChangeMonPicPlayerTurnSpecies], a

        self.A = [wEnemyMonSpecies]
        # 	ld [wChangeMonPicEnemyTurnSpecies], a

        # Jump to ChangeMonPic
        # 

        # LABEL: AnimationFlashEnemyMonPic
        # ; Flashes the enemy mon's sprite on and off

        self.HL = AnimationFlashMonPic
        # Jump to CallWithTurnFlipped
        # 

        # LABEL: AnimationShowMonPic
        self.A = 0  #  TILEMAP_MON_PIC
        # self.GetTileIDList()
        # self.GetMonSpriteTileMapPointerFromRowCount()
        # self.CopyPicTiles()
        # Jump to Delay3
        # 

        # LABEL: AnimationShowEnemyMonPic
        # ; Shows the enemy mon's front sprite. Used in animations like Seismic Toss

        # ; to make the mon's sprite reappear after disappears offscreen.

        self.HL = AnimationShowMonPic
        # Jump to CallWithTurnFlipped
        # 

        # LABEL: AnimationShakeBackAndForth
        # ; Shakes the mon's sprite back and forth rapidly. This is used in Double Team.

        # ; The mon's sprite disappears after this animation.

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # 	hlcoord 0, 5

        # 	decoord 2, 5

        # Jump to z, .next
        # 	hlcoord 11, 0

        # 	decoord 13, 0

        # 

        # .next

        self.A = 0  #  TILEMAP_MON_PIC
        self.C = 0x10
        # .loop

        # Stack operation: push af
        # Stack operation: push bc
        # Stack operation: push de
        # Stack operation: push hl
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push af
        # Stack operation: push hl
        # Stack operation: push hl
        # self.GetTileIDList()
        # Stack operation: pop hl
        # self.CopyPicTiles()
        # self.Delay3()
        # Stack operation: pop hl
        # 	lb bc, 7, 9

        # self.ClearScreenArea()
        # Stack operation: pop af
        # self.GetTileIDList()
        # Stack operation: pop hl
        # self.CopyPicTiles()
        # self.Delay3()
        # Stack operation: pop hl
        # 	lb bc, 7, 9

        # self.ClearScreenArea()
        # Stack operation: pop hl
        # Stack operation: pop de
        # Stack operation: pop bc
        # Stack operation: pop af
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: AnimationMoveMonHorizontally
        # ; Shifts the mon's sprite horizontally to a fixed location. Used by lots of

        # ; animations like Tackle/Body Slam.

        # self.AnimationHideMonPic()
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # 	hlcoord 2, 5

        # Jump to z, .next
        # 	hlcoord 11, 0

        # .next

        self.A = 0  #  TILEMAP_MON_PIC
        # Stack operation: push hl
        # self.GetTileIDList()
        # Stack operation: pop hl
        # self.CopyPicTiles()
        self.C = 3
        # Jump to DelayFrames
        # 

        # LABEL: AnimationResetMonPosition
        # ; Resets the mon's sprites to be located at the normal coordinates.

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.A = 5 * SCREEN_WIDTH + 2
        # Jump to z, .next
        self.A = 11
        # .next

        # self.ClearMonPicFromTileMap()
        # Jump to AnimationShowMonPic
        # 

        # LABEL: AnimationSpiralBallsInward
        # ; Creates an effect that looks like energy balls spiralling into the

        # ; player mon's sprite.  Used in Focus Energy, for example.

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .playerTurn
        self.A = -40
        # 	ld [wSpiralBallsBaseY], a

        self.A = 80
        # 	ld [wSpiralBallsBaseX], a

        # Jump to .next
        # .playerTurn

        self.A = 0
        # 	ld [wSpiralBallsBaseY], a

        # 	ld [wSpiralBallsBaseX], a

        # .next

        self.D = 0x7a  #  ball tile
        self.C = 3  #  number of balls
        self.A = 0
        # self.InitMultipleObjectsOAM()
        self.HL = SpiralBallAnimationCoordinates
        # .loop

        # Stack operation: push hl
        self.C = 3
        self.DE = wShadowOAM
        # .innerLoop

        self.A = [hl]
        # Compare A with $ff
        # Jump to z, .done
        self.A = [wSpiralBallsBaseY]
        # 	add [hl]

        # 	ld [de], a ; Y

        self.DE = (self.DE + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.A = [wSpiralBallsBaseX]
        # 	add [hl]

        # 	ld [de], a ; X

        self.HL = (self.HL + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .innerLoop
        self.C = 5
        # self.DelayFrames()
        # Stack operation: pop hl
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .loop
        # .done

        # Stack operation: pop hl
        # self.AnimationCleanOAM()
        # Jump to AnimationFlashScreen
        # 

        # LABEL: SpiralBallAnimationCoordinates
        # ; y, x pairs

        # ; This is the sequence of screen coordinates that the spiralling

        # ; balls are positioned at.

        # 	db $38, $28

        # 	db $40, $18

        # 	db $50, $10

        # 	db $60, $18

        # 	db $68, $28

        # 	db $60, $38

        # 	db $50, $40

        # 	db $40, $38

        # 	db $40, $28

        # 	db $46, $1E

        # 	db $50, $18

        # 	db $5B, $1E

        # 	db $60, $28

        # 	db $5B, $32

        # 	db $50, $38

        # 	db $46, $32

        # 	db $48, $28

        # 	db $50, $20

        # 	db $58, $28

        # 	db $50, $30

        # 	db $50, $28

        # 	db -1 ; end

        # 

        # LABEL: AnimationSquishMonPic
        # ; Squishes the mon's sprite horizontally making it

        # ; disappear. Used by Teleport/Sky Attack animations.

        self.C = 4
        # .loop

        # Stack operation: push bc
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .playerTurn
        # 	hlcoord 16, 0

        # 	decoord 14, 0

        # Jump to .next
        # .playerTurn

        # 	hlcoord 5, 5

        # 	decoord 3, 5

        # .next

        # Stack operation: push de
        self.A = 0  #  left
        # 	ld [wSquishMonCurrentDirection], a

        # self._AnimationSquishMonPic()
        # Stack operation: pop hl
        self.A = 1  #  right
        # 	ld [wSquishMonCurrentDirection], a

        # self._AnimationSquishMonPic()
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        # self.AnimationHideMonPic()
        self.C = 2
        # Jump to DelayFrame
        # 

        # LABEL: _AnimationSquishMonPic
        self.C = 7
        # .loop

        # Stack operation: push bc
        # Stack operation: push hl
        self.C = 3
        self.A = [wSquishMonCurrentDirection]
        # Compare A with 0
        # Jump to nz, .right
        # self.AnimCopyRowLeft()
        self.HL = (self.HL - 1) & 0xFF
        # Jump to .next
        # .right

        # self.AnimCopyRowRight()
        self.HL = (self.HL + 1) & 0xFF
        # .next

        # 	ld [hl], " "

        # Stack operation: pop hl
        self.DE = 0xSCREEN_WIDT
        self.HL = (self.HL + DE) & 0xFF
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        # Jump to Delay3
        # 

        # LABEL: AnimationShootBallsUpward
        # ; Shoots one pillar of "energy" balls upwards. Used in Teleport/Sky Attack

        # ; animations.

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .playerTurn
        # 	lb bc, 0, 16 * 8

        # Jump to .next
        # .playerTurn

        # 	lb bc, 6 * 8, 5 * 8

        # .next

        self.A = self.B
        # 	ld [wBaseCoordY], a

        self.A = self.C
        # 	ld [wBaseCoordX], a

        # 	lb bc, 5, 1

        # self._AnimationShootBallsUpward()
        # Jump to AnimationCleanOAM
        # 

        # LABEL: _AnimationShootBallsUpward
        # Stack operation: push bc
        self.A = 0
        # 	ld [wWhichBattleAnimTileset], a

        # self.LoadMoveAnimationTiles()
        # Stack operation: pop bc
        self.D = 0x7a  #  ball tile
        self.HL = wShadowOAM
        # Stack operation: push bc
        self.A = [wBaseCoordY]
        self.E = self.A
        # .initOAMLoop

        # self.BattleAnimWriteOAMEntry()
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .initOAMLoop
        # self.DelayFrame()
        # Stack operation: pop bc
        self.A = self.B
        # 	ld [wNumShootingBalls], a

        # .loop

        # Stack operation: push bc
        self.HL = wShadowOAM
        # .innerLoop

        self.A = [wBaseCoordY]
        # 	add 8

        self.E = self.A
        self.A = [hl]
        # Compare A with e  #  has the ball reached the top?
        # Jump to z, .reachedTop
        # 	add -4 ; ball hasn't reached the top. move it up 4 pixels

        # 	ld [hl], a

        # Jump to .next
        # .reachedTop

        # ; remove the ball once it has reached the top

        # 	ld [hl], 0 ; put it off-screen

        self.A = [wNumShootingBalls]
        self.A = (self.A - 1) & 0xFF
        # 	ld [wNumShootingBalls], a

        # .next

        self.DE = 4
        self.HL = (self.HL + DE) & 0xFF  #  next OAM entry
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .innerLoop
        # self.DelayFrames()
        # Stack operation: pop bc
        self.A = [wNumShootingBalls]
        self.A = self.A & self.A
        # Jump to nz, .loop
        return
        # 

        # LABEL: AnimationShootManyBallsUpward
        # ; Shoots several pillars of "energy" balls upward.

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.HL = UpwardBallsAnimXCoordinatesPlayerTurn
        self.A = 0x50  #  y coordinate for "energy" ball pillar
        # Jump to z, .player
        self.HL = UpwardBallsAnimXCoordinatesEnemyTurn
        self.A = 0x28  #  y coordinate for "energy" ball pillar
        # .player

        # 	ld [wSavedY], a

        # .loop

        self.A = [wSavedY]
        # 	ld [wBaseCoordY], a

        self.A = [hli]
        # Compare A with $ff
        # Jump to z, AnimationCleanOAM
        # 	ld [wBaseCoordX], a

        # 	lb bc, 4, 1

        # Stack operation: push hl
        # self._AnimationShootBallsUpward()
        # Stack operation: pop hl
        # Jump to .loop
        # 

        # LABEL: UpwardBallsAnimXCoordinatesPlayerTurn
        # ; List of x coordinates for each pillar of "energy" balls in the

        # ; AnimationShootManyBallsUpward animation. It's unused in the game.

        # 	db $10, $40, $28, $18, $38, $30

        # 	db -1 ; end

        # 

        # LABEL: UpwardBallsAnimXCoordinatesEnemyTurn
        # ; List of x coordinates for each pillar of "energy" balls in the

        # ; AnimationShootManyBallsUpward animation. It's unused in the game.

        # 	db $60, $90, $78, $68, $88, $80

        # 	db -1 ; end

        # 

        # LABEL: AnimationMinimizeMon
        # ; Changes the mon's sprite to a mini black sprite. Used by the

        # ; Minimize animation.

        self.HL = wTempPic
        # Stack operation: push hl
        self.A = 0
        self.BC = 7 * 7 * $10
        # self.FillMemory()
        # Stack operation: pop hl
        self.DE = 7 * 3 * $10 + 4 * $10 + 4
        self.HL = (self.HL + DE) & 0xFF
        self.DE = MinimizedMonSprite
        self.C = MinimizedMonSpriteEnd - MinimizedMonSprite
        # .loop

        self.A = [de]
        # 	ld [hli], a

        # 	ld [hli], a

        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        # self.CopyTempPicToMonPic()
        # self.Delay3()
        # Jump to AnimationShowMonPic
        # 

        # LABEL: MinimizedMonSprite
        # ; 8x5 partial tile graphic

        # Stack operation: pusho b.X  #  . = 0, X = 1
        # 	db %...XX...

        # 	db %..XXXX..

        # 	db %.XXXXXX.

        # 	db %..XXXX..

        # 	db %..X..X..

        # Stack operation: popo
        # LABEL: MinimizedMonSpriteEnd
        # 

        # LABEL: AnimationSlideMonDownAndHide
        # ; Slides the mon's sprite down and disappears. Used in Acid Armor.

        self.A = TILEMAP_SLIDE_DOWN_MON_PIC_7X5
        self.C = 2
        # .loop

        # Stack operation: push bc
        # Stack operation: push af
        # self.AnimationHideMonPic()
        # Stack operation: pop af
        # Stack operation: push af
        # self.GetTileIDList()
        # self.GetMonSpriteTileMapPointerFromRowCount()
        # self.CopyPicTiles()
        self.C = 8
        # self.DelayFrames()
        # Stack operation: pop af
        self.A = (self.A + 1) & 0xFF
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        # self.AnimationHideMonPic()
        self.HL = wTempPic
        self.BC = 7 * 7 tiles
        self.A = 0
        # self.FillMemory()
        # Jump to CopyTempPicToMonPic
        # 

        # LABEL: _AnimationSlideMonOff
        # ; Slides the mon's sprite off the screen horizontally by e tiles and waits

        # ; [wSlideMonDelay] V-blanks each time the pic is slid by one tile.

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .playerTurn
        # 	hlcoord 12, 0

        # Jump to .next
        # .playerTurn

        # 	hlcoord 0, 5

        # .next

        self.D = 8  #  d's value is unused
        # .slideLoop ; iterates once for each time the pic slides by one tile

        # Stack operation: push hl
        self.B = 7
        # .rowLoop ; iterates once for each row

        self.C = 8
        # .tileLoop ; iterates once for each tile in the row

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .playerTurn2
        # self..EnemyNextTile()
        # Jump to .next2
        # .playerTurn2

        # self..PlayerNextTile()
        # .next2

        # 	ld [hli], a

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .tileLoop
        # Stack operation: push de
        self.DE = SCREEN_WIDTH - 8
        self.HL = (self.HL + DE) & 0xFF
        # Stack operation: pop de
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .rowLoop
        self.A = [wSlideMonDelay]
        self.C = self.A
        # self.DelayFrames()
        # Stack operation: pop hl
        self.D = (self.D - 1) & 0xFF
        self.E = (self.E - 1) & 0xFF
        # Jump to nz, .slideLoop
        return
        # 

        # ; Since mon pic tile numbers go from top to bottom, left to right in order,

        # ; adding the height of the mon pic in tiles to a tile number gives the tile

        # ; number of the tile one column to the right (and thus subtracting the height

        # ; gives the reverse). If the next tile would be past the edge of the pic, the 2

        # ; functions below catch it by checking if the tile number is within the valid

        # ; range and if not, replacing it with a blank tile.

        # 

        # .PlayerNextTile

        self.A = [hl]
        # 	add 7

        # ; This is a bug. The lower right corner tile of the mon back pic is blanked

        # ; while the mon is sliding off the screen. It should compare with the max tile

        # ; plus one instead.

        # Compare A with $61
        # 	ret c

        self.A = " "
        return
        # 

        # .EnemyNextTile

        self.A = [hl]
        self.A = (self.A - 7) & 0xFF
        # ; This has the same problem as above, but it has no visible effect because

        # ; the lower right tile is in the first column to slide off the screen.

        # Compare A with $30
        # 	ret c

        self.A = " "
        return
        # 

        # LABEL: AnimationSlideMonHalfOff
        # ; Slides the mon's sprite halfway off the screen. It's used in Softboiled.

        self.E = 4
        self.A = 4
        # 	ld [wSlideMonDelay], a

        # self._AnimationSlideMonOff()
        # Jump to Delay3
        # 

        # LABEL: CopyTempPicToMonPic
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.HL = vBackPic  #  player turn
        # Jump to z, .next
        self.HL = vFrontPic  #  enemy turn
        # .next

        self.DE = wTempPic
        self.BC = 7 * 7
        # Jump to CopyVideoData
        # 

        # LABEL: AnimationWavyScreen
        # ; used in Psywave/Psychic etc.

        self.HL = vBGMap0
        # self.BattleAnimCopyTileMapToVRAM()
        # self.Delay3()
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        self.A = SCREEN_HEIGHT_PX
        # 	ldh [hWY], a

        self.D = 0x80  #  terminator
        self.E = SCREEN_HEIGHT_PX - 1
        self.C = 0xff
        self.HL = WavyScreenLineOffsets
        # .loop

        # Stack operation: push hl
        # .innerLoop

        # self.WavyScreen_SetSCX()
        # 	ldh a, [rLY]

        # Compare A with e  #  is it the last visible line in the frame?
        # Jump to nz, .innerLoop  #  keep going if not
        # Stack operation: pop hl
        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]
        # Compare A with d  #  have we reached the end?
        # Jump to nz, .next
        self.HL = WavyScreenLineOffsets  #  go back to the beginning if so
        # .next

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        self.A = 0
        # 	ldh [hWY], a

        # self.SaveScreenTilesToBuffer2()
        # self.ClearScreen()
        self.A = 1
        # 	ldh [hAutoBGTransferEnabled], a

        # self.Delay3()
        # self.LoadScreenTilesFromBuffer2()
        self.HL = vBGMap1
        # self.BattleAnimCopyTileMapToVRAM()
        return
        # 

        # LABEL: WavyScreen_SetSCX
        # 	ldh a, [rSTAT]

        self.A = self.A & $3  #  is it H-blank?
        # Jump to nz, WavyScreen_SetSCX  #  wait until it's H-blank
        self.A = [hl]
        # 	ldh [rSCX], a

        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]
        # Compare A with d  #  have we reached the end?
        # 	ret nz

        self.HL = WavyScreenLineOffsets  #  go back to the beginning if so
        return
        # 

        # LABEL: WavyScreenLineOffsets
        # ; Sequence of horizontal line pixel offsets for the wavy screen animation.

        # ; This sequence vaguely resembles a sine wave.

        # 	db 0, 0, 0, 0, 0,  1,  1,  1,  2,  2,  2,  2,  2,  1,  1,  1

        # 	db 0, 0, 0, 0, 0, -1, -1, -1, -2, -2, -2, -2, -2, -1, -1, -1

        # 	db $80 ; terminator

        # 

        # LABEL: AnimationSubstitute
        # ; Changes the pokemon's sprite to the mini sprite

        self.HL = wTempPic
        self.A = 0
        self.BC = 7 * 7 tiles
        # self.FillMemory()
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .playerTurn
        self.HL = MonsterSprite tile 0  #  facing down sprite
        self.DE = wTempPic + $120
        # self.CopyMonsterSpriteData()
        self.HL = MonsterSprite tile 1
        self.DE = wTempPic + $120 + $70
        # self.CopyMonsterSpriteData()
        self.HL = MonsterSprite tile 2
        self.DE = wTempPic + $120 + $10
        # self.CopyMonsterSpriteData()
        self.HL = MonsterSprite tile 3
        self.DE = wTempPic + $120 + $10 + $70
        # self.CopyMonsterSpriteData()
        # Jump to .next
        # .playerTurn

        self.HL = MonsterSprite tile 4  #  facing up sprite
        self.DE = wTempPic + $120 + $70
        # self.CopyMonsterSpriteData()
        self.HL = MonsterSprite tile 5
        self.DE = wTempPic + $120 + $e0
        # self.CopyMonsterSpriteData()
        self.HL = MonsterSprite tile 6
        self.DE = wTempPic + $120 + $80
        # self.CopyMonsterSpriteData()
        self.HL = MonsterSprite tile 7
        self.DE = wTempPic + $120 + $f0
        # self.CopyMonsterSpriteData()
        # .next

        # self.CopyTempPicToMonPic()
        # Jump to AnimationShowMonPic
        # 

        # LABEL: CopyMonsterSpriteData
        self.BC = 1 tiles
        self.A = BANK(MonsterSprite)
        # Jump to FarCopyData2
        # 

        # LABEL: HideSubstituteShowMonAnim
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.HL = wPlayerMonMinimized
        self.A = [wPlayerBattleStatus2]
        # Jump to z, .next1
        self.HL = wEnemyMonMinimized
        self.A = [wEnemyBattleStatus2]
        # .next1

        # Stack operation: push hl
        # ; if the substitute broke, slide it down, else slide it offscreen horizontally

        # 	bit HAS_SUBSTITUTE_UP, a

        # Jump to nz, .substituteStillUp
        # self.AnimationSlideMonDown()
        # Jump to .next2
        # .substituteStillUp

        # self.AnimationSlideMonOff()
        # .next2

        # Stack operation: pop hl
        self.A = [hl]
        self.A = self.A & self.A
        # Jump to nz, AnimationMinimizeMon
        # self.AnimationFlashMonPic()
        # Jump to AnimationShowMonPic
        # 

        # LABEL: ReshowSubstituteAnim
        # self.AnimationSlideMonOff()
        # self.AnimationSubstitute()
        # Jump to AnimationShowMonPic
        # 

        # LABEL: AnimationBoundUpAndDown
        # ; Bounces the mon's sprite up and down several times. It is used

        # ; by Splash's animation.

        self.C = 5
        # .loop

        # Stack operation: push bc
        # self.AnimationSlideMonDown()
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        # Jump to AnimationShowMonPic
        # 

        # LABEL: AnimationTransformMon
        # ; Redraws this mon's sprite as the back/front sprite of the opposing mon.

        # ; Used in Transform.

        self.A = [wEnemyMonSpecies]
        # 	ld [wChangeMonPicPlayerTurnSpecies], a

        self.A = [wBattleMonSpecies]
        # 	ld [wChangeMonPicEnemyTurnSpecies], a

        # 

        # LABEL: ChangeMonPic
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .playerTurn
        self.A = [wChangeMonPicEnemyTurnSpecies]
        # 	ld [wCurPartySpecies], a

        # 	ld [wCurSpecies], a

        self.A = 0
        # 	ld [wSpriteFlipped], a

        # self.GetMonHeader()
        # 	hlcoord 12, 0

        # self.LoadFrontSpriteByMonIndex()
        # Jump to .done
        # .playerTurn

        self.A = [wBattleMonSpecies2]
        # Stack operation: push af
        self.A = [wChangeMonPicPlayerTurnSpecies]
        # 	ld [wBattleMonSpecies2], a

        # 	ld [wCurSpecies], a

        # self.GetMonHeader()
        # 	predef LoadMonBackPic

        self.A = 0  #  TILEMAP_MON_PIC
        # self.GetTileIDList()
        # self.GetMonSpriteTileMapPointerFromRowCount()
        # self.CopyPicTiles()
        # Stack operation: pop af
        # 	ld [wBattleMonSpecies2], a

        # .done

        self.B = SET_PAL_BATTLE
        # Jump to RunPaletteCommand
        # 

        # LABEL: AnimationHideEnemyMonPic
        # ; Hides the enemy mon's sprite

        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        self.HL = AnimationHideMonPic
        # self.CallWithTurnFlipped()
        self.A = 0x1
        # 	ldh [hAutoBGTransferEnabled], a

        # Jump to Delay3
        # 

        # LABEL: InitMultipleObjectsOAM
        # ; Writes c OAM entries with tile d.

        # ; Sets their Y coordinates to sequential multiples of 8, starting from 0.

        # ; Sets their X coordinates to 0.

        # ; Loads animation tileset a.

        # Stack operation: push bc
        # Stack operation: push de
        # 	ld [wWhichBattleAnimTileset], a

        # self.LoadMoveAnimationTiles()
        # Stack operation: pop de
        # Stack operation: pop bc
        self.A = 0
        self.E = self.A
        # 	ld [wBaseCoordX], a

        self.HL = wShadowOAM
        # .loop

        # self.BattleAnimWriteOAMEntry()
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: AnimationHideMonPic
        # ; Hides the mon's sprite.

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .playerTurn
        self.A = 12
        # Jump to ClearMonPicFromTileMap
        # .playerTurn

        self.A = 5 * SCREEN_WIDTH + 1
        # 

        # LABEL: ClearMonPicFromTileMap
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        self.E = self.A
        self.D = 0
        # 	hlcoord 0, 0

        self.HL = (self.HL + DE) & 0xFF
        # 	lb bc, 7, 7

        # self.ClearScreenArea()
        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        return
        # 

        # ; puts the tile map destination address of a mon sprite in hl, given the row count in b

        # ; The usual row count is 7, but it may be smaller when sliding a mon sprite in/out,

        # ; in order to show only a portion of the mon sprite.

        # LABEL: GetMonSpriteTileMapPointerFromRowCount
        # Stack operation: push de
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to nz, .enemyTurn
        self.A = 5 * SCREEN_WIDTH + 1
        # Jump to .next
        # .enemyTurn

        self.A = 12
        # .next

        # 	hlcoord 0, 0

        self.E = self.A
        self.D = 0
        self.HL = (self.HL + DE) & 0xFF
        self.A = 7
        self.A = (self.A - self.B) & 0xFF
        self.A = self.A & self.A
        # Jump to z, .done
        self.DE = 0xSCREEN_WIDT
        # .loop

        self.HL = (self.HL + DE) & 0xFF
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .loop
        # .done

        # Stack operation: pop de
        return
        # 

        # ; Input:

        # ; a = tile ID list index

        # ; Output:

        # ; de = tile ID list pointer

        # ; b = number of rows

        # ; c = number of columns

        # LABEL: GetTileIDList
        self.HL = TileIDListPointerTable
        self.E = self.A
        self.D = 0
        self.HL = (self.HL + DE) & 0xFF
        self.HL = (self.HL + DE) & 0xFF
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]
        self.E = self.A
        self.A = [hli]
        self.D = self.A
        self.A = [hli]
        self.B = self.A
        self.A = self.A & $F
        self.C = self.A
        self.A = self.B
        # 	swap a

        self.A = self.A & $F
        self.B = self.A
        return
        # 

        # LABEL: AnimCopyRowLeft
        # ; copy a row of c tiles 1 tile left

        self.A = [hld]
        # 	ld [hli], a

        self.HL = (self.HL + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, AnimCopyRowLeft
        return
        # 

        # LABEL: AnimCopyRowRight
        # ; copy a row of c tiles 1 tile right

        self.A = [hli]
        # 	ld [hld], a

        self.HL = (self.HL - 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, AnimCopyRowRight
        return
        # 

        # ; only used by the unreferenced PlayIntroMoveSound

        # LABEL: GetIntroMoveSound
        self.A = self.B
        # self.GetMoveSound()
        self.B = self.A
        return
        # 

        # LABEL: GetMoveSound
        self.HL = MoveSoundTable
        self.E = self.A
        self.D = 0
        self.HL = (self.HL + DE) & 0xFF
        self.HL = (self.HL + DE) & 0xFF
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]
        self.B = self.A
        # self.IsCryMove()
        # Jump to nc, .NotCryMove
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to nz, .next
        self.A = [wBattleMonSpecies]  #  get number of current monster
        # Jump to .Continue
        # .next

        self.A = [wEnemyMonSpecies]
        # .Continue

        # Stack operation: push hl
        # self.GetCryData()
        self.B = self.A
        # Stack operation: pop hl
        self.A = [wFrequencyModifier]
        # 	add [hl]

        # 	ld [wFrequencyModifier], a

        self.HL = (self.HL + 1) & 0xFF
        self.A = [wTempoModifier]
        # 	add [hl]

        # 	ld [wTempoModifier], a

        # Jump to .done
        # .NotCryMove

        self.A = [hli]
        # 	ld [wFrequencyModifier], a

        self.A = [hli]
        # 	ld [wTempoModifier], a

        # .done

        self.A = self.B
        return
        # 

        # LABEL: IsCryMove
        # ; set carry if the move animation involves playing a monster cry

        self.A = [wAnimationID]
        # Compare A with GROWL
        # Jump to z, .CryMove
        # Compare A with ROAR
        # Jump to z, .CryMove
        self.A = self.A & self.A  #  clear carry
        return
        # .CryMove

        # 	scf

        return
        # 

        # INCLUDE "data/moves/sfx.asm"

        # 

        # LABEL: CopyPicTiles
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.A = 0x31  #  base tile ID of player mon sprite
        # Jump to z, .next
        # ; enemy turn

        self.A = 0  #  base tile ID of enemy mon sprite
        # .next

        # 	ldh [hBaseTileID], a

        # Jump to CopyTileIDs_NoBGTransfer
        # 

        # ; copy the tiles used when a mon is being sent out of or into a pokeball

        # LABEL: CopyDownscaledMonTiles
        # self.GetPredefRegisters()
        self.A = [wDownscaledMonSize]
        self.A = self.A & self.A
        # Jump to nz, .smallerSize
        self.DE = DownscaledMonTiles_5x5
        # Jump to CopyTileIDs_NoBGTransfer
        # .smallerSize

        self.DE = DownscaledMonTiles_3x3
        # ; fall through

        # 

        # LABEL: CopyTileIDs_NoBGTransfer
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # ; fall through

        # 

        # ; b = number of rows

        # ; c = number of columns

        # LABEL: CopyTileIDs
        # Stack operation: push hl
        # .rowLoop

        # Stack operation: push bc
        # Stack operation: push hl
        # 	ldh a, [hBaseTileID]

        self.B = self.A
        # .columnLoop

        self.A = [de]
        # 	add b

        self.DE = (self.DE + 1) & 0xFF
        # 	ld [hli], a

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .columnLoop
        # Stack operation: pop hl
        self.BC = 0xSCREEN_WIDT
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop bc
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .rowLoop
        self.A = 0x1
        # 	ldh [hAutoBGTransferEnabled], a

        # Stack operation: pop hl
        return
        # 

        # INCLUDE "data/tilemaps.asm"

        # 

        # LABEL: AnimationLeavesFalling
        # ; Makes leaves float down from the top of the screen. This is used

        # ; in Razor Leaf's animation.

        # 	ldh a, [rOBP0]

        # Stack operation: push af
        self.A = [wAnimPalette]
        # 	ldh [rOBP0], a

        self.D = 0x37  #  leaf tile
        self.A = 3  #  number of leaves
        # 	ld [wNumFallingObjects], a

        # self.AnimationFallingObjects()
        # Stack operation: pop af
        # 	ldh [rOBP0], a

        return
        # 

        # LABEL: AnimationPetalsFalling
        # ; Makes lots of petals fall down from the top of the screen. It's used in

        # ; the animation for Petal Dance.

        self.D = 0x71  #  petal tile
        self.A = 20  #  number of petals
        # 	ld [wNumFallingObjects], a

        # self.AnimationFallingObjects()
        # Jump to ClearSprites
        # 

        # LABEL: AnimationFallingObjects
        self.C = self.A
        self.A = 1
        # self.InitMultipleObjectsOAM()
        # self.FallingObjects_InitXCoords()
        # self.FallingObjects_InitMovementData()
        self.HL = wShadowOAM
        # 	ld [hl], 0

        # .loop

        self.HL = wFallingObjectsMovementData
        self.DE = 0
        self.A = [wNumFallingObjects]
        self.C = self.A
        # .innerLoop

        # Stack operation: push bc
        # Stack operation: push hl
        # Stack operation: push de
        self.A = [hl]
        # 	ld [wFallingObjectMovementByte], a

        # self.FallingObjects_UpdateMovementByte()
        # self.FallingObjects_UpdateOAMEntry()
        # Stack operation: pop de
        self.HL = 4
        self.HL = (self.HL + DE) & 0xFF
        self.E = self.L
        self.D = self.H
        # Stack operation: pop hl
        self.A = [wFallingObjectMovementByte]
        # 	ld [hli], a

        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .innerLoop
        # self.Delay3()
        self.HL = wShadowOAM
        self.A = [hl]  #  Y
        # Compare A with 104  #  has the top falling object reached 104 yet?
        # Jump to nz, .loop  #  keep moving the falling objects down until it does
        return
        # 

        # LABEL: FallingObjects_UpdateOAMEntry
        # ; Increases Y by 2 pixels and adjusts X and X flip based on the falling object's

        # ; movement byte.

        self.HL = wShadowOAM
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hl]
        self.A = (self.A + 1) & 0xFF
        self.A = (self.A + 1) & 0xFF
        # Compare A with 112
        # Jump to c, .next
        self.A = 160  #  if Y >= 112, put it off-screen
        # .next

        # 	ld [hli], a ; Y

        self.A = [wFallingObjectMovementByte]
        self.B = self.A
        self.DE = FallingObjects_DeltaXs
        self.A = self.A & $7F
        # 	add e

        # Jump to nc, .noCarry
        self.D = (self.D + 1) & 0xFF
        # .noCarry

        self.E = self.A
        self.A = self.B
        self.A = self.A & $80
        # Jump to nz, .movingLeft
        # ; moving right

        self.A = [de]
        # 	add [hl]

        # 	ld [hli], a ; X

        self.HL = (self.HL + 1) & 0xFF
        self.A = 0  #  no horizontal flip
        # Jump to .next2
        # .movingLeft

        self.A = [de]
        self.B = self.A
        self.A = [hl]
        self.A = (self.A - self.B) & 0xFF
        # 	ld [hli], a ; X

        self.HL = (self.HL + 1) & 0xFF
        self.A = OAM_XFLIP
        # .next2

        # 	ld [hl], a ; attribute

        return
        # 

        # LABEL: FallingObjects_DeltaXs
        # 	db 0, 1, 3, 5, 7, 9, 11, 13, 15

        # 

        # LABEL: FallingObjects_UpdateMovementByte
        self.A = [wFallingObjectMovementByte]
        self.A = (self.A + 1) & 0xFF
        self.B = self.A
        self.A = self.A & $7F
        # Compare A with 9  #  have we reached the end of the delta-Xs?
        self.A = self.B
        # Jump to nz, .next
        # ; We've reached the end of the delta-Xs, so wrap to the start and change

        # ; direction from right to left or vice versa.

        self.A = self.A & $80
        # 	xor $80

        # .next

        # 	ld [wFallingObjectMovementByte], a

        return
        # 

        # LABEL: FallingObjects_InitXCoords
        self.HL = wShadowOAMSprite00XCoord
        self.DE = FallingObjects_InitialXCoords
        self.A = [wNumFallingObjects]
        self.C = self.A
        # .loop

        self.A = [de]
        # 	ld [hli], a

        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: FallingObjects_InitialXCoords
        # 	db $38, $40, $50, $60, $70, $88, $90, $56, $67, $4A, $77, $84, $98, $32, $22, $5C, $6C, $7D, $8E, $99

        # 

        # LABEL: FallingObjects_InitMovementData
        self.HL = wFallingObjectsMovementData
        self.DE = FallingObjects_InitialMovementData
        self.A = [wNumFallingObjects]
        self.C = self.A
        # .loop

        self.A = [de]
        # 	ld [hli], a

        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: FallingObjects_InitialMovementData
        # 	db $00, $84, $06, $81, $02, $88, $01, $83, $05, $89, $09, $80, $07, $87, $03, $82, $04, $85, $08, $86

        # 

        # LABEL: AnimationShakeEnemyHUD
        # ; Shakes the enemy HUD.

        # 

        # ; Make a copy of the back pic's tile patterns in sprite tile pattern VRAM.

        self.DE = vBackPic
        self.HL = vSprites
        self.BC = 7 * 7
        # self.CopyVideoData()
        # 

        self.A = 0
        # 	ldh [hSCX], a

        # 

        # ; Copy wTileMap to BG map 0. The regular BG (not the window) is set to use

        # ; map 0 and can be scrolled with SCX, which allows a shaking effect.

        self.HL = vBGMap0
        # self.BattleAnimCopyTileMapToVRAM()
        # 

        # ; Now that the regular BG is showing the same thing the window was, move the

        # ; window off the screen so that we can modify its contents below.

        self.A = SCREEN_HEIGHT_PX
        # 	ldh [hWY], a

        # 

        # ; Copy wTileMap to VRAM such that the row below the enemy HUD (in wTileMap) is

        # ; lined up with row 0 of the window.

        self.HL = vBGMap1 - $20 * 7
        # self.BattleAnimCopyTileMapToVRAM()
        # 

        # ; Move the window so that the row below the enemy HUD (in BG map 0) lines up

        # ; with the top row of the window on the screen. This makes it so that the window

        # ; covers everything below the enemy HD with a copy that looks just like what

        # ; was there before.

        self.A = 7 * 8
        # 	ldh [hWY], a

        # 

        # ; Write OAM entries so that the copy of the back pic from the top of this

        # ; function shows up on screen. We need this because the back pic's Y coordinates

        # ; range overlaps with that of the enemy HUD and we don't want to shake the top

        # ; of the back pic when we shake the enemy HUD. The OAM copy won't be affected

        # ; by SCX.

        # self.ShakeEnemyHUD_WritePlayerMonPicOAM()
        # 

        self.HL = vBGMap0
        # self.BattleAnimCopyTileMapToVRAM()
        # 

        # ; Remove the back pic from the BG map.

        # self.AnimationHideMonPic()
        # self.Delay3()
        # 

        # ; Use SCX to shake the regular BG. The window and the back pic OAM copy are

        # ; not affected.

        # 	lb de, 2, 8

        # self.ShakeEnemyHUD_ShakeBG()
        # 

        # ; Restore the original graphics.

        # self.AnimationShowMonPic()
        # self.ClearSprites()
        self.A = SCREEN_HEIGHT_PX
        # 	ldh [hWY], a

        self.HL = vBGMap1
        # self.BattleAnimCopyTileMapToVRAM()
        self.A = 0
        # 	ldh [hWY], a

        # self.SaveScreenTilesToBuffer1()
        self.HL = vBGMap0
        # self.BattleAnimCopyTileMapToVRAM()
        # self.ClearScreen()
        # self.Delay3()
        # self.LoadScreenTilesFromBuffer1()
        self.HL = vBGMap1
        # Jump to BattleAnimCopyTileMapToVRAM
        # 

        # ; b = tile ID list index

        # ; c = base tile ID

        # LABEL: CopyTileIDsFromList
        # self.GetPredefRegisters()
        self.A = self.C
        # 	ldh [hBaseTileID], a

        self.A = self.B
        # Stack operation: push hl
        # self.GetTileIDList()
        # Stack operation: pop hl
        # Jump to CopyTileIDs
        # 

        # LABEL: ShakeEnemyHUD_ShakeBG
        # 	ldh a, [hSCX]

        # 	ld [wTempSCX], a

        # .loop

        self.A = [wTempSCX]
        # 	add d

        # 	ldh [hSCX], a

        self.C = 2
        # self.DelayFrames()
        self.A = [wTempSCX]
        self.A = (self.A - self.D) & 0xFF
        # 	ldh [hSCX], a

        self.C = 2
        # self.DelayFrames()
        self.E = (self.E - 1) & 0xFF
        # Jump to nz, .loop
        self.A = [wTempSCX]
        # 	ldh [hSCX], a

        return
        # 

        # LABEL: BattleAnimCopyTileMapToVRAM
        self.A = self.H
        # 	ldh [hAutoBGTransferDest + 1], a

        self.A = self.L
        # 	ldh [hAutoBGTransferDest], a

        # Jump to Delay3
        # 

        # LABEL: TossBallAnimation
        self.A = [wIsInBattle]
        # Compare A with 2
        # Jump to z, .BlockBall  #  if in trainer battle, play different animation
        self.A = [wPokeBallAnimData]
        self.B = self.A
        # 

        # 	; upper nybble: how many animations (from PokeBallAnimations) to play

        # 	; this will be 4 for successful capture, 6 for breakout

        self.A = self.A & $F0
        # 	swap a

        self.C = self.A
        # 

        # 	; lower nybble: number of shakes

        # 	; store these for later

        self.A = self.B
        self.A = self.A & $F
        # 	ld [wNumShakes], a

        # 

        self.HL = .PokeBallAnimations
        # 	; choose which toss animation to use

        self.A = [wCurItem]
        # Compare A with POKE_BALL
        self.B = TOSS_ANIM
        # Jump to z, .done
        # Compare A with GREAT_BALL
        self.B = GREATTOSS_ANIM
        # Jump to z, .done
        self.B = ULTRATOSS_ANIM
        # .done

        self.A = self.B
        # .PlayNextAnimation

        # 	ld [wAnimationID], a

        # Stack operation: push bc
        # Stack operation: push hl
        # self.PlayAnimation()
        # Stack operation: pop hl
        self.A = [hli]
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .PlayNextAnimation
        return
        # 

        # LABEL: .PokeBallAnimations
        # ; sequence of animations that make up the Poké Ball toss

        # 	db POOF_ANIM, HIDEPIC_ANIM, SHAKE_ANIM, POOF_ANIM, SHOWPIC_ANIM

        # 

        # .BlockBall

        self.A = TOSS_ANIM
        # 	ld [wAnimationID], a

        # self.PlayAnimation()
        self.A = SFX_FAINT_THUD
        # self.PlaySound()
        self.A = BLOCKBALL_ANIM
        # 	ld [wAnimationID], a

        # Jump to PlayAnimation
        # 

        # LABEL: PlayApplyingAttackSound
        # ; play a different sound depending if move is not very effective, neutral, or super-effective

        # ; don't play any sound at all if move is ineffective

        # self.WaitForSoundToFinish()
        self.A = [wDamageMultipliers]
        self.A = self.A & $7F
        # 	ret z

        # Compare A with 10
        self.A = 0x20
        self.B = 0x30
        self.C = SFX_DAMAGE
        # Jump to z, .playSound
        self.A = 0xe0
        self.B = 0xff
        self.C = SFX_SUPER_EFFECTIVE
        # Jump to nc, .playSound
        self.A = 0x50
        self.B = 0x1
        self.C = SFX_NOT_VERY_EFFECTIVE
        # .playSound

        # 	ld [wFrequencyModifier], a

        self.A = self.B
        # 	ld [wTempoModifier], a

        self.A = self.C
        # Jump to PlaySound

