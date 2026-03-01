class Z80_engine_battle_core:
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
        # LABEL: BattleCore
        # 

        # INCLUDE "data/battle/residual_effects_1.asm"

        # INCLUDE "data/battle/set_damage_effects.asm"

        # INCLUDE "data/battle/residual_effects_2.asm"

        # INCLUDE "data/battle/always_happen_effects.asm"

        # INCLUDE "data/battle/special_effects.asm"

        # 

        # LABEL: SlidePlayerAndEnemySilhouettesOnScreen
        # self.LoadPlayerBackPic()
        self.A = MESSAGE_BOX  #  the usual text box at the bottom of the screen
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        # 	hlcoord 1, 5

        # 	lb bc, 3, 7

        # self.ClearScreenArea()
        # self.DisableLCD()
        # self.LoadFontTilePatterns()
        # self.LoadHudAndHpBarAndStatusTilePatterns()
        self.HL = vBGMap0
        self.BC = TILEMAP_AREA
        # .clearBackgroundLoop

        self.A = " "
        # 	ld [hli], a

        self.BC = (self.BC - 1) & 0xFF
        self.A = self.B
        self.A = self.A | self.C
        # Jump to nz, .clearBackgroundLoop
        # ; copy the work RAM tile map to VRAM

        # 	hlcoord 0, 0

        self.DE = vBGMap0
        self.B = SCREEN_HEIGHT
        # .copyRowLoop

        self.C = 0xSCREEN_WIDT
        # .copyColumnLoop

        self.A = [hli]
        # 	ld [de], a

        self.E = (self.E + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .copyColumnLoop
        self.A = 12  #  number of off screen tiles to the right of screen in VRAM
        # 	add e ; skip the off screen tiles

        self.E = self.A
        # Jump to nc, .noCarry
        self.D = (self.D + 1) & 0xFF
        # .noCarry

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .copyRowLoop
        # self.EnableLCD()
        self.A = 0x90
        # 	ldh [hWY], a

        # 	ldh [rWY], a

        self.A = 0
        # 	ldh [hTileAnimations], a

        # 	ldh [hSCY], a

        self.A = (self.A - 1) & 0xFF
        # 	ld [wUpdateSpritesEnabled], a

        # self.Delay3()
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        self.B = 0x70
        self.C = 0x90
        self.A = self.C
        # 	ldh [hSCX], a

        # self.DelayFrame()
        self.A = %11100100  #  inverted palette for silhouette effect
        # 	ldh [rBGP], a

        # 	ldh [rOBP0], a

        # 	ldh [rOBP1], a

        # .slideSilhouettesLoop ; slide silhouettes of the player's pic and the enemy's pic onto the screen

        self.H = self.B
        self.L = 0x40
        # self.SetScrollXForSlidingPlayerBodyLeft()  #  begin background scrolling on line $40
        self.B = (self.B + 1) & 0xFF
        self.B = (self.B + 1) & 0xFF
        self.H = 0x0
        self.L = 0x60
        # self.SetScrollXForSlidingPlayerBodyLeft()  #  end background scrolling on line $60
        # self.SlidePlayerHeadLeft()
        self.A = self.C
        # 	ldh [hSCX], a

        self.C = (self.C - 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .slideSilhouettesLoop
        self.A = 0x1
        # 	ldh [hAutoBGTransferEnabled], a

        self.A = 0x31
        # 	ldh [hStartTileID], a

        # 	hlcoord 1, 5

        # 	predef CopyUncompressedPicToTilemap

        self.A = 0
        # 	ldh [hWY], a

        # 	ldh [rWY], a

        self.A = (self.A + 1) & 0xFF
        # 	ldh [hAutoBGTransferEnabled], a

        # self.Delay3()
        self.B = SET_PAL_BATTLE
        # self.RunPaletteCommand()
        # self.HideSprites()
        # 	jpfar PrintBeginningBattleText

        # 

        # ; when a battle is starting, silhouettes of the player's pic and the enemy's pic are slid onto the screen

        # ; the lower of the player's pic (his body) is part of the background, but his head is a sprite

        # ; the reason for this is that it shares Y coordinates with the lower part of the enemy pic, so background scrolling wouldn't work for both pics

        # ; instead, the enemy pic is part of the background and uses the scroll register, while the player's head is a sprite and is slid by changing its X coordinates in a loop

        # LABEL: SlidePlayerHeadLeft
        # Stack operation: push bc
        self.HL = wShadowOAMSprite00XCoord
        self.C = 0x15  #  number of OAM entries
        self.DE = 0x4  #  size of OAM entry
        # .loop

        # 	dec [hl] ; decrement X

        # 	dec [hl] ; decrement X

        self.HL = (self.HL + DE) & 0xFF  #  next OAM entry
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        # Stack operation: pop bc
        return
        # 

        # LABEL: SetScrollXForSlidingPlayerBodyLeft
        # 	ldh a, [rLY]

        # Compare A with l
        # Jump to nz, SetScrollXForSlidingPlayerBodyLeft
        self.A = self.H
        # 	ldh [rSCX], a

        # .loop

        # 	ldh a, [rLY]

        # Compare A with h
        # Jump to z, .loop
        return
        # 

        # LABEL: StartBattle
        self.A = 0
        # 	ld [wPartyGainExpFlags], a

        # 	ld [wPartyFoughtCurrentEnemyFlags], a

        # 	ld [wActionResultOrTookBattleTurn], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [wFirstMonsNotOutYet], a

        self.HL = wEnemyMon1HP
        self.BC = wEnemyMon2 - wEnemyMon1 - 1
        self.D = 0x3
        # .findFirstAliveEnemyMonLoop

        self.D = (self.D + 1) & 0xFF
        self.A = [hli]
        self.A = self.A | [HL]
        # Jump to nz, .foundFirstAliveEnemyMon
        self.HL = (self.HL + BC) & 0xFF
        # Jump to .findFirstAliveEnemyMonLoop
        # .foundFirstAliveEnemyMon

        self.A = self.D
        # 	ld [wSerialExchangeNybbleReceiveData], a

        self.A = [wIsInBattle]
        self.A = (self.A - 1) & 0xFF  #  is it a trainer battle?
        # self.nz, EnemySendOutFirstMon()  #  if it is a trainer battle, send out enemy mon
        self.C = 40
        # self.DelayFrames()
        # self.SaveScreenTilesToBuffer1()
        # .checkAnyPartyAlive

        # self.AnyPartyAlive()
        self.A = self.D
        self.A = self.A & self.A
        # Jump to z, HandlePlayerBlackOut  #  jump if no mon is alive
        # self.LoadScreenTilesFromBuffer1()
        self.A = [wBattleType]
        self.A = self.A & self.A  #  is it a normal battle?
        # Jump to z, .playerSendOutFirstMon  #  if so, send out player mon
        # ; safari zone battle

        # .displaySafariZoneBattleMenu

        # self.DisplayBattleMenu()
        # 	ret c ; return if the player ran from battle

        self.A = [wActionResultOrTookBattleTurn]
        self.A = self.A & self.A  #  was the item used successfully?
        # Jump to z, .displaySafariZoneBattleMenu  #  if not, display the menu again; XXX does this ever jump?
        self.A = [wNumSafariBalls]
        self.A = self.A & self.A
        # Jump to nz, .notOutOfSafariBalls
        # self.LoadScreenTilesFromBuffer1()
        self.HL = .outOfSafariBallsText
        # Jump to PrintText
        # .notOutOfSafariBalls

        # 	callfar PrintSafariZoneBattleText

        self.A = [wEnemyMonSpeed + 1]
        # 	add a

        self.B = self.A  #  init b (which is later compared with random value) to (enemy speed % 256) * 2
        # Jump to c, EnemyRan  #  if (enemy speed % 256) > 127, the enemy runs
        self.A = [wSafariBaitFactor]
        self.A = self.A & self.A  #  is bait factor 0?
        # Jump to z, .checkEscapeFactor
        # ; bait factor is not 0

        # ; divide b by 4 (making the mon less likely to run)

        # 	srl b

        # 	srl b

        # .checkEscapeFactor

        self.A = [wSafariEscapeFactor]
        self.A = self.A & self.A  #  is escape factor 0?
        # Jump to z, .compareWithRandomValue
        # ; escape factor is not 0

        # ; multiply b by 2 (making the mon more likely to run)

        # 	sla b

        # Jump to nc, .compareWithRandomValue
        # ; cap b at 255

        self.B = 0xff
        # .compareWithRandomValue

        # self.Random()
        # Compare A with b
        # Jump to nc, .checkAnyPartyAlive
        # Jump to EnemyRan  #  if b was greater than the random value, the enemy runs
        # 

        # .outOfSafariBallsText

        # 	text_far _OutOfSafariBallsText

        # 	text_end

        # 

        # .playerSendOutFirstMon

        self.A = 0
        # 	ld [wWhichPokemon], a

        # .findFirstAliveMonLoop

        # self.HasMonFainted()
        # Jump to nz, .foundFirstAliveMon
        # ; fainted, go to the next one

        self.HL = wWhichPokemon
        # 	inc [hl]

        # Jump to .findFirstAliveMonLoop
        # .foundFirstAliveMon

        self.A = [wWhichPokemon]
        # 	ld [wPlayerMonNumber], a

        self.A = (self.A + 1) & 0xFF
        self.HL = wPartySpecies - 1
        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]  #  species
        # 	ld [wCurPartySpecies], a

        # 	ld [wBattleMonSpecies2], a

        # self.LoadScreenTilesFromBuffer1()
        # 	hlcoord 1, 5

        self.A = 0x9
        # self.SlideTrainerPicOffScreen()
        # self.SaveScreenTilesToBuffer1()
        self.A = [wWhichPokemon]
        self.C = self.A
        self.B = FLAG_SET
        # Stack operation: push bc
        self.HL = wPartyGainExpFlags
        # 	predef FlagActionPredef

        self.HL = wPartyFoughtCurrentEnemyFlags
        # Stack operation: pop bc
        # 	predef FlagActionPredef

        # self.LoadBattleMonFromParty()
        # self.LoadScreenTilesFromBuffer1()
        # self.SendOutMon()
        # Jump to MainInBattleLoop
        # 

        # ; wild mon or link battle enemy ran from battle

        # LABEL: EnemyRan
        # self.LoadScreenTilesFromBuffer1()
        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        self.HL = WildRanText
        # Jump to nz, .printText
        # ; link battle

        self.A = 0
        # 	ld [wBattleResult], a

        self.HL = EnemyRanText
        # .printText

        # self.PrintText()
        self.A = SFX_RUN
        # self.PlaySoundWaitForCurrent()
        self.A = 0
        # 	ldh [hWhoseTurn], a

        # 	jpfar AnimationSlideEnemyMonOff

        # 

        # LABEL: WildRanText
        # 	text_far _WildRanText

        # 	text_end

        # 

        # LABEL: EnemyRanText
        # 	text_far _EnemyRanText

        # 	text_end

        # 

        # LABEL: MainInBattleLoop
        # self.ReadPlayerMonCurHPAndStatus()
        self.HL = wBattleMonHP
        self.A = [hli]
        self.A = self.A | [HL]  #  is battle mon HP 0?
        # Jump to z, HandlePlayerMonFainted  #  if battle mon HP is 0, jump
        self.HL = wEnemyMonHP
        self.A = [hli]
        self.A = self.A | [HL]  #  is enemy mon HP 0?
        # Jump to z, HandleEnemyMonFainted  #  if enemy mon HP is 0, jump
        # self.SaveScreenTilesToBuffer1()
        self.A = 0
        # 	ld [wFirstMonsNotOutYet], a

        self.A = [wPlayerBattleStatus2]
        self.A = self.A & (1 << NEEDS_TO_RECHARGE) | (1 << USING_RAGE)  #  check if the player is using Rage or needs to recharge
        # Jump to nz, .selectEnemyMove
        # ; the player is not using Rage and doesn't need to recharge

        self.HL = wEnemyBattleStatus1
        # 	res FLINCHED, [hl] ; reset flinch bit

        self.HL = wPlayerBattleStatus1
        # 	res FLINCHED, [hl] ; reset flinch bit

        self.A = [hl]
        self.A = self.A & (1 << THRASHING_ABOUT) | (1 << CHARGING_UP)  #  check if the player is thrashing about or charging for an attack
        # Jump to nz, .selectEnemyMove  #  if so, jump
        # ; the player is neither thrashing about nor charging for an attack

        # self.DisplayBattleMenu()  #  show battle menu
        # 	ret c ; return if player ran from battle

        self.A = [wEscapedFromBattle]
        self.A = self.A & self.A
        # 	ret nz ; return if pokedoll was used to escape from battle

        self.A = [wBattleMonStatus]
        self.A = self.A & (1 << FRZ) | SLP_MASK
        # Jump to nz, .selectEnemyMove  #  if so, jump
        self.A = [wPlayerBattleStatus1]
        self.A = self.A & (1 << STORING_ENERGY) | (1 << USING_TRAPPING_MOVE)  #  check player is using Bide or using a multi-turn attack like wrap
        # Jump to nz, .selectEnemyMove  #  if so, jump
        self.A = [wEnemyBattleStatus1]
        # 	bit USING_TRAPPING_MOVE, a ; check if enemy is using a multi-turn attack like wrap

        # Jump to z, .selectPlayerMove  #  if not, jump
        # ; enemy is using a multi-turn attack like wrap, so player is trapped and cannot execute a move

        self.A = CANNOT_MOVE
        # 	ld [wPlayerSelectedMove], a

        # Jump to .selectEnemyMove
        # .selectPlayerMove

        self.A = [wActionResultOrTookBattleTurn]
        self.A = self.A & self.A  #  has the player already used the turn (e.g. by using an item, trying to run or switching pokemon)
        # Jump to nz, .selectEnemyMove
        # 	ld [wMoveMenuType], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [wAnimationID], a

        self.A = 0
        # 	ld [wMenuItemToSwap], a

        # self.MoveSelectionMenu()
        # Stack operation: push af
        # self.LoadScreenTilesFromBuffer1()
        # self.DrawHUDsAndHPBars()
        # Stack operation: pop af
        # Jump to nz, MainInBattleLoop  #  if the player didn't select a move, jump
        # .selectEnemyMove

        # self.SelectEnemyMove()
        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # Jump to nz, .noLinkBattle
        # ; link battle

        self.A = [wSerialExchangeNybbleReceiveData]
        # Compare A with LINKBATTLE_RUN
        # Jump to z, EnemyRan
        # Compare A with LINKBATTLE_STRUGGLE
        # Jump to z, .noLinkBattle
        # Compare A with LINKBATTLE_NO_ACTION
        # Jump to z, .noLinkBattle
        self.A = (self.A - 4) & 0xFF
        # Jump to c, .noLinkBattle
        # ; the link battle enemy has switched mons

        self.A = [wPlayerBattleStatus1]
        # 	bit USING_TRAPPING_MOVE, a ; check if using multi-turn move like Wrap

        # Jump to z, .specialMoveNotUsed
        self.A = [wPlayerMoveListIndex]
        self.HL = wBattleMonMoves
        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # Compare A with METRONOME  #  a MIRROR MOVE check is missing, might lead to a desync in link battles
        # 	             ; when combined with multi-turn moves

        # Jump to nz, .specialMoveNotUsed
        # 	ld [wPlayerSelectedMove], a

        # .specialMoveNotUsed

        # 	callfar SwitchEnemyMon

        # .noLinkBattle

        self.A = [wPlayerSelectedMove]
        # Compare A with QUICK_ATTACK
        # Jump to nz, .playerDidNotUseQuickAttack
        self.A = [wEnemySelectedMove]
        # Compare A with QUICK_ATTACK
        # Jump to z, .compareSpeed  #  if both used Quick Attack
        # Jump to .playerMovesFirst  #  if player used Quick Attack and enemy didn't
        # .playerDidNotUseQuickAttack

        self.A = [wEnemySelectedMove]
        # Compare A with QUICK_ATTACK
        # Jump to z, .enemyMovesFirst  #  if enemy used Quick Attack and player didn't
        self.A = [wPlayerSelectedMove]
        # Compare A with COUNTER
        # Jump to nz, .playerDidNotUseCounter
        self.A = [wEnemySelectedMove]
        # Compare A with COUNTER
        # Jump to z, .compareSpeed  #  if both used Counter
        # Jump to .enemyMovesFirst  #  if player used Counter and enemy didn't
        # .playerDidNotUseCounter

        self.A = [wEnemySelectedMove]
        # Compare A with COUNTER
        # Jump to z, .playerMovesFirst  #  if enemy used Counter and player didn't
        # .compareSpeed

        self.DE = wBattleMonSpeed  #  player speed value
        self.HL = wEnemyMonSpeed  #  enemy speed value
        self.C = 0x2
        # self.StringCmp()  #  compare speed values
        # Jump to z, .speedEqual
        # Jump to nc, .playerMovesFirst  #  if player is faster
        # Jump to .enemyMovesFirst  #  if enemy is faster
        # .speedEqual ; 50/50 chance for both players

        # 	ldh a, [hSerialConnectionStatus]

        # Compare A with USING_INTERNAL_CLOCK
        # Jump to z, .invertOutcome
        # self.BattleRandom()
        # Compare A with 50 percent + 1
        # Jump to c, .playerMovesFirst
        # Jump to .enemyMovesFirst
        # .invertOutcome

        # self.BattleRandom()
        # Compare A with 50 percent + 1
        # Jump to c, .enemyMovesFirst
        # Jump to .playerMovesFirst
        # .enemyMovesFirst

        self.A = 0x1
        # 	ldh [hWhoseTurn], a

        # 	callfar TrainerAI

        # Jump to c, .AIActionUsedEnemyFirst
        # self.ExecuteEnemyMove()
        self.A = [wEscapedFromBattle]
        self.A = self.A & self.A  #  was Teleport, Roar, or Whirlwind used to escape from battle?
        # 	ret nz ; if so, return

        self.A = self.B
        self.A = self.A & self.A
        # Jump to z, HandlePlayerMonFainted
        # .AIActionUsedEnemyFirst

        # self.HandlePoisonBurnLeechSeed()
        # Jump to z, HandleEnemyMonFainted
        # self.DrawHUDsAndHPBars()
        # self.ExecutePlayerMove()
        self.A = [wEscapedFromBattle]
        self.A = self.A & self.A  #  was Teleport, Roar, or Whirlwind used to escape from battle?
        # 	ret nz ; if so, return

        self.A = self.B
        self.A = self.A & self.A
        # Jump to z, HandleEnemyMonFainted
        # self.HandlePoisonBurnLeechSeed()
        # Jump to z, HandlePlayerMonFainted
        # self.DrawHUDsAndHPBars()
        # self.CheckNumAttacksLeft()
        # Jump to MainInBattleLoop
        # .playerMovesFirst

        # self.ExecutePlayerMove()
        self.A = [wEscapedFromBattle]
        self.A = self.A & self.A  #  was Teleport, Roar, or Whirlwind used to escape from battle?
        # 	ret nz ; if so, return

        self.A = self.B
        self.A = self.A & self.A
        # Jump to z, HandleEnemyMonFainted
        # self.HandlePoisonBurnLeechSeed()
        # Jump to z, HandlePlayerMonFainted
        # self.DrawHUDsAndHPBars()
        self.A = 0x1
        # 	ldh [hWhoseTurn], a

        # 	callfar TrainerAI

        # Jump to c, .AIActionUsedPlayerFirst
        # self.ExecuteEnemyMove()
        self.A = [wEscapedFromBattle]
        self.A = self.A & self.A  #  was Teleport, Roar, or Whirlwind used to escape from battle?
        # 	ret nz ; if so, return

        self.A = self.B
        self.A = self.A & self.A
        # Jump to z, HandlePlayerMonFainted
        # .AIActionUsedPlayerFirst

        # self.HandlePoisonBurnLeechSeed()
        # Jump to z, HandleEnemyMonFainted
        # self.DrawHUDsAndHPBars()
        # self.CheckNumAttacksLeft()
        # Jump to MainInBattleLoop
        # 

        # LABEL: HandlePoisonBurnLeechSeed
        self.HL = wBattleMonHP
        self.DE = wBattleMonStatus
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .playersTurn
        self.HL = wEnemyMonHP
        self.DE = wEnemyMonStatus
        # .playersTurn

        self.A = [de]
        self.A = self.A & (1 << BRN) | (1 << PSN)
        # Jump to z, .notBurnedOrPoisoned
        # Stack operation: push hl
        self.HL = HurtByPoisonText
        self.A = [de]
        self.A = self.A & 1 << BRN
        # Jump to z, .poisoned
        self.HL = HurtByBurnText
        # .poisoned

        # self.PrintText()
        self.A = 0
        # 	ld [wAnimationType], a

        self.A = BURN_PSN_ANIM
        # self.PlayMoveAnimation()  #  play burn/poison animation
        # Stack operation: pop hl
        # self.HandlePoisonBurnLeechSeed_DecreaseOwnHP()
        # .notBurnedOrPoisoned

        self.DE = wPlayerBattleStatus2
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .playersTurn2
        self.DE = wEnemyBattleStatus2
        # .playersTurn2

        self.A = [de]
        # 	add a

        # Jump to nc, .notLeechSeeded
        # Stack operation: push hl
        # 	ldh a, [hWhoseTurn]

        # Stack operation: push af
        # 	xor $1

        # 	ldh [hWhoseTurn], a

        self.A = 0
        # 	ld [wAnimationType], a

        self.A = ABSORB
        # self.PlayMoveAnimation()  #  play leech seed animation (from opposing mon)
        # Stack operation: pop af
        # 	ldh [hWhoseTurn], a

        # Stack operation: pop hl
        # self.HandlePoisonBurnLeechSeed_DecreaseOwnHP()
        # self.HandlePoisonBurnLeechSeed_IncreaseEnemyHP()
        # Stack operation: push hl
        self.HL = HurtByLeechSeedText
        # self.PrintText()
        # Stack operation: pop hl
        # .notLeechSeeded

        self.A = [hli]
        self.A = self.A | [HL]
        # 	ret nz          ; test if fainted

        # self.DrawHUDsAndHPBars()
        self.C = 20
        # self.DelayFrames()
        self.A = 0
        return
        # 

        # LABEL: HurtByPoisonText
        # 	text_far _HurtByPoisonText

        # 	text_end

        # 

        # LABEL: HurtByBurnText
        # 	text_far _HurtByBurnText

        # 	text_end

        # 

        # LABEL: HurtByLeechSeedText
        # 	text_far _HurtByLeechSeedText

        # 	text_end

        # 

        # ; decreases the mon's current HP by 1/16 of the Max HP (multiplied by number of toxic ticks if active)

        # ; note that the toxic ticks are considered even if the damage is not poison (hence the Leech Seed glitch)

        # ; hl: HP pointer

        # ; bc (out): total damage

        # LABEL: HandlePoisonBurnLeechSeed_DecreaseOwnHP
        # Stack operation: push hl
        # Stack operation: push hl
        self.BC = 0xe  #  skip to max HP
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]  #  load max HP
        # 	ld [wHPBarMaxHP+1], a

        self.B = self.A
        self.A = [hl]
        # 	ld [wHPBarMaxHP], a

        self.C = self.A
        # 	srl b

        # 	rr c

        # 	srl b

        # 	rr c

        # 	srl c

        # 	srl c         ; c = max HP/16 (assumption: HP < 1024)

        self.A = self.C
        self.A = self.A & self.A
        # Jump to nz, .nonZeroDamage
        self.C = (self.C + 1) & 0xFF  #  damage is at least 1
        # .nonZeroDamage

        self.HL = wPlayerBattleStatus3
        self.DE = wPlayerToxicCounter
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .playersTurn
        self.HL = wEnemyBattleStatus3
        self.DE = wEnemyToxicCounter
        # .playersTurn

        # 	bit BADLY_POISONED, [hl]

        # Jump to z, .noToxic
        self.A = [de]  #  increment toxic counter
        self.A = (self.A + 1) & 0xFF
        # 	ld [de], a

        self.HL = 0
        # .toxicTicksLoop

        self.HL = (self.HL + BC) & 0xFF
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .toxicTicksLoop
        self.B = self.H  #  bc = damage * toxic counter
        self.C = self.L
        # .noToxic

        # Stack operation: pop hl
        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]  #  subtract total damage from current HP
        # 	ld [wHPBarOldHP], a

        self.A = (self.A - self.C) & 0xFF
        # 	ld [hld], a

        # 	ld [wHPBarNewHP], a

        self.A = [hl]
        # 	ld [wHPBarOldHP+1], a

        # 	sbc b

        # 	ld [hl], a

        # 	ld [wHPBarNewHP+1], a

        # Jump to nc, .noOverkill
        self.A = 0  #  overkill: zero HP
        # 	ld [hli], a

        # 	ld [hl], a

        # 	ld [wHPBarNewHP], a

        # 	ld [wHPBarNewHP+1], a

        # .noOverkill

        # self.UpdateCurMonHPBar()
        # Stack operation: pop hl
        return
        # 

        # ; adds bc to enemy HP

        # ; bc isn't updated if HP subtracted was capped to prevent overkill

        # LABEL: HandlePoisonBurnLeechSeed_IncreaseEnemyHP
        # Stack operation: push hl
        self.HL = wEnemyMonMaxHP
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .playersTurn
        self.HL = wBattleMonMaxHP
        # .playersTurn

        self.A = [hli]
        # 	ld [wHPBarMaxHP+1], a

        self.A = [hl]
        # 	ld [wHPBarMaxHP], a

        self.DE = wBattleMonHP - wBattleMonMaxHP
        self.HL = (self.HL + DE) & 0xFF  #  skip back from max hp to current hp
        self.A = [hl]
        # 	ld [wHPBarOldHP], a ; add bc to current HP

        # 	add c

        # 	ld [hld], a

        # 	ld [wHPBarNewHP], a

        self.A = [hl]
        # 	ld [wHPBarOldHP+1], a

        # 	adc b

        # 	ld [hli], a

        # 	ld [wHPBarNewHP+1], a

        self.A = [wHPBarMaxHP]
        self.C = self.A
        self.A = [hld]
        self.A = (self.A - self.C) & 0xFF
        self.A = [wHPBarMaxHP+1]
        self.B = self.A
        self.A = [hl]
        # 	sbc b

        # Jump to c, .noOverfullHeal
        self.A = self.B  #  overfull heal, set HP to max HP
        # 	ld [hli], a

        # 	ld [wHPBarNewHP+1], a

        self.A = self.C
        # 	ld [hl], a

        # 	ld [wHPBarNewHP], a

        # .noOverfullHeal

        # 	ldh a, [hWhoseTurn]

        # 	xor $1

        # 	ldh [hWhoseTurn], a

        # self.UpdateCurMonHPBar()
        # 	ldh a, [hWhoseTurn]

        # 	xor $1

        # 	ldh [hWhoseTurn], a

        # Stack operation: pop hl
        return
        # 

        # LABEL: UpdateCurMonHPBar
        # 	hlcoord 10, 9    ; tile pointer to player HP bar

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.A = 0x1
        # Jump to z, .playersTurn
        # 	hlcoord 2, 2    ; tile pointer to enemy HP bar

        self.A = 0
        # .playersTurn

        # Stack operation: push bc
        # 	ld [wHPBarType], a

        # 	predef UpdateHPBar2

        # Stack operation: pop bc
        return
        # 

        # LABEL: CheckNumAttacksLeft
        self.A = [wPlayerNumAttacksLeft]
        self.A = self.A & self.A
        # Jump to nz, .checkEnemy
        # ; player has 0 attacks left

        self.HL = wPlayerBattleStatus1
        # 	res USING_TRAPPING_MOVE, [hl] ; player not using multi-turn attack like wrap any more

        # .checkEnemy

        self.A = [wEnemyNumAttacksLeft]
        self.A = self.A & self.A
        # 	ret nz

        # ; enemy has 0 attacks left

        self.HL = wEnemyBattleStatus1
        # 	res USING_TRAPPING_MOVE, [hl] ; enemy not using multi-turn attack like wrap any more

        return
        # 

        # LABEL: HandleEnemyMonFainted
        self.A = 0
        # 	ld [wInHandlePlayerMonFainted], a

        # self.FaintEnemyPokemon()
        # self.AnyPartyAlive()
        self.A = self.D
        self.A = self.A & self.A
        # Jump to z, HandlePlayerBlackOut  #  if no party mons are alive, the player blacks out
        self.HL = wBattleMonHP
        self.A = [hli]
        self.A = self.A | [HL]  #  is battle mon HP zero?
        # self.nz, DrawPlayerHUDAndHPBar()  #  if battle mon HP is not zero, draw player HD and HP bar
        self.A = [wIsInBattle]
        self.A = (self.A - 1) & 0xFF
        # 	ret z ; return if it's a wild battle

        # self.AnyEnemyPokemonAliveCheck()
        # Jump to z, TrainerBattleVictory
        self.HL = wBattleMonHP
        self.A = [hli]
        self.A = self.A | [HL]  #  does battle mon have 0 HP?
        # Jump to nz, .skipReplacingBattleMon  #  if not, skip replacing battle mon
        # self.DoUseNextMonDialogue()  #  this call is useless in a trainer battle. it shouldn't be here
        # 	ret c

        # self.ChooseNextMon()
        # .skipReplacingBattleMon

        self.A = 0x1
        # 	ld [wActionResultOrTookBattleTurn], a

        # self.ReplaceFaintedEnemyMon()
        # Jump to z, EnemyRan
        self.A = 0
        # 	ld [wActionResultOrTookBattleTurn], a

        # Jump to MainInBattleLoop
        # 

        # LABEL: FaintEnemyPokemon
        # self.ReadPlayerMonCurHPAndStatus()
        self.A = [wIsInBattle]
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .wild
        self.A = [wEnemyMonPartyPos]
        self.HL = wEnemyMon1HP
        self.BC = wEnemyMon2 - wEnemyMon1
        # self.AddNTimes()
        self.A = 0
        # 	ld [hli], a

        # 	ld [hl], a

        # .wild

        self.HL = wPlayerBattleStatus1
        # 	res ATTACKING_MULTIPLE_TIMES, [hl]

        # ; Bug. This only zeroes the high byte of the player's accumulated damage,

        # ; setting the accumulated damage to itself mod 256 instead of 0 as was probably

        # ; intended. That alone is problematic, but this mistake has another more severe

        # ; effect. This function's counterpart for when the player mon faints,

        # ; RemoveFaintedPlayerMon, zeroes both the high byte and the low byte. In a link

        # ; battle, the other player's Game Boy will call that function in response to

        # ; the enemy mon (the player mon from the other side's perspective) fainting,

        # ; and the states of the two Game Boys will go out of sync unless the damage

        # ; was congruent to 0 modulo 256.

        self.A = 0
        # 	ld [wPlayerBideAccumulatedDamage], a

        self.HL = wEnemyStatsToDouble  #  clear enemy statuses
        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hl], a

        # 	ld [wEnemyDisabledMove], a

        # 	ld [wEnemyDisabledMoveNumber], a

        # 	ld [wEnemyMonMinimized], a

        self.HL = wPlayerUsedMove
        # 	ld [hli], a

        # 	ld [hl], a

        # 	hlcoord 12, 5

        # 	decoord 12, 6

        # self.SlideDownFaintedMonPic()
        # 	hlcoord 0, 0

        # 	lb bc, 4, 11

        # self.ClearScreenArea()
        self.A = [wIsInBattle]
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .wild_win
        self.A = 0
        # 	ld [wFrequencyModifier], a

        # 	ld [wTempoModifier], a

        self.A = SFX_FAINT_FALL
        # self.PlaySoundWaitForCurrent()
        # .sfxwait

        self.A = [wChannelSoundIDs + CHAN5]
        # Compare A with SFX_FAINT_FALL
        # Jump to z, .sfxwait
        self.A = SFX_FAINT_THUD
        # self.PlaySound()
        # self.WaitForSoundToFinish()
        # Jump to .sfxplayed
        # .wild_win

        # self.EndLowHealthAlarm()
        self.A = MUSIC_DEFEATED_WILD_MON
        # self.PlayBattleVictoryMusic()
        # .sfxplayed

        # ; bug: win sfx is played for wild battles before checking for player mon HP

        # ; this can lead to odd scenarios where both player and enemy faint, as the win sfx plays yet the player never won the battle

        self.HL = wBattleMonHP
        self.A = [hli]
        self.A = self.A | [HL]
        # Jump to nz, .playermonnotfaint
        self.A = [wInHandlePlayerMonFainted]
        self.A = self.A & self.A  #  was this called by HandlePlayerMonFainted?
        # Jump to nz, .playermonnotfaint  #  if so, don't call RemoveFaintedPlayerMon twice
        # self.RemoveFaintedPlayerMon()
        # .playermonnotfaint

        # self.AnyPartyAlive()
        self.A = self.D
        self.A = self.A & self.A
        # 	ret z

        self.HL = EnemyMonFaintedText
        # self.PrintText()
        # self.PrintEmptyString()
        # self.SaveScreenTilesToBuffer1()
        self.A = 0
        # 	ld [wBattleResult], a

        self.B = EXP_ALL
        # self.IsItemInBag()
        # Stack operation: push af
        # Jump to z, .giveExpToMonsThatFought  #  if no exp all, then jump
        # 

        # ; the player has exp all

        # ; first, we halve the values that determine exp gain

        # ; the enemy mon base stats are added to stat exp, so they are halved

        # ; the base exp (which determines normal exp) is also halved

        self.HL = wEnemyMonBaseStats
        self.B = NUM_STATS + 2
        # .halveExpDataLoop

        # 	srl [hl]

        self.HL = (self.HL + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .halveExpDataLoop
        # 

        # ; give exp (divided evenly) to the mons that actually fought in battle against the enemy mon that has fainted

        # ; if exp all is in the bag, this will be only be half of the stat exp and normal exp, due to the above loop

        # .giveExpToMonsThatFought

        self.A = 0
        # 	ld [wBoostExpByExpAll], a

        # 	callfar GainExperience

        # Stack operation: pop af
        # 	ret z ; return if no exp all

        # 

        # ; the player has exp all

        # ; now, set the gain exp flag for every party member

        # ; half of the total stat exp and normal exp will divided evenly amongst every party member

        self.A = TRUE
        # 	ld [wBoostExpByExpAll], a

        self.A = [wPartyCount]
        self.B = 0
        # .gainExpFlagsLoop

        # 	scf

        # 	rl b

        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .gainExpFlagsLoop
        self.A = self.B
        # 	ld [wPartyGainExpFlags], a

        # 	jpfar GainExperience

        # 

        # LABEL: EnemyMonFaintedText
        # 	text_far _EnemyMonFaintedText

        # 	text_end

        # 

        # LABEL: EndLowHealthAlarm
        # ; This function is called when the player has the won the battle. It turns off

        # ; the low health alarm and prevents it from reactivating until the next battle.

        self.A = 0
        # 	ld [wLowHealthAlarm], a ; turn off low health alarm

        # 	ld [wChannelSoundIDs + CHAN5], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [wLowHealthAlarmDisabled], a ; prevent it from reactivating

        return
        # 

        # LABEL: AnyEnemyPokemonAliveCheck
        self.A = [wEnemyPartyCount]
        self.B = self.A
        self.A = 0
        self.HL = wEnemyMon1HP
        self.DE = wEnemyMon2 - wEnemyMon1
        # .nextPokemon

        self.A = self.A | [HL]
        self.HL = (self.HL + 1) & 0xFF
        self.A = self.A | [HL]
        self.HL = (self.HL - 1) & 0xFF
        self.HL = (self.HL + DE) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .nextPokemon
        self.A = self.A & self.A
        return
        # 

        # ; stores whether enemy ran in Z flag

        # LABEL: ReplaceFaintedEnemyMon
        self.HL = wEnemyHPBarColor
        self.E = 0x30
        # self.GetBattleHealthBarColor()
        # 	callfar DrawEnemyPokeballs

        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # Jump to nz, .notLinkBattle
        # ; link battle

        # self.LinkBattleExchangeData()
        self.A = [wSerialExchangeNybbleReceiveData]
        # Compare A with LINKBATTLE_RUN
        # 	ret z

        # self.LoadScreenTilesFromBuffer1()
        # .notLinkBattle

        # self.EnemySendOut()
        self.A = 0
        # 	ld [wEnemyMoveNum], a

        # 	ld [wActionResultOrTookBattleTurn], a

        # 	ld [wAILayer2Encouragement], a

        self.A = (self.A + 1) & 0xFF  #  reset Z flag
        return
        # 

        # LABEL: TrainerBattleVictory
        # self.EndLowHealthAlarm()
        self.B = MUSIC_DEFEATED_GYM_LEADER
        self.A = [wGymLeaderNo]
        self.A = self.A & self.A
        # Jump to nz, .gymleader
        self.B = MUSIC_DEFEATED_TRAINER
        # .gymleader

        self.A = [wTrainerClass]
        # Compare A with RIVAL3  #  final battle against rival
        # Jump to nz, .notrival
        self.B = MUSIC_DEFEATED_GYM_LEADER
        self.HL = wStatusFlags7
        # 	set BIT_NO_MAP_MUSIC, [hl]

        # .notrival

        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        self.A = self.B
        # self.nz, PlayBattleVictoryMusic()
        self.HL = TrainerDefeatedText
        # self.PrintText()
        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # 	ret z

        # self.ScrollTrainerPicAfterBattle()
        self.C = 40
        # self.DelayFrames()
        # self.PrintEndBattleText()
        # ; win money

        self.HL = MoneyForWinningText
        # self.PrintText()
        self.DE = wPlayerMoney + 2
        self.HL = wAmountMoneyWon + 2
        self.C = 0x3
        # 	predef_jump AddBCDPredef

        # 

        # LABEL: MoneyForWinningText
        # 	text_far _MoneyForWinningText

        # 	text_end

        # 

        # LABEL: TrainerDefeatedText
        # 	text_far _TrainerDefeatedText

        # 	text_end

        # 

        # LABEL: PlayBattleVictoryMusic
        # Stack operation: push af
        self.A = SFX_STOP_ALL_MUSIC
        # 	ld [wNewSoundID], a

        # self.PlaySoundWaitForCurrent()
        self.C = BANK(Music_DefeatedTrainer)
        # Stack operation: pop af
        # self.PlayMusic()
        # Jump to Delay3
        # 

        # LABEL: HandlePlayerMonFainted
        self.A = 1
        # 	ld [wInHandlePlayerMonFainted], a

        # self.RemoveFaintedPlayerMon()
        # self.AnyPartyAlive()  #  test if any more mons are alive
        self.A = self.D
        self.A = self.A & self.A
        # Jump to z, HandlePlayerBlackOut
        self.HL = wEnemyMonHP
        self.A = [hli]
        self.A = self.A | [HL]  #  is enemy mon's HP 0?
        # Jump to nz, .doUseNextMonDialogue  #  if not, jump
        # ; the enemy mon has 0 HP

        # self.FaintEnemyPokemon()
        self.A = [wIsInBattle]
        self.A = (self.A - 1) & 0xFF
        # 	ret z            ; if wild encounter, battle is over

        # self.AnyEnemyPokemonAliveCheck()
        # Jump to z, TrainerBattleVictory
        # .doUseNextMonDialogue

        # self.DoUseNextMonDialogue()
        # 	ret c ; return if the player ran from battle

        # self.ChooseNextMon()
        # Jump to nz, MainInBattleLoop  #  if the enemy mon has more than 0 HP, go back to battle loop
        # ; the enemy mon has 0 HP

        self.A = 0x1
        # 	ld [wActionResultOrTookBattleTurn], a

        # self.ReplaceFaintedEnemyMon()
        # Jump to z, EnemyRan  #  if enemy ran from battle rather than sending out another mon, jump
        self.A = 0
        # 	ld [wActionResultOrTookBattleTurn], a

        # Jump to MainInBattleLoop
        # 

        # ; resets flags, slides mon's pic down, plays cry, and prints fainted message

        # LABEL: RemoveFaintedPlayerMon
        self.A = [wPlayerMonNumber]
        self.C = self.A
        self.HL = wPartyGainExpFlags
        self.B = FLAG_RESET
        # 	predef FlagActionPredef ; clear gain exp flag for fainted mon

        self.HL = wEnemyBattleStatus1
        # 	res ATTACKING_MULTIPLE_TIMES, [hl]

        self.A = [wLowHealthAlarm]
        # 	bit BIT_LOW_HEALTH_ALARM, a

        # Jump to z, .skipWaitForSound
        self.A = DISABLE_LOW_HEALTH_ALARM
        # 	ld [wLowHealthAlarm], a

        # self.WaitForSoundToFinish()
        # .skipWaitForSound

        # ; a is 0, so this zeroes the enemy's accumulated damage.

        self.HL = wEnemyBideAccumulatedDamage
        # 	ld [hli], a

        # 	ld [hl], a

        # 	ld [wBattleMonStatus], a

        # self.ReadPlayerMonCurHPAndStatus()
        # 	hlcoord 9, 7

        # 	lb bc, 5, 11

        # self.ClearScreenArea()
        # 	hlcoord 1, 10

        # 	decoord 1, 11

        # self.SlideDownFaintedMonPic()
        self.A = 0x1
        # 	ld [wBattleResult], a

        # 

        # ; When the player mon and enemy mon faint at the same time and the fact that the

        # ; enemy mon has fainted is detected first (e.g. when the player mon knocks out

        # ; the enemy mon using a move with recoil and faints due to the recoil), don't

        # ; play the player mon's cry or show the "[player mon] fainted!" message.

        self.A = [wInHandlePlayerMonFainted]
        self.A = self.A & self.A  #  was this called by HandleEnemyMonFainted?
        # 	ret z ; if so, return

        # 

        self.A = [wBattleMonSpecies]
        # self.PlayCry()
        self.HL = PlayerMonFaintedText
        # Jump to PrintText
        # 

        # LABEL: PlayerMonFaintedText
        # 	text_far _PlayerMonFaintedText

        # 	text_end

        # 

        # ; asks if you want to use next mon

        # ; stores whether you ran in C flag

        # LABEL: DoUseNextMonDialogue
        # self.PrintEmptyString()
        # self.SaveScreenTilesToBuffer1()
        self.A = [wIsInBattle]
        self.A = self.A & self.A
        self.A = (self.A - 1) & 0xFF
        # 	ret nz ; return if it's a trainer battle

        self.HL = UseNextMonText
        # self.PrintText()
        # .displayYesNoBox

        # 	hlcoord 13, 9

        # 	lb bc, 10, 14

        self.A = TWO_OPTION_MENU
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        self.A = [wMenuExitMethod]
        # Compare A with CHOSE_SECOND_ITEM  #  did the player choose NO?
        # Jump to z, .tryRunning  #  if the player chose NO, try running
        self.A = self.A & self.A  #  reset carry
        return
        # .tryRunning

        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to z, .displayYesNoBox  #  xxx when does this happen?
        self.HL = wPartyMon1Speed
        self.DE = wEnemyMonSpeed
        # Jump to TryRunningFromBattle
        # 

        # LABEL: UseNextMonText
        # 	text_far _UseNextMonText

        # 	text_end

        # 

        # ; choose next player mon to send out

        # ; stores whether enemy mon has no HP left in Z flag

        # LABEL: ChooseNextMon
        self.A = BATTLE_PARTY_MENU
        # 	ld [wPartyMenuTypeOrMessageID], a

        # self.DisplayPartyMenu()
        # .checkIfMonChosen

        # Jump to nc, .monChosen
        # .goBackToPartyMenu

        # self.GoBackToPartyMenu()
        # Jump to .checkIfMonChosen
        # .monChosen

        # self.HasMonFainted()
        # Jump to z, .goBackToPartyMenu  #  if mon fainted, you have to choose another
        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # Jump to nz, .notLinkBattle
        self.A = (self.A + 1) & 0xFF  #  1
        # 	ld [wActionResultOrTookBattleTurn], a

        # self.LinkBattleExchangeData()
        # .notLinkBattle

        self.A = 0
        # 	ld [wActionResultOrTookBattleTurn], a

        # self.ClearSprites()
        self.A = [wWhichPokemon]
        # 	ld [wPlayerMonNumber], a

        self.C = self.A
        self.HL = wPartyGainExpFlags
        self.B = FLAG_SET
        # Stack operation: push bc
        # 	predef FlagActionPredef

        # Stack operation: pop bc
        self.HL = wPartyFoughtCurrentEnemyFlags
        # 	predef FlagActionPredef

        # self.LoadBattleMonFromParty()
        # self.GBPalWhiteOut()
        # self.LoadHudTilePatterns()
        # self.LoadScreenTilesFromBuffer1()
        # self.RunDefaultPaletteCommand()
        # self.GBPalNormal()
        # self.SendOutMon()
        self.HL = wEnemyMonHP
        self.A = [hli]
        self.A = self.A | [HL]
        return
        # 

        # ; called when player is out of usable mons.

        # ; prints appropriate lose message, sets carry flag if player blacked out (special case for initial rival fight)

        # LABEL: HandlePlayerBlackOut
        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # Jump to z, .notRival1Battle
        self.A = [wCurOpponent]
        # Compare A with OPP_RIVAL1
        # Jump to nz, .notRival1Battle
        # 	hlcoord 0, 0  ; rival 1 battle

        # 	lb bc, 8, 21

        # self.ClearScreenArea()
        # self.ScrollTrainerPicAfterBattle()
        self.C = 40
        # self.DelayFrames()
        self.HL = Rival1WinText
        # self.PrintText()
        self.A = [wCurMap]
        # Compare A with OAKS_LAB
        # 	ret z            ; starter battle in oak's lab: don't black out

        # .notRival1Battle

        self.B = SET_PAL_BATTLE_BLACK
        # self.RunPaletteCommand()
        self.HL = PlayerBlackedOutText2
        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # Jump to nz, .noLinkBattle
        self.HL = LinkBattleLostText
        # .noLinkBattle

        # self.PrintText()
        self.A = [wStatusFlags6]
        # 	res BIT_ALWAYS_ON_BIKE, a

        # 	ld [wStatusFlags6], a

        # self.ClearScreen()
        # 	scf

        return
        # 

        # LABEL: Rival1WinText
        # 	text_far _Rival1WinText

        # 	text_end

        # 

        # LABEL: PlayerBlackedOutText2
        # 	text_far _PlayerBlackedOutText2

        # 	text_end

        # 

        # LABEL: LinkBattleLostText
        # 	text_far _LinkBattleLostText

        # 	text_end

        # 

        # ; slides pic of fainted mon downwards until it disappears

        # ; bug: when this is called, [hAutoBGTransferEnabled] is non-zero, so there is screen tearing

        # LABEL: SlideDownFaintedMonPic
        self.A = [wStatusFlags5]
        # Stack operation: push af
        # 	set BIT_NO_TEXT_DELAY, a

        # 	ld [wStatusFlags5], a

        self.B = 7  #  number of times to slide
        # .slideStepLoop ; each iteration, the mon is slid down one row

        # Stack operation: push bc
        # Stack operation: push de
        # Stack operation: push hl
        self.B = 6  #  number of rows
        # .rowLoop

        # Stack operation: push bc
        # Stack operation: push hl
        # Stack operation: push de
        self.BC = 0x7
        # self.CopyData()
        # Stack operation: pop de
        # Stack operation: pop hl
        self.BC = 0x-SCREEN_WIDT
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: push hl
        self.H = self.D
        self.L = self.E
        self.HL = (self.HL + BC) & 0xFF
        self.D = self.H
        self.E = self.L
        # Stack operation: pop hl
        # Stack operation: pop bc
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .rowLoop
        self.BC = 0xSCREEN_WIDT
        self.HL = (self.HL + BC) & 0xFF
        self.DE = SevenSpacesText
        # self.PlaceString()
        self.C = 2
        # self.DelayFrames()
        # Stack operation: pop hl
        # Stack operation: pop de
        # Stack operation: pop bc
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .slideStepLoop
        # Stack operation: pop af
        # 	ld [wStatusFlags5], a

        return
        # 

        # LABEL: SevenSpacesText
        # 	db "       @"

        # 

        # ; slides the player or enemy trainer off screen

        # ; a is the number of tiles to slide it horizontally (always 9 for the player trainer or 8 for the enemy trainer)

        # ; if a is 8, the slide is to the right, else it is to the left

        # ; bug: when this is called, [hAutoBGTransferEnabled] is non-zero, so there is screen tearing

        # LABEL: SlideTrainerPicOffScreen
        # 	ldh [hSlideAmount], a

        self.C = self.A
        # .slideStepLoop ; each iteration, the trainer pic is slid one tile left/right

        # Stack operation: push bc
        # Stack operation: push hl
        self.B = 7  #  number of rows
        # .rowLoop

        # Stack operation: push hl
        # 	ldh a, [hSlideAmount]

        self.C = self.A
        # .columnLoop

        # 	ldh a, [hSlideAmount]

        # Compare A with 8
        # Jump to z, .slideRight
        # .slideLeft ; slide player sprite off screen

        self.A = [hld]
        # 	ld [hli], a

        self.HL = (self.HL + 1) & 0xFF
        # Jump to .nextColumn
        # .slideRight ; slide enemy trainer sprite off screen

        self.A = [hli]
        # 	ld [hld], a

        self.HL = (self.HL - 1) & 0xFF
        # .nextColumn

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .columnLoop
        # Stack operation: pop hl
        self.DE = 0xSCREEN_WIDT
        self.HL = (self.HL + DE) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .rowLoop
        self.C = 2
        # self.DelayFrames()
        # Stack operation: pop hl
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .slideStepLoop
        return
        # 

        # ; send out a trainer's mon

        # LABEL: EnemySendOut
        self.HL = wPartyGainExpFlags
        self.A = 0
        # 	ld [hl], a

        self.A = [wPlayerMonNumber]
        self.C = self.A
        self.B = FLAG_SET
        # Stack operation: push bc
        # 	predef FlagActionPredef

        self.HL = wPartyFoughtCurrentEnemyFlags
        self.A = 0
        # 	ld [hl], a

        # Stack operation: pop bc
        # 	predef FlagActionPredef

        # 

        # ; don't change wPartyGainExpFlags or wPartyFoughtCurrentEnemyFlags

        # LABEL: EnemySendOutFirstMon
        self.A = 0
        self.HL = wEnemyStatsToDouble  #  clear enemy statuses
        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hl], a

        # 	ld [wEnemyDisabledMove], a

        # 	ld [wEnemyDisabledMoveNumber], a

        # 	ld [wEnemyMonMinimized], a

        self.HL = wPlayerUsedMove
        # 	ld [hli], a

        # 	ld [hl], a

        self.A = (self.A - 1) & 0xFF
        # 	ld [wAICount], a

        self.HL = wPlayerBattleStatus1
        # 	res USING_TRAPPING_MOVE, [hl]

        # 	hlcoord 18, 0

        self.A = 8
        # self.SlideTrainerPicOffScreen()
        # self.PrintEmptyString()
        # self.SaveScreenTilesToBuffer1()
        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # Jump to nz, .next
        self.A = [wSerialExchangeNybbleReceiveData]
        self.A = (self.A - 4) & 0xFF
        # 	ld [wWhichPokemon], a

        # Jump to .next3
        # .next

        self.B = 0xff
        # .next2

        self.B = (self.B + 1) & 0xFF
        self.A = [wEnemyMonPartyPos]
        # Compare A with b
        # Jump to z, .next2
        self.HL = wEnemyMon1
        self.A = self.B
        # 	ld [wWhichPokemon], a

        # Stack operation: push bc
        self.BC = wEnemyMon2 - wEnemyMon1
        # self.AddNTimes()
        # Stack operation: pop bc
        self.HL = (self.HL + 1) & 0xFF
        self.A = [hli]
        self.C = self.A
        self.A = [hl]
        self.A = self.A | self.C
        # Jump to z, .next2
        # .next3

        self.A = [wWhichPokemon]
        self.HL = wEnemyMon1Level
        self.BC = wEnemyMon2 - wEnemyMon1
        # self.AddNTimes()
        self.A = [hl]
        # 	ld [wCurEnemyLevel], a

        self.A = [wWhichPokemon]
        self.A = (self.A + 1) & 0xFF
        self.HL = wEnemyPartyCount
        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # 	ld [wEnemyMonSpecies2], a

        # 	ld [wCurPartySpecies], a

        # self.LoadEnemyMonData()
        self.HL = wEnemyMonHP
        self.A = [hli]
        # 	ld [wLastSwitchInEnemyMonHP], a

        self.A = [hl]
        # 	ld [wLastSwitchInEnemyMonHP + 1], a

        self.A = 1
        # 	ld [wCurrentMenuItem], a

        self.A = [wFirstMonsNotOutYet]
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .next4
        self.A = [wPartyCount]
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .next4
        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # Jump to z, .next4
        self.A = [wOptions]
        # 	bit BIT_BATTLE_SHIFT, a

        # Jump to nz, .next4
        self.HL = TrainerAboutToUseText
        # self.PrintText()
        # 	hlcoord 0, 7

        # 	lb bc, 8, 1

        self.A = TWO_OPTION_MENU
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .next4
        self.A = BATTLE_PARTY_MENU
        # 	ld [wPartyMenuTypeOrMessageID], a

        # self.DisplayPartyMenu()
        # .next9

        self.A = 1
        # 	ld [wCurrentMenuItem], a

        # Jump to c, .next7
        self.HL = wPlayerMonNumber
        self.A = [wWhichPokemon]
        # Compare A with [hl]
        # Jump to nz, .next6
        self.HL = AlreadyOutText
        # self.PrintText()
        # .next8

        # self.GoBackToPartyMenu()
        # Jump to .next9
        # .next6

        # self.HasMonFainted()
        # Jump to z, .next8
        self.A = 0
        # 	ld [wCurrentMenuItem], a

        # .next7

        # self.GBPalWhiteOut()
        # self.LoadHudTilePatterns()
        # self.LoadScreenTilesFromBuffer1()
        # .next4

        # self.ClearSprites()
        # 	hlcoord 0, 0

        # 	lb bc, 4, 11

        # self.ClearScreenArea()
        self.B = SET_PAL_BATTLE
        # self.RunPaletteCommand()
        # self.GBPalNormal()
        self.HL = TrainerSentOutText
        # self.PrintText()
        self.A = [wEnemyMonSpecies2]
        # 	ld [wCurPartySpecies], a

        # 	ld [wCurSpecies], a

        # self.GetMonHeader()
        self.DE = vFrontPic
        # self.LoadMonFrontSprite()
        self.A = -$31
        # 	ldh [hStartTileID], a

        # 	hlcoord 15, 6

        # 	predef AnimateSendingOutMon

        self.A = [wEnemyMonSpecies2]
        # self.PlayCry()
        # self.DrawEnemyHUDAndHPBar()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # 	ret nz

        self.A = 0
        # 	ld [wPartyGainExpFlags], a

        # 	ld [wPartyFoughtCurrentEnemyFlags], a

        # self.SaveScreenTilesToBuffer1()
        # Jump to SwitchPlayerMon
        # 

        # LABEL: TrainerAboutToUseText
        # 	text_far _TrainerAboutToUseText

        # 	text_end

        # 

        # LABEL: TrainerSentOutText
        # 	text_far _TrainerSentOutText

        # 	text_end

        # 

        # ; tests if the player has any pokemon that are not fainted

        # ; sets d = 0 if all fainted, d != 0 if some mons are still alive

        # LABEL: AnyPartyAlive:
        self.A = [wPartyCount]
        self.E = self.A
        self.A = 0
        self.HL = wPartyMon1HP
        self.BC = wPartyMon2 - wPartyMon1 - 1
        # .partyMonsLoop

        self.A = self.A | [HL]
        self.HL = (self.HL + 1) & 0xFF
        self.A = self.A | [HL]
        self.HL = (self.HL + BC) & 0xFF
        self.E = (self.E - 1) & 0xFF
        # Jump to nz, .partyMonsLoop
        self.D = self.A
        return
        # 

        # ; tests if player mon has fainted

        # ; stores whether mon has fainted in Z flag

        # LABEL: HasMonFainted
        self.A = [wWhichPokemon]
        self.HL = wPartyMon1HP
        self.BC = wPartyMon2 - wPartyMon1
        # self.AddNTimes()
        self.A = [hli]
        self.A = self.A | [HL]
        # 	ret nz

        self.A = [wFirstMonsNotOutYet]
        self.A = self.A & self.A
        # Jump to nz, .done
        self.HL = NoWillText
        # self.PrintText()
        # .done

        self.A = 0
        return
        # 

        # LABEL: NoWillText
        # 	text_far _NoWillText

        # 	text_end

        # 

        # ; try to run from battle (hl = player speed, de = enemy speed)

        # ; stores whether the attempt was successful in carry flag

        # LABEL: TryRunningFromBattle
        # self.IsGhostBattle()
        # Jump to z, .canEscape  #  jump if it's a ghost battle
        self.A = [wBattleType]
        # Compare A with BATTLE_TYPE_SAFARI
        # Jump to z, .canEscape  #  jump if it's a safari battle
        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # Jump to z, .canEscape
        self.A = [wIsInBattle]
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .trainerBattle  #  jump if it's a trainer battle
        self.A = [wNumRunAttempts]
        self.A = (self.A + 1) & 0xFF
        # 	ld [wNumRunAttempts], a

        self.A = [hli]
        # 	ldh [hMultiplicand + 1], a

        self.A = [hl]
        # 	ldh [hMultiplicand + 2], a

        self.A = [de]
        # 	ldh [hEnemySpeed], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        # 	ldh [hEnemySpeed + 1], a

        # self.LoadScreenTilesFromBuffer1()
        self.DE = hMultiplicand + 1
        self.HL = hEnemySpeed
        self.C = 2
        # self.StringCmp()
        # Jump to nc, .canEscape  #  jump if player speed greater than enemy speed
        self.A = 0
        # 	ldh [hMultiplicand], a

        self.A = 32
        # 	ldh [hMultiplier], a

        # self.Multiply()  #  multiply player speed by 32
        # 	ldh a, [hProduct + 2]

        # 	ldh [hDividend], a

        # 	ldh a, [hProduct + 3]

        # 	ldh [hDividend + 1], a

        # 	ldh a, [hEnemySpeed]

        self.B = self.A
        # 	ldh a, [hEnemySpeed + 1]

        # ; divide enemy speed by 4

        # 	srl b

        # 	rr a

        # 	srl b

        # 	rr a

        self.A = self.A & self.A
        # Jump to z, .canEscape  #  jump if enemy speed divided by 4, mod 256 is 0
        # 	ldh [hDivisor], a ; ((enemy speed / 4) % 256)

        self.B = 0x2
        # self.Divide()  #  divide (player speed * 32) by ((enemy speed / 4) % 256)
        # 	ldh a, [hQuotient + 2]

        self.A = self.A & self.A  #  is the quotient greater than 256?
        # Jump to nz, .canEscape  #  if so, the player can escape
        self.A = [wNumRunAttempts]
        self.C = self.A
        # ; add 30 to the quotient for each run attempt

        # .loop

        self.C = (self.C - 1) & 0xFF
        # Jump to z, .compareWithRandomValue
        self.B = 30
        # 	ldh a, [hQuotient + 3]

        # 	add b

        # 	ldh [hQuotient + 3], a

        # Jump to c, .canEscape
        # Jump to .loop
        # .compareWithRandomValue

        # self.BattleRandom()
        self.B = self.A
        # 	ldh a, [hQuotient + 3]

        # Compare A with b
        # Jump to nc, .canEscape  #  if the random value was less than or equal to the quotient
        # 	                  ; plus 30 times the number of attempts, the player can escape

        # ; can't escape

        self.A = 0x1
        # 	ld [wActionResultOrTookBattleTurn], a ; you lose your turn when you can't escape

        self.HL = CantEscapeText
        # Jump to .printCantEscapeOrNoRunningText
        # .trainerBattle

        self.HL = NoRunningText
        # .printCantEscapeOrNoRunningText

        # self.PrintText()
        self.A = 1
        # 	ld [wForcePlayerToChooseMon], a

        # self.SaveScreenTilesToBuffer1()
        self.A = self.A & self.A  #  reset carry
        return
        # .canEscape

        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        self.A = 0x2
        # Jump to nz, .playSound
        # ; link battle

        # self.SaveScreenTilesToBuffer1()
        self.A = 0
        # 	ld [wActionResultOrTookBattleTurn], a

        self.A = LINKBATTLE_RUN
        # 	ld [wPlayerMoveListIndex], a

        # self.LinkBattleExchangeData()
        # self.LoadScreenTilesFromBuffer1()
        self.A = [wSerialExchangeNybbleReceiveData]
        # Compare A with LINKBATTLE_RUN
        self.A = 0x2
        # Jump to z, .playSound
        self.A = (self.A - 1) & 0xFF
        # .playSound

        # 	ld [wBattleResult], a

        self.A = SFX_RUN
        # self.PlaySoundWaitForCurrent()
        self.HL = GotAwayText
        # self.PrintText()
        # self.WaitForSoundToFinish()
        # self.SaveScreenTilesToBuffer1()
        # 	scf ; set carry

        return
        # 

        # LABEL: CantEscapeText
        # 	text_far _CantEscapeText

        # 	text_end

        # 

        # LABEL: NoRunningText
        # 	text_far _NoRunningText

        # 	text_end

        # 

        # LABEL: GotAwayText
        # 	text_far _GotAwayText

        # 	text_end

        # 

        # ; copies from party data to battle mon data when sending out a new player mon

        # LABEL: LoadBattleMonFromParty
        self.A = [wWhichPokemon]
        self.BC = wPartyMon2 - wPartyMon1
        self.HL = wPartyMon1Species
        # self.AddNTimes()
        self.DE = wBattleMonSpecies
        self.BC = wBattleMonDVs - wBattleMonSpecies
        # self.CopyData()
        self.BC = wPartyMon1DVs - wPartyMon1OTID
        self.HL = (self.HL + BC) & 0xFF
        self.DE = wBattleMonDVs
        self.BC = wPartyMon1PP - wPartyMon1DVs
        # self.CopyData()
        self.DE = wBattleMonPP
        self.BC = NUM_MOVES
        # self.CopyData()
        self.DE = wBattleMonLevel
        self.BC = wBattleMonPP - wBattleMonLevel
        # self.CopyData()
        self.A = [wBattleMonSpecies2]
        # 	ld [wCurSpecies], a

        # self.GetMonHeader()
        self.HL = wPartyMonNicks
        self.A = [wPlayerMonNumber]
        # self.SkipFixedLengthTextEntries()
        self.DE = wBattleMonNick
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        self.HL = wBattleMonLevel
        self.DE = wPlayerMonUnmodifiedLevel  #  block of memory used for unmodified stats
        self.BC = 1 + NUM_STATS * 2
        # self.CopyData()
        # self.ApplyBurnAndParalysisPenaltiesToPlayer()
        # self.ApplyBadgeStatBoosts()
        self.A = 0x7  #  default stat modifier
        self.B = NUM_STAT_MODS
        self.HL = wPlayerMonAttackMod
        # .statModLoop

        # 	ld [hli], a

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .statModLoop
        return
        # 

        # ; copies from enemy party data to current enemy mon data when sending out a new enemy mon

        # LABEL: LoadEnemyMonFromParty
        self.A = [wWhichPokemon]
        self.BC = wEnemyMon2 - wEnemyMon1
        self.HL = wEnemyMons
        # self.AddNTimes()
        self.DE = wEnemyMonSpecies
        self.BC = wEnemyMonDVs - wEnemyMonSpecies
        # self.CopyData()
        self.BC = wEnemyMon1DVs - wEnemyMon1OTID
        self.HL = (self.HL + BC) & 0xFF
        self.DE = wEnemyMonDVs
        self.BC = wEnemyMon1PP - wEnemyMon1DVs
        # self.CopyData()
        self.DE = wEnemyMonPP
        self.BC = NUM_MOVES
        # self.CopyData()
        self.DE = wEnemyMonLevel
        self.BC = wEnemyMonPP - wEnemyMonLevel
        # self.CopyData()
        self.A = [wEnemyMonSpecies]
        # 	ld [wCurSpecies], a

        # self.GetMonHeader()
        self.HL = wEnemyMonNicks
        self.A = [wWhichPokemon]
        # self.SkipFixedLengthTextEntries()
        self.DE = wEnemyMonNick
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        self.HL = wEnemyMonLevel
        self.DE = wEnemyMonUnmodifiedLevel  #  block of memory used for unmodified stats
        self.BC = 1 + NUM_STATS * 2
        # self.CopyData()
        # self.ApplyBurnAndParalysisPenaltiesToEnemy()
        self.HL = wMonHBaseStats
        self.DE = wEnemyMonBaseStats
        self.B = NUM_STATS
        # .copyBaseStatsLoop

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .copyBaseStatsLoop
        self.A = 0x7  #  default stat modifier
        self.B = NUM_STAT_MODS
        self.HL = wEnemyMonStatMods
        # .statModLoop

        # 	ld [hli], a

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .statModLoop
        self.A = [wWhichPokemon]
        # 	ld [wEnemyMonPartyPos], a

        return
        # 

        # LABEL: SendOutMon
        # 	callfar PrintSendOutMonMessage

        self.HL = wEnemyMonHP
        self.A = [hli]
        self.A = self.A | [HL]  #  is enemy mon HP zero?
        # Jump to z, .skipDrawingEnemyHUDAndHPBar  #  if HP is zero, skip drawing the HUD and HP bar
        # self.DrawEnemyHUDAndHPBar()
        # .skipDrawingEnemyHUDAndHPBar

        # self.DrawPlayerHUDAndHPBar()
        # 	predef LoadMonBackPic

        self.A = 0
        # 	ldh [hStartTileID], a

        self.HL = wBattleAndStartSavedMenuItem
        # 	ld [hli], a

        # 	ld [hl], a

        # 	ld [wBoostExpByExpAll], a

        # 	ld [wDamageMultipliers], a

        # 	ld [wPlayerMoveNum], a

        self.HL = wPlayerUsedMove
        # 	ld [hli], a

        # 	ld [hl], a

        self.HL = wPlayerStatsToDouble
        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hl], a

        # 	ld [wPlayerDisabledMove], a

        # 	ld [wPlayerDisabledMoveNumber], a

        # 	ld [wPlayerMonMinimized], a

        self.B = SET_PAL_BATTLE
        # self.RunPaletteCommand()
        self.HL = wEnemyBattleStatus1
        # 	res USING_TRAPPING_MOVE, [hl]

        self.A = 0x1
        # 	ldh [hWhoseTurn], a

        self.A = POOF_ANIM
        # self.PlayMoveAnimation()
        # 	hlcoord 4, 11

        # 	predef AnimateSendingOutMon

        self.A = [wCurPartySpecies]
        # self.PlayCry()
        # self.PrintEmptyString()
        # Jump to SaveScreenTilesToBuffer1
        # 

        # ; show 2 stages of the player mon getting smaller before disappearing

        # LABEL: AnimateRetreatingPlayerMon
        # 	hlcoord 1, 5

        # 	lb bc, 7, 7

        # self.ClearScreenArea()
        # 	hlcoord 3, 7

        # 	lb bc, 5, 5

        self.A = 0
        # 	ld [wDownscaledMonSize], a

        # 	ldh [hBaseTileID], a

        # 	predef CopyDownscaledMonTiles

        self.C = 4
        # self.DelayFrames()
        # self..clearScreenArea()
        # 	hlcoord 4, 9

        # 	lb bc, 3, 3

        self.A = 1
        # 	ld [wDownscaledMonSize], a

        self.A = 0
        # 	ldh [hBaseTileID], a

        # 	predef CopyDownscaledMonTiles

        # self.Delay3()
        # self..clearScreenArea()
        self.A = 0x4c
        # 	ldcoord_a 5, 11

        # .clearScreenArea

        # 	hlcoord 1, 5

        # 	lb bc, 7, 7

        # Jump to ClearScreenArea
        # 

        # ; Copies player's current pokemon's current HP and status into the party

        # ; struct data so it stays after battle or switching

        # LABEL: ReadPlayerMonCurHPAndStatus
        self.A = [wPlayerMonNumber]
        self.HL = wPartyMon1HP
        self.BC = wPartyMon2 - wPartyMon1
        # self.AddNTimes()
        self.D = self.H
        self.E = self.L
        self.HL = wBattleMonHP
        self.BC = 0x4  #  2 bytes HP, 1 byte unknown (unused?), 1 byte status
        # Jump to CopyData
        # 

        # LABEL: DrawHUDsAndHPBars
        # self.DrawPlayerHUDAndHPBar()
        # Jump to DrawEnemyHUDAndHPBar
        # 

        # LABEL: DrawPlayerHUDAndHPBar
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # 	hlcoord 9, 7

        # 	lb bc, 5, 11

        # self.ClearScreenArea()
        # 	callfar PlacePlayerHUDTiles

        # 	hlcoord 18, 9

        # 	ld [hl], $73

        self.DE = wBattleMonNick
        # 	hlcoord 10, 7

        # self.CenterMonName()
        # self.PlaceString()
        self.HL = wBattleMonSpecies
        self.DE = wLoadedMon
        self.BC = wBattleMonDVs - wBattleMonSpecies
        # self.CopyData()
        self.HL = wBattleMonLevel
        self.DE = wLoadedMonLevel
        self.BC = wBattleMonPP - wBattleMonLevel
        # self.CopyData()
        # 	hlcoord 14, 8

        # Stack operation: push hl
        self.HL = (self.HL + 1) & 0xFF
        self.DE = wLoadedMonStatus
        # self.PrintStatusConditionNotFainted()
        # Stack operation: pop hl
        # Jump to nz, .doNotPrintLevel
        # self.PrintLevel()
        # .doNotPrintLevel

        self.A = [wLoadedMonSpecies]
        # 	ld [wCurPartySpecies], a

        # 	hlcoord 10, 9

        # 	predef DrawHP

        self.A = 0x1
        # 	ldh [hAutoBGTransferEnabled], a

        self.HL = wPlayerHPBarColor
        # self.GetBattleHealthBarColor()
        self.HL = wBattleMonHP
        self.A = [hli]
        self.A = self.A | [HL]
        # Jump to z, .fainted
        self.A = [wLowHealthAlarmDisabled]
        self.A = self.A & self.A  #  has the alarm been disabled because the player has already won?
        # 	ret nz ; if so, return

        self.A = [wPlayerHPBarColor]
        # Compare A with HP_BAR_RED
        # Jump to z, .setLowHealthAlarm
        # .fainted

        self.HL = wLowHealthAlarm
        # 	bit BIT_LOW_HEALTH_ALARM, [hl]

        # 	ld [hl], 0

        # 	ret z

        self.A = 0
        # 	ld [wChannelSoundIDs + CHAN5], a

        return
        # .setLowHealthAlarm

        self.HL = wLowHealthAlarm
        # 	set BIT_LOW_HEALTH_ALARM, [hl]

        return
        # 

        # LABEL: DrawEnemyHUDAndHPBar
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # 	hlcoord 0, 0

        # 	lb bc, 4, 12

        # self.ClearScreenArea()
        # 	callfar PlaceEnemyHUDTiles

        self.DE = wEnemyMonNick
        # 	hlcoord 1, 0

        # self.CenterMonName()
        # self.PlaceString()
        # 	hlcoord 4, 1

        # Stack operation: push hl
        self.HL = (self.HL + 1) & 0xFF
        self.DE = wEnemyMonStatus
        # self.PrintStatusConditionNotFainted()
        # Stack operation: pop hl
        # Jump to nz, .skipPrintLevel  #  if the mon has a status condition, skip printing the level
        self.A = [wEnemyMonLevel]
        # 	ld [wLoadedMonLevel], a

        # self.PrintLevel()
        # .skipPrintLevel

        self.HL = wEnemyMonHP
        self.A = [hli]
        # 	ldh [hMultiplicand + 1], a

        self.A = [hld]
        # 	ldh [hMultiplicand + 2], a

        self.A = self.A | [HL]  #  is current HP zero?
        # Jump to nz, .hpNonzero
        # ; current HP is 0

        # ; set variables for DrawHPBar

        self.C = self.A
        self.E = self.A
        self.D = 0x6
        # Jump to .drawHPBar
        # .hpNonzero

        self.A = 0
        # 	ldh [hMultiplicand], a

        self.A = 48
        # 	ldh [hMultiplier], a

        # self.Multiply()  #  multiply current HP by 48
        self.HL = wEnemyMonMaxHP
        self.A = [hli]
        self.B = self.A
        self.A = [hl]
        # 	ldh [hDivisor], a

        self.A = self.B
        self.A = self.A & self.A  #  is max HP > 255?
        # Jump to z, .doDivide
        # ; if max HP > 255, scale both (current HP * 48) and max HP by dividing by 4 so that max HP fits in one byte

        # ; (it needs to be one byte so it can be used as the divisor for the Divide function)

        # 	ldh a, [hDivisor]

        # 	srl b

        # 	rr a

        # 	srl b

        # 	rr a

        # 	ldh [hDivisor], a

        # 	ldh a, [hProduct + 2]

        self.B = self.A
        # 	srl b

        # 	ldh a, [hProduct + 3]

        # 	rr a

        # 	srl b

        # 	rr a

        # 	ldh [hProduct + 3], a

        self.A = self.B
        # 	ldh [hProduct + 2], a

        # .doDivide

        # 	ldh a, [hProduct + 2]

        # 	ldh [hDividend], a

        # 	ldh a, [hProduct + 3]

        # 	ldh [hDividend + 1], a

        self.A = 0x2
        self.B = self.A
        # self.Divide()  #  divide (current HP * 48) by max HP
        # 	ldh a, [hQuotient + 3]

        # ; set variables for DrawHPBar

        self.E = self.A
        self.A = 0x6
        self.D = self.A
        self.C = self.A
        # .drawHPBar

        self.A = 0
        # 	ld [wHPBarType], a

        # 	hlcoord 2, 2

        # self.DrawHPBar()
        self.A = 0x1
        # 	ldh [hAutoBGTransferEnabled], a

        self.HL = wEnemyHPBarColor
        # 

        # LABEL: GetBattleHealthBarColor
        self.B = [hl]
        # self.GetHealthBarColor()
        self.A = [hl]
        # Compare A with b
        # 	ret z

        self.B = SET_PAL_BATTLE
        # Jump to RunPaletteCommand
        # 

        # ; center's mon's name on the battle screen

        # ; if the name is 1 or 2 letters long, it is printed 2 spaces more to the right than usual

        # ; (i.e. for names longer than 4 letters)

        # ; if the name is 3 or 4 letters long, it is printed 1 space more to the right than usual

        # ; (i.e. for names longer than 4 letters)

        # LABEL: CenterMonName
        # Stack operation: push de
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.B = 0x2
        # .loop

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        # Compare A with "@"
        # Jump to z, .done
        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        # Compare A with "@"
        # Jump to z, .done
        self.HL = (self.HL - 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        # .done

        # Stack operation: pop de
        return
        # 

        # LABEL: DisplayBattleMenu:
        # self.LoadScreenTilesFromBuffer1()  #  restore saved screen
        self.A = [wBattleType]
        self.A = self.A & self.A
        # Jump to nz, .nonstandardbattle
        # self.DrawHUDsAndHPBars()
        # self.PrintEmptyString()
        # self.SaveScreenTilesToBuffer1()
        # .nonstandardbattle

        self.A = [wBattleType]
        # Compare A with BATTLE_TYPE_SAFARI
        self.A = BATTLE_MENU_TEMPLATE
        # Jump to nz, .menuselected
        self.A = SAFARI_BATTLE_MENU_TEMPLATE
        # .menuselected

        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        #  ; handle menu input if it's not the old man tutorial

        self.A = [wBattleType]
        # 	ASSERT BATTLE_TYPE_OLD_MAN == 1

        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .handleBattleMenuInput
        # ; the following happens for the old man tutorial

        # 	; Temporarily save the player name in wLinkEnemyTrainerName.

        # 	; Since wLinkEnemyTrainerName == wGrassRate, this affects wild encounters.

        # 	; The wGrassRate byte and following wGrassMons buffer are supposed

        # 	; to get overwritten when entering a map with wild Pokémon,

        # 	; but an oversight prevents this in Cinnabar and Route 21,

        # 	; so the infamous MissingNo. glitch can show up.

        self.HL = wPlayerName
        self.DE = wLinkEnemyTrainerName
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        self.HL = .oldManName
        self.DE = wPlayerName
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        # ; the following simulates the keystrokes by drawing menus on screen

        # 	hlcoord 9, 14

        # 	ld [hl], "▶"

        self.C = 80
        # self.DelayFrames()
        # 	ld [hl], " "

        # 	hlcoord 9, 16

        # 	ld [hl], "▶"

        self.C = 50
        # self.DelayFrames()
        # 	ld [hl], "▷"

        self.A = 0x2  #  select the "ITEM" menu
        # Jump to .upperLeftMenuItemWasNotSelected
        # .oldManName

        # 	db "OLD MAN@"

        # .handleBattleMenuInput

        self.A = [wBattleAndStartSavedMenuItem]
        # 	ld [wCurrentMenuItem], a

        # 	ld [wLastMenuItem], a

        self.A = (self.A - 2) & 0xFF  #  check if the cursor is in the left column
        # Jump to c, .leftColumn
        # ; cursor is in the right column

        # 	ld [wCurrentMenuItem], a

        # 	ld [wLastMenuItem], a

        # Jump to .rightColumn
        # .leftColumn ; put cursor in left column of menu

        self.A = [wBattleType]
        # Compare A with BATTLE_TYPE_SAFARI
        self.A = " "
        # Jump to z, .safariLeftColumn
        # ; put cursor in left column for normal battle menu (i.e. when it's not a Safari battle)

        # 	ldcoord_a 15, 14 ; clear upper cursor position in right column

        # 	ldcoord_a 15, 16 ; clear lower cursor position in right column

        self.B = 0x9  #  top menu item X
        # Jump to .leftColumn_WaitForInput
        # .safariLeftColumn

        # 	ldcoord_a 13, 14

        # 	ldcoord_a 13, 16

        # 	hlcoord 7, 14

        self.DE = wNumSafariBalls
        # 	lb bc, 1, 2

        # self.PrintNumber()
        self.B = 0x1  #  top menu item X
        # .leftColumn_WaitForInput

        self.HL = wTopMenuItemY
        self.A = 0xe
        # 	ld [hli], a ; wTopMenuItemY

        self.A = self.B
        # 	ld [hli], a ; wTopMenuItemX

        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.A = 0x1
        # 	ld [hli], a ; wMaxMenuItem

        # 	ld [hl], PAD_RIGHT | PAD_A ; wMenuWatchedKeys

        # self.HandleMenuInput()
        # 	bit B_PAD_RIGHT, a

        # Jump to nz, .rightColumn
        # Jump to .AButtonPressed  #  the A button was pressed
        # .rightColumn ; put cursor in right column of menu

        self.A = [wBattleType]
        # Compare A with BATTLE_TYPE_SAFARI
        self.A = " "
        # Jump to z, .safariRightColumn
        # ; put cursor in right column for normal battle menu (i.e. when it's not a Safari battle)

        # 	ldcoord_a 9, 14 ; clear upper cursor position in left column

        # 	ldcoord_a 9, 16 ; clear lower cursor position in left column

        self.B = 0xf  #  top menu item X
        # Jump to .rightColumn_WaitForInput
        # .safariRightColumn

        # 	ldcoord_a 1, 14 ; clear upper cursor position in left column

        # 	ldcoord_a 1, 16 ; clear lower cursor position in left column

        # 	hlcoord 7, 14

        self.DE = wNumSafariBalls
        # 	lb bc, 1, 2

        # self.PrintNumber()
        self.B = 0xd  #  top menu item X
        # .rightColumn_WaitForInput

        self.HL = wTopMenuItemY
        self.A = 0xe
        # 	ld [hli], a ; wTopMenuItemY

        self.A = self.B
        # 	ld [hli], a ; wTopMenuItemX

        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.A = 0x1
        # 	ld [hli], a ; wMaxMenuItem

        self.A = PAD_LEFT | PAD_A
        # 	ld [hli], a ; wMenuWatchedKeys

        # self.HandleMenuInput()
        # 	bit B_PAD_LEFT, a

        # Jump to nz, .leftColumn  #  if left was pressed, jump
        self.A = [wCurrentMenuItem]
        # 	add $2 ; if we're in the right column, the actual id is +2

        # 	ld [wCurrentMenuItem], a

        # .AButtonPressed

        # self.PlaceUnfilledArrowMenuCursor()
        self.A = [wBattleType]
        # Compare A with BATTLE_TYPE_SAFARI
        self.A = [wCurrentMenuItem]
        # 	ld [wBattleAndStartSavedMenuItem], a

        # Jump to z, .handleMenuSelection
        # ; not Safari battle

        # ; swap the IDs of the item menu and party menu (this is probably because they swapped the positions

        # ; of these menu items in first generation English versions)

        # Compare A with $1  #  was the item menu selected?
        # Jump to nz, .notItemMenu
        # ; item menu was selected

        self.A = (self.A + 1) & 0xFF  #  increment a to 2
        # Jump to .handleMenuSelection
        # .notItemMenu

        # Compare A with $2  #  was the party menu selected?
        # Jump to nz, .handleMenuSelection
        # ; party menu selected

        self.A = (self.A - 1) & 0xFF  #  decrement a to 1
        # .handleMenuSelection

        self.A = self.A & self.A
        # Jump to nz, .upperLeftMenuItemWasNotSelected
        # ; the upper left menu item was selected

        self.A = [wBattleType]
        # Compare A with BATTLE_TYPE_SAFARI
        # Jump to z, .throwSafariBallWasSelected
        # ; the "FIGHT" menu was selected

        self.A = 0
        # 	ld [wNumRunAttempts], a

        # Jump to LoadScreenTilesFromBuffer1  #  restore saved screen and return
        # .throwSafariBallWasSelected

        self.A = SAFARI_BALL
        # 	ld [wCurItem], a

        # Jump to UseBagItem
        # 

        # .upperLeftMenuItemWasNotSelected ; a menu item other than the upper left item was selected

        # Compare A with $2
        # Jump to nz, PartyMenuOrRockOrRun
        # 

        # ; either the bag (normal battle) or bait (safari battle) was selected

        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # Jump to nz, .notLinkBattle
        # 

        # ; can't use items in link battles

        self.HL = ItemsCantBeUsedHereText
        # self.PrintText()
        # Jump to DisplayBattleMenu
        # 

        # .notLinkBattle

        # self.SaveScreenTilesToBuffer2()
        self.A = [wBattleType]
        # Compare A with BATTLE_TYPE_SAFARI
        # Jump to nz, BagWasSelected
        # 

        # ; bait was selected

        self.A = SAFARI_BAIT
        # 	ld [wCurItem], a

        # Jump to UseBagItem
        # 

        # LABEL: BagWasSelected
        # self.LoadScreenTilesFromBuffer1()
        self.A = [wBattleType]
        self.A = self.A & self.A  #  is it a normal battle?
        # Jump to nz, .next
        # 

        # ; normal battle

        # self.DrawHUDsAndHPBars()
        # .next

        self.A = [wBattleType]
        self.A = (self.A - 1) & 0xFF  #  is it the old man tutorial?
        # Jump to nz, DisplayPlayerBag  #  no, it is a normal battle
        self.HL = OldManItemList
        self.A = self.L
        # 	ld [wListPointer], a

        self.A = self.H
        # 	ld [wListPointer + 1], a

        # Jump to DisplayBagMenu
        # 

        # LABEL: OldManItemList
        # 	db 1 ; # items

        # 	db POKE_BALL, 50

        # 	db -1 ; end

        # 

        # LABEL: DisplayPlayerBag
        # 	; get the pointer to player's bag when in a normal battle

        self.HL = wNumBagItems
        self.A = self.L
        # 	ld [wListPointer], a

        self.A = self.H
        # 	ld [wListPointer + 1], a

        # 

        # LABEL: DisplayBagMenu
        self.A = 0
        # 	ld [wPrintItemPrices], a

        self.A = ITEMLISTMENU
        # 	ld [wListMenuID], a

        self.A = [wBagSavedMenuItem]
        # 	ld [wCurrentMenuItem], a

        # self.DisplayListMenuID()
        self.A = [wCurrentMenuItem]
        # 	ld [wBagSavedMenuItem], a

        self.A = 0x0
        # 	ld [wMenuWatchMovingOutOfBounds], a

        # 	ld [wMenuItemToSwap], a

        # Jump to c, DisplayBattleMenu  #  go back to battle menu if an item was not selected
        # 

        # LABEL: UseBagItem
        # 	; either use an item from the bag or use a safari zone item

        self.A = [wCurItem]
        # 	ld [wNamedObjectIndex], a

        # self.GetItemName()
        # self.CopyToStringBuffer()
        self.A = 0
        # 	ld [wPseudoItemID], a

        # self.UseItem()
        # self.LoadHudTilePatterns()
        # self.ClearSprites()
        self.A = 0
        # 	ld [wCurrentMenuItem], a

        self.A = [wBattleType]
        # Compare A with BATTLE_TYPE_SAFARI
        # Jump to z, .checkIfMonCaptured
        # 

        self.A = [wActionResultOrTookBattleTurn]
        self.A = self.A & self.A  #  was the item used successfully?
        # Jump to z, BagWasSelected  #  if not, go back to the bag menu
        # 

        self.A = [wPlayerBattleStatus1]
        # 	bit USING_TRAPPING_MOVE, a ; is the player using a multi-turn move like wrap?

        # Jump to z, .checkIfMonCaptured
        self.HL = wPlayerNumAttacksLeft
        # 	dec [hl]

        # Jump to nz, .checkIfMonCaptured
        self.HL = wPlayerBattleStatus1
        # 	res USING_TRAPPING_MOVE, [hl] ; not using multi-turn move any more

        # 

        # .checkIfMonCaptured

        self.A = [wCapturedMonSpecies]
        self.A = self.A & self.A  #  was the enemy mon captured with a ball?
        # Jump to nz, .returnAfterCapturingMon
        # 

        self.A = [wBattleType]
        # Compare A with BATTLE_TYPE_SAFARI
        # Jump to z, .returnAfterUsingItem_NoCapture
        # ; not a safari battle

        # self.LoadScreenTilesFromBuffer1()
        # self.DrawHUDsAndHPBars()
        # self.Delay3()
        # .returnAfterUsingItem_NoCapture

        # 

        # self.GBPalNormal()
        self.A = self.A & self.A  #  reset carry
        return
        # 

        # .returnAfterCapturingMon

        # self.GBPalNormal()
        self.A = 0
        # 	ld [wCapturedMonSpecies], a

        self.A = 0x2
        # 	ld [wBattleResult], a

        # 	scf ; set carry

        return
        # 

        # LABEL: ItemsCantBeUsedHereText
        # 	text_far _ItemsCantBeUsedHereText

        # 	text_end

        # 

        # LABEL: PartyMenuOrRockOrRun
        self.A = (self.A - 1) & 0xFF  #  was Run selected?
        # Jump to nz, BattleMenu_RunWasSelected
        # ; party menu or rock was selected

        # self.SaveScreenTilesToBuffer2()
        self.A = [wBattleType]
        # Compare A with BATTLE_TYPE_SAFARI
        # Jump to nz, .partyMenuWasSelected
        # ; safari battle

        self.A = SAFARI_ROCK
        # 	ld [wCurItem], a

        # Jump to UseBagItem
        # .partyMenuWasSelected

        # self.LoadScreenTilesFromBuffer1()
        self.A = 0  #  NORMAL_PARTY_MENU
        # 	ld [wPartyMenuTypeOrMessageID], a

        # 	ld [wMenuItemToSwap], a

        # self.DisplayPartyMenu()
        # .checkIfPartyMonWasSelected

        # Jump to nc, .partyMonWasSelected  #  if a party mon was selected, jump, else we quit the party menu
        # .quitPartyMenu

        # self.ClearSprites()
        # self.GBPalWhiteOut()
        # self.LoadHudTilePatterns()
        # self.LoadScreenTilesFromBuffer2()
        # self.RunDefaultPaletteCommand()
        # self.GBPalNormal()
        # Jump to DisplayBattleMenu
        # .partyMonDeselected

        # 	hlcoord 11, 11

        self.BC = 6 * SCREEN_WIDTH + 9
        self.A = " "
        # self.FillMemory()
        self.A = 0  #  NORMAL_PARTY_MENU
        # 	ld [wPartyMenuTypeOrMessageID], a

        # self.GoBackToPartyMenu()
        # Jump to .checkIfPartyMonWasSelected
        # .partyMonWasSelected

        self.A = SWITCH_STATS_CANCEL_MENU_TEMPLATE
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        self.HL = wTopMenuItemY
        self.A = 0xc
        # 	ld [hli], a ; wTopMenuItemY

        # 	ld [hli], a ; wTopMenuItemX

        self.A = 0
        # 	ld [hli], a ; wCurrentMenuItem

        self.HL = (self.HL + 1) & 0xFF
        self.A = 0x2
        # 	ld [hli], a ; wMaxMenuItem

        self.A = PAD_B | PAD_A
        # 	ld [hli], a ; wMenuWatchedKeys

        self.A = 0
        # 	ld [hl], a ; wLastMenuItem

        # self.HandleMenuInput()
        # 	bit B_PAD_B, a

        # Jump to nz, .partyMonDeselected  #  if B was pressed, jump
        # ; A was pressed

        # self.PlaceUnfilledArrowMenuCursor()
        self.A = [wCurrentMenuItem]
        # Compare A with $2  #  was Cancel selected?
        # Jump to z, .quitPartyMenu  #  if so, quit the party menu entirely
        self.A = self.A & self.A  #  was Switch selected?
        # Jump to z, .switchMon  #  if so, jump
        # ; Stats was selected

        self.A = 0  #  PLAYER_PARTY_DATA
        # 	ld [wMonDataLocation], a

        self.HL = wPartyMon1
        # self.ClearSprites()
        # ; display the two status screens

        # 	predef StatusScreen

        # 	predef StatusScreen2

        # ; now we need to reload the enemy mon pic

        self.A = [wEnemyBattleStatus2]
        # 	bit HAS_SUBSTITUTE_UP, a ; does the enemy mon have a substitute?

        self.HL = AnimationSubstitute
        # Jump to nz, .doEnemyMonAnimation
        # ; enemy mon doesn't have substitute

        self.A = [wEnemyMonMinimized]
        self.A = self.A & self.A  #  has the enemy mon used Minimize?
        self.HL = AnimationMinimizeMon
        # Jump to nz, .doEnemyMonAnimation
        # ; enemy mon is not minimized

        self.A = [wEnemyMonSpecies]
        # 	ld [wCurPartySpecies], a

        # 	ld [wCurSpecies], a

        # self.GetMonHeader()
        self.DE = vFrontPic
        # self.LoadMonFrontSprite()
        # Jump to .enemyMonPicReloaded
        # .doEnemyMonAnimation

        self.B = BANK(AnimationSubstitute)  #  BANK(AnimationMinimizeMon)
        # self.Bankswitch()
        # .enemyMonPicReloaded ; enemy mon pic has been reloaded, so return to the party menu

        # Jump to .partyMenuWasSelected
        # .switchMon

        self.A = [wPlayerMonNumber]
        self.D = self.A
        self.A = [wWhichPokemon]
        # Compare A with d  #  check if the mon to switch to is already out
        # Jump to nz, .notAlreadyOut
        # ; mon is already out

        self.HL = AlreadyOutText
        # self.PrintText()
        # Jump to .partyMonDeselected
        # .notAlreadyOut

        # self.HasMonFainted()
        # Jump to z, .partyMonDeselected  #  can't switch to fainted mon
        self.A = 0x1
        # 	ld [wActionResultOrTookBattleTurn], a

        # self.GBPalWhiteOut()
        # self.ClearSprites()
        # self.LoadHudTilePatterns()
        # self.LoadScreenTilesFromBuffer1()
        # self.RunDefaultPaletteCommand()
        # self.GBPalNormal()
        # ; fall through to SwitchPlayerMon

        # 

        # LABEL: SwitchPlayerMon
        # 	callfar RetreatMon

        self.C = 50
        # self.DelayFrames()
        # self.AnimateRetreatingPlayerMon()
        self.A = [wWhichPokemon]
        # 	ld [wPlayerMonNumber], a

        self.C = self.A
        self.B = FLAG_SET
        # Stack operation: push bc
        self.HL = wPartyGainExpFlags
        # 	predef FlagActionPredef

        # Stack operation: pop bc
        self.HL = wPartyFoughtCurrentEnemyFlags
        # 	predef FlagActionPredef

        # self.LoadBattleMonFromParty()
        # self.SendOutMon()
        # self.SaveScreenTilesToBuffer1()
        self.A = 0x2
        # 	ld [wCurrentMenuItem], a

        self.A = self.A & self.A
        return
        # 

        # LABEL: AlreadyOutText
        # 	text_far _AlreadyOutText

        # 	text_end

        # 

        # LABEL: BattleMenu_RunWasSelected
        # self.LoadScreenTilesFromBuffer1()
        self.A = 0x3
        # 	ld [wCurrentMenuItem], a

        self.HL = wBattleMonSpeed
        self.DE = wEnemyMonSpeed
        # self.TryRunningFromBattle()
        self.A = 0
        # 	ld [wForcePlayerToChooseMon], a

        # 	ret c

        self.A = [wActionResultOrTookBattleTurn]
        self.A = self.A & self.A
        # 	ret nz ; return if the player couldn't escape

        # Jump to DisplayBattleMenu
        # 

        # LABEL: MoveSelectionMenu
        self.A = [wMoveMenuType]
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .mimicmenu
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .relearnmenu
        # Jump to .regularmenu
        # 

        # .loadmoves

        self.DE = wMoves
        self.BC = NUM_MOVES
        # self.CopyData()
        # 	callfar FormatMovesString

        return
        # 

        # .writemoves

        self.DE = wMovesString
        # 	ldh a, [hUILayoutFlags]

        # 	set BIT_SINGLE_SPACED_LINES, a

        # 	ldh [hUILayoutFlags], a

        # self.PlaceString()
        # 	ldh a, [hUILayoutFlags]

        # 	res BIT_SINGLE_SPACED_LINES, a

        # 	ldh [hUILayoutFlags], a

        return
        # 

        # .regularmenu

        # self.AnyMoveToSelect()
        # 	ret z

        self.HL = wBattleMonMoves
        # self..loadmoves()
        # 	hlcoord 4, 12

        self.B = 4
        self.C = 14
        # 	di ; out of pure coincidence, it is possible for vblank to occur between the di and ei

        # 	   ; so it is necessary to put the di ei block to not cause tearing

        # self.TextBoxBorder()
        # 	hlcoord 4, 12

        # 	ld [hl], "─"

        # 	hlcoord 10, 12

        # 	ld [hl], "┘"

        # 	ei

        # 	hlcoord 6, 13

        # self..writemoves()
        self.B = 0x5
        self.A = 0xc
        # Jump to .menuset
        # .mimicmenu

        self.HL = wEnemyMonMoves
        # self..loadmoves()
        # 	hlcoord 0, 7

        self.B = 4
        self.C = 14
        # self.TextBoxBorder()
        # 	hlcoord 2, 8

        # self..writemoves()
        self.B = 0x1
        self.A = 0x7
        # Jump to .menuset
        # .relearnmenu

        self.A = [wWhichPokemon]
        self.HL = wPartyMon1Moves
        self.BC = wPartyMon2 - wPartyMon1
        # self.AddNTimes()
        # self..loadmoves()
        # 	hlcoord 4, 7

        self.B = 4
        self.C = 14
        # self.TextBoxBorder()
        # 	hlcoord 6, 8

        # self..writemoves()
        self.B = 0x5
        self.A = 0x7
        # .menuset

        self.HL = wTopMenuItemY
        # 	ld [hli], a ; wTopMenuItemY

        self.A = self.B
        # 	ld [hli], a ; wTopMenuItemX

        self.A = [wMoveMenuType]
        # Compare A with $1
        # Jump to z, .selectedmoveknown
        self.A = 0x1
        # Jump to nc, .selectedmoveknown
        self.A = [wPlayerMoveListIndex]
        self.A = (self.A + 1) & 0xFF
        # .selectedmoveknown

        # 	ld [hli], a ; wCurrentMenuItem

        self.HL = (self.HL + 1) & 0xFF  #  wTileBehindCursor untouched
        self.A = [wNumMovesMinusOne]
        self.A = (self.A + 1) & 0xFF
        self.A = (self.A + 1) & 0xFF
        # 	ld [hli], a ; wMaxMenuItem

        self.A = [wMoveMenuType]
        self.A = (self.A - 1) & 0xFF
        self.B = PAD_UP | PAD_DOWN | PAD_A
        # Jump to z, .matchedkeyspicked
        self.A = (self.A - 1) & 0xFF
        self.B = PAD_UP | PAD_DOWN | PAD_A | PAD_B
        # Jump to z, .matchedkeyspicked
        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # Jump to z, .matchedkeyspicked
        # 	; Disable left, right, and START buttons in regular battles.

        self.A = [wStatusFlags7]
        # 	bit BIT_TEST_BATTLE, a

        self.B = ~(PAD_LEFT | PAD_RIGHT | PAD_START)
        # Jump to z, .matchedkeyspicked
        self.B = PAD_CTRL_PAD | PAD_BUTTONS
        # .matchedkeyspicked

        self.A = self.B
        # 	ld [hli], a ; wMenuWatchedKeys

        self.A = [wMoveMenuType]
        # Compare A with $1
        # Jump to z, .movelistindex1
        self.A = [wPlayerMoveListIndex]
        self.A = (self.A + 1) & 0xFF
        # .movelistindex1

        # 	ld [hl], a

        # ; fallthrough

        # 

        # LABEL: SelectMenuItem
        self.A = [wMoveMenuType]
        self.A = self.A & self.A
        # Jump to z, .battleselect
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .select
        # 	hlcoord 1, 14

        self.DE = WhichTechniqueString
        # self.PlaceString()
        # Jump to .select
        # .battleselect

        # 	; Hide move swap cursor in TestBattle.

        self.A = [wStatusFlags7]
        # 	bit BIT_TEST_BATTLE, a

        # 	; This causes PrintMenuItem to not run in TestBattle.

        # 	; MoveSelectionMenu still draws part of its window, an issue

        # 	; which did not seem to exist in the Japanese versions.

        # Jump to nz, .select
        # self.PrintMenuItem()
        self.A = [wMenuItemToSwap]
        self.A = self.A & self.A
        # Jump to z, .select
        # 	hlcoord 5, 13

        self.A = (self.A - 1) & 0xFF
        self.BC = 0xSCREEN_WIDT
        # self.AddNTimes()
        # 	ld [hl], "▷"

        # .select

        self.HL = hUILayoutFlags
        # 	set BIT_DOUBLE_SPACED_MENU, [hl]

        # self.HandleMenuInput()
        self.HL = hUILayoutFlags
        # 	res BIT_DOUBLE_SPACED_MENU, [hl]

        # 	bit B_PAD_UP, a

        # Jump to nz, SelectMenuItem_CursorUp
        # 	bit B_PAD_DOWN, a

        # Jump to nz, SelectMenuItem_CursorDown
        # 	bit B_PAD_SELECT, a

        # Jump to nz, SwapMovesInMenu
        # 	bit B_PAD_B, a

        # Stack operation: push af
        self.A = 0
        # 	ld [wMenuItemToSwap], a

        self.A = [wCurrentMenuItem]
        self.A = (self.A - 1) & 0xFF
        # 	ld [wCurrentMenuItem], a

        self.B = self.A
        self.A = [wMoveMenuType]
        self.A = (self.A - 1) & 0xFF  #  if not mimic
        # Jump to nz, .notB
        # Stack operation: pop af
        return
        # .notB

        self.A = (self.A - 1) & 0xFF
        self.A = self.B
        # 	ld [wPlayerMoveListIndex], a

        # Jump to nz, .moveselected
        # Stack operation: pop af
        return
        # .moveselected

        # Stack operation: pop af
        # 	ret nz

        self.HL = wBattleMonPP
        self.A = [wCurrentMenuItem]
        self.C = self.A
        self.B = 0x0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        self.A = self.A & PP_MASK
        # Jump to z, .noPP
        self.A = [wPlayerDisabledMove]
        # 	swap a

        self.A = self.A & $F
        self.A = (self.A - 1) & 0xFF
        # Compare A with c
        # Jump to z, .disabled
        self.A = [wPlayerBattleStatus3]
        # 	bit TRANSFORMED, a

        # Jump to nz, .transformedMoveSelected
        # .transformedMoveSelected ; pointless

        # 	; Allow moves copied by Transform to be used.

        self.A = [wCurrentMenuItem]
        self.HL = wBattleMonMoves
        self.C = self.A
        self.B = 0x0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # 	ld [wPlayerSelectedMove], a

        self.A = 0
        return
        # .disabled

        self.HL = MoveDisabledText
        # Jump to .print
        # .noPP

        self.HL = MoveNoPPText
        # .print

        # self.PrintText()
        # self.LoadScreenTilesFromBuffer1()
        # Jump to MoveSelectionMenu
        # 

        # LABEL: MoveNoPPText
        # 	text_far _MoveNoPPText

        # 	text_end

        # 

        # LABEL: MoveDisabledText
        # 	text_far _MoveDisabledText

        # 	text_end

        # 

        # LABEL: WhichTechniqueString
        # 	db "WHICH TECHNIQUE?@"

        # 

        # LABEL: SelectMenuItem_CursorUp
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, SelectMenuItem
        # self.EraseMenuCursor()
        self.A = [wNumMovesMinusOne]
        self.A = (self.A + 1) & 0xFF
        # 	ld [wCurrentMenuItem], a

        # Jump to SelectMenuItem
        # 

        # LABEL: SelectMenuItem_CursorDown
        self.A = [wCurrentMenuItem]
        self.B = self.A
        self.A = [wNumMovesMinusOne]
        self.A = (self.A + 1) & 0xFF
        self.A = (self.A + 1) & 0xFF
        # Compare A with b
        # Jump to nz, SelectMenuItem
        # self.EraseMenuCursor()
        self.A = 0x1
        # 	ld [wCurrentMenuItem], a

        # Jump to SelectMenuItem
        # 

        # LABEL: AnyMoveToSelect
        # ; return z and Struggle as the selected move if all moves have 0 PP and/or are disabled

        self.A = STRUGGLE
        # 	ld [wPlayerSelectedMove], a

        self.A = [wPlayerDisabledMove]
        self.A = self.A & self.A
        self.HL = wBattleMonPP
        # Jump to nz, .handleDisabledMove
        self.A = [hli]
        self.A = self.A | [HL]
        self.HL = (self.HL + 1) & 0xFF
        self.A = self.A | [HL]
        self.HL = (self.HL + 1) & 0xFF
        self.A = self.A | [HL]
        self.A = self.A & PP_MASK
        # 	ret nz

        # Jump to .noMovesLeft
        # .handleDisabledMove

        # 	swap a

        self.A = self.A & $F  #  get disabled move
        self.B = self.A
        self.D = NUM_MOVES + 1
        self.A = 0
        # .handleDisabledMovePPLoop

        self.D = (self.D - 1) & 0xFF
        # Jump to z, .allMovesChecked
        self.C = [hl]  #  get move PP
        self.HL = (self.HL + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF  #  is this the disabled move?
        # Jump to z, .handleDisabledMovePPLoop  #  if so, ignore its PP value
        self.A = self.A | self.C
        # Jump to .handleDisabledMovePPLoop
        # .allMovesChecked

        self.A = self.A & self.A  #  any PP left?
        # 	ret nz ; return if a move has PP left

        # .noMovesLeft

        self.HL = NoMovesLeftText
        # self.PrintText()
        self.C = 60
        # self.DelayFrames()
        self.A = 0
        return
        # 

        # LABEL: NoMovesLeftText
        # 	text_far _NoMovesLeftText

        # 	text_end

        # 

        # LABEL: SwapMovesInMenu
        self.A = [wMenuItemToSwap]
        self.A = self.A & self.A
        # Jump to z, .noMenuItemSelected
        self.HL = wBattleMonMoves
        # self..swapBytes()  #  swap moves
        self.HL = wBattleMonPP
        # self..swapBytes()  #  swap move PP
        # ; update the index of the disabled move if necessary

        self.HL = wPlayerDisabledMove
        self.A = [hl]
        # 	swap a

        self.A = self.A & $F
        self.B = self.A
        self.A = [wCurrentMenuItem]
        # Compare A with b
        # Jump to nz, .next
        self.A = [hl]
        self.A = self.A & $F
        self.B = self.A
        self.A = [wMenuItemToSwap]
        # 	swap a

        # 	add b

        # 	ld [hl], a

        # Jump to .swapMovesInPartyMon
        # .next

        self.A = [wMenuItemToSwap]
        # Compare A with b
        # Jump to nz, .swapMovesInPartyMon
        self.A = [hl]
        self.A = self.A & $F
        self.B = self.A
        self.A = [wCurrentMenuItem]
        # 	swap a

        # 	add b

        # 	ld [hl], a

        # .swapMovesInPartyMon

        self.HL = wPartyMon1Moves
        self.A = [wPlayerMonNumber]
        self.BC = wPartyMon2 - wPartyMon1
        # self.AddNTimes()
        # Stack operation: push hl
        # self..swapBytes()  #  swap moves
        # Stack operation: pop hl
        self.BC = wPartyMon1PP - wPartyMon1Moves
        self.HL = (self.HL + BC) & 0xFF
        # self..swapBytes()  #  swap move PP
        self.A = 0
        # 	ld [wMenuItemToSwap], a ; deselect the item

        # Jump to MoveSelectionMenu
        # .swapBytes

        # Stack operation: push hl
        self.A = [wMenuItemToSwap]
        self.A = (self.A - 1) & 0xFF
        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.D = self.H
        self.E = self.L
        # Stack operation: pop hl
        self.A = [wCurrentMenuItem]
        self.A = (self.A - 1) & 0xFF
        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [de]
        self.B = [hl]
        # 	ld [hl], a

        self.A = self.B
        # 	ld [de], a

        return
        # .noMenuItemSelected

        self.A = [wCurrentMenuItem]
        # 	ld [wMenuItemToSwap], a ; select the current menu item for swapping

        # Jump to MoveSelectionMenu
        # 

        # LABEL: PrintMenuItem
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # 	hlcoord 0, 8

        self.B = 3
        self.C = 9
        # self.TextBoxBorder()
        self.A = [wPlayerDisabledMove]
        self.A = self.A & self.A
        # Jump to z, .notDisabled
        # 	swap a

        self.A = self.A & $F
        self.B = self.A
        self.A = [wCurrentMenuItem]
        # Compare A with b
        # Jump to nz, .notDisabled
        # 	hlcoord 1, 10

        self.DE = DisabledText
        # self.PlaceString()
        # Jump to .moveDisabled
        # .notDisabled

        self.HL = wCurrentMenuItem
        # 	dec [hl]

        self.A = 0
        # 	ldh [hWhoseTurn], a

        self.HL = wBattleMonMoves
        self.A = [wCurrentMenuItem]
        self.C = self.A
        self.B = 0x0  #  which item in the menu is the cursor pointing to? (0-3)
        self.HL = (self.HL + BC) & 0xFF  #  point to the item (move) in memory
        self.A = [hl]
        # 	ld [wPlayerSelectedMove], a ; update wPlayerSelectedMove even if the move

        # 	                            ; isn't actually selected (just pointed to by the cursor)

        self.A = [wPlayerMonNumber]
        # 	ld [wWhichPokemon], a

        self.A = BATTLE_MON_DATA
        # 	ld [wMonDataLocation], a

        # 	callfar GetMaxPP

        self.HL = wCurrentMenuItem
        self.C = [hl]
        # 	inc [hl]

        self.B = 0x0
        self.HL = wBattleMonPP
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        self.A = self.A & PP_MASK
        # 	ld [wBattleMenuCurrentPP], a

        # ; print TYPE/<type> and <curPP>/<maxPP>

        # 	hlcoord 1, 9

        self.DE = TypeText
        # self.PlaceString()
        # 	hlcoord 7, 11

        # 	ld [hl], "/"

        # 	hlcoord 5, 9

        # 	ld [hl], "/"

        # 	hlcoord 5, 11

        self.DE = wBattleMenuCurrentPP
        # 	lb bc, 1, 2

        # self.PrintNumber()
        # 	hlcoord 8, 11

        self.DE = wMaxPP
        # 	lb bc, 1, 2

        # self.PrintNumber()
        # self.GetCurrentMove()
        # 	hlcoord 2, 10

        # 	predef PrintMoveType

        # .moveDisabled

        self.A = 0x1
        # 	ldh [hAutoBGTransferEnabled], a

        # Jump to Delay3
        # 

        # LABEL: DisabledText
        # 	db "disabled!@"

        # 

        # LABEL: TypeText
        # 	db "TYPE@"

        # 

        # LABEL: SelectEnemyMove
        self.A = [wLinkState]
        self.A = (self.A - LINK_STATE_BATTLING) & 0xFF
        # Jump to nz, .noLinkBattle
        # ; link battle

        # self.SaveScreenTilesToBuffer1()
        # self.LinkBattleExchangeData()
        # self.LoadScreenTilesFromBuffer1()
        self.A = [wSerialExchangeNybbleReceiveData]
        # Compare A with LINKBATTLE_STRUGGLE
        # Jump to z, .linkedOpponentUsedStruggle
        # Compare A with LINKBATTLE_NO_ACTION
        # Jump to z, .unableToSelectMove
        # Compare A with 4
        # 	ret nc

        # 	ld [wEnemyMoveListIndex], a

        self.C = self.A
        self.HL = wEnemyMonMoves
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # Jump to .done
        # .noLinkBattle

        self.A = [wEnemyBattleStatus2]
        self.A = self.A & (1 << NEEDS_TO_RECHARGE) | (1 << USING_RAGE)  #  need to recharge or using rage
        # 	ret nz

        self.HL = wEnemyBattleStatus1
        self.A = [hl]
        self.A = self.A & (1 << CHARGING_UP) | (1 << THRASHING_ABOUT)  #  using a charging move or thrash/petal dance
        # 	ret nz

        self.A = [wEnemyMonStatus]
        self.A = self.A & (1 << FRZ) | SLP_MASK
        # 	ret nz

        self.A = [wEnemyBattleStatus1]
        self.A = self.A & (1 << USING_TRAPPING_MOVE) | (1 << STORING_ENERGY)  #  using a trapping move like wrap or bide
        # 	ret nz

        self.A = [wPlayerBattleStatus1]
        # 	bit USING_TRAPPING_MOVE, a ; caught in player's trapping move (e.g. wrap)

        # Jump to z, .canSelectMove
        # .unableToSelectMove

        self.A = 0xff
        # Jump to .done
        # .canSelectMove

        self.HL = wEnemyMonMoves+1  #  2nd enemy move
        self.A = [hld]
        self.A = self.A & self.A
        # Jump to nz, .atLeastTwoMovesAvailable
        self.A = [wEnemyDisabledMove]
        self.A = self.A & self.A
        self.A = STRUGGLE  #  struggle if the only move is disabled
        # Jump to nz, .done
        # .atLeastTwoMovesAvailable

        self.A = [wIsInBattle]
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .chooseRandomMove  #  wild encounter
        # 	callfar AIEnemyTrainerChooseMoves

        # .chooseRandomMove

        # Stack operation: push hl
        # self.BattleRandom()
        self.B = 1  #  25% chance to select move 1
        # Compare A with 25 percent
        # Jump to c, .moveChosen
        self.HL = (self.HL + 1) & 0xFF
        self.B = (self.B + 1) & 0xFF  #  25% chance to select move 2
        # Compare A with 50 percent
        # Jump to c, .moveChosen
        self.HL = (self.HL + 1) & 0xFF
        self.B = (self.B + 1) & 0xFF  #  25% chance to select move 3
        # Compare A with 75 percent - 1
        # Jump to c, .moveChosen
        self.HL = (self.HL + 1) & 0xFF
        self.B = (self.B + 1) & 0xFF  #  25% chance to select move 4
        # .moveChosen

        self.A = self.B
        self.A = (self.A - 1) & 0xFF
        # 	ld [wEnemyMoveListIndex], a

        self.A = [wEnemyDisabledMove]
        # 	swap a

        self.A = self.A & $F
        # Compare A with b
        self.A = [hl]
        # Stack operation: pop hl
        # Jump to z, .chooseRandomMove  #  move disabled, try again
        self.A = self.A & self.A
        # Jump to z, .chooseRandomMove  #  move non-existent, try again
        # .done

        # 	ld [wEnemySelectedMove], a

        return
        # .linkedOpponentUsedStruggle

        self.A = STRUGGLE
        # Jump to .done
        # 

        # ; this appears to exchange data with the other gameboy during link battles

        # LABEL: LinkBattleExchangeData
        self.A = 0xff
        # 	ld [wSerialExchangeNybbleReceiveData], a

        self.A = [wPlayerMoveListIndex]
        # Compare A with LINKBATTLE_RUN  #  is the player running from battle?
        # Jump to z, .doExchange
        self.A = [wActionResultOrTookBattleTurn]
        self.A = self.A & self.A  #  is the player switching in another mon?
        # Jump to nz, .switching
        # ; the player used a move

        self.A = [wPlayerSelectedMove]
        # Compare A with STRUGGLE
        self.B = LINKBATTLE_STRUGGLE
        # Jump to z, .next
        self.B = (self.B - 1) & 0xFF  #  LINKBATTLE_NO_ACTION
        # 	ASSERT CANNOT_MOVE == $ff

        self.A = (self.A + 1) & 0xFF
        # Jump to z, .next
        self.A = [wPlayerMoveListIndex]
        # Jump to .doExchange
        # .switching

        self.A = [wWhichPokemon]
        # 	add 4

        self.B = self.A
        # .next

        self.A = self.B
        # .doExchange

        # 	ld [wSerialExchangeNybbleSendData], a

        # 	vc_hook Wireless_start_exchange

        # 	callfar PrintWaitingText

        # .syncLoop1

        # self.Serial_ExchangeNybble()
        # self.DelayFrame()
        self.A = [wSerialExchangeNybbleReceiveData]
        self.A = (self.A + 1) & 0xFF
        # Jump to z, .syncLoop1
        # 	vc_hook Wireless_end_exchange

        # 	vc_patch Wireless_net_delay_1

        # IF DEF(_RED_VC) || DEF(_BLUE_VC)

        self.B = 26
        # ELSE

        self.B = 10
        # ENDC

        # 	vc_patch_end

        # .syncLoop2

        # self.DelayFrame()
        # self.Serial_ExchangeNybble()
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .syncLoop2
        # 	vc_hook Wireless_start_send_zero_bytes

        # 	vc_patch Wireless_net_delay_2

        # IF DEF(_RED_VC) || DEF(_BLUE_VC)

        self.B = 26
        # ELSE

        self.B = 10
        # ENDC

        # 	vc_patch_end

        # .syncLoop3

        # self.DelayFrame()
        # self.Serial_SendZeroByte()
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .syncLoop3
        # 	vc_hook Wireless_end_send_zero_bytes

        return
        # 

        # LABEL: ExecutePlayerMove
        self.A = 0
        # 	ldh [hWhoseTurn], a ; set player's turn

        self.A = [wPlayerSelectedMove]
        # 	ASSERT CANNOT_MOVE == $ff

        self.A = (self.A + 1) & 0xFF
        # Jump to z, ExecutePlayerMoveDone  #  if the player cannot move, skip most of their turn
        self.A = 0
        # 	ld [wMoveMissed], a

        # 	ld [wMonIsDisobedient], a

        # 	ld [wMoveDidntMiss], a

        self.A = EFFECTIVE
        # 	ld [wDamageMultipliers], a

        self.A = [wActionResultOrTookBattleTurn]
        self.A = self.A & self.A  #  has the player already used the turn (e.g. by using an item, trying to run or switching pokemon)
        # Jump to nz, ExecutePlayerMoveDone
        # self.PrintGhostText()
        # Jump to z, ExecutePlayerMoveDone
        # self.CheckPlayerStatusConditions()
        # Jump to nz, .playerHasNoSpecialCondition
        # Jump to hl
        # .playerHasNoSpecialCondition

        # self.GetCurrentMove()
        self.HL = wPlayerBattleStatus1
        # 	bit CHARGING_UP, [hl] ; charging up for attack

        # Jump to nz, PlayerCanExecuteChargingMove
        # self.CheckForDisobedience()
        # Jump to z, ExecutePlayerMoveDone
        # 

        # LABEL: CheckIfPlayerNeedsToChargeUp
        self.A = [wPlayerMoveEffect]
        # Compare A with CHARGE_EFFECT
        # Jump to z, JumpMoveEffect
        # Compare A with FLY_EFFECT
        # Jump to z, JumpMoveEffect
        # Jump to PlayerCanExecuteMove
        # 

        # ; in-battle stuff

        # LABEL: PlayerCanExecuteChargingMove
        self.HL = wPlayerBattleStatus1
        # 	res CHARGING_UP, [hl] ; reset charging up and invulnerability statuses if mon was charging up for an attack

        # 	                    ; being fully paralyzed or hurting oneself in confusion removes charging up status

        # 	                    ; resulting in the Pokemon being invulnerable for the whole battle

        # 	res INVULNERABLE, [hl]

        # LABEL: PlayerCanExecuteMove
        # self.PrintMonName1Text()
        self.HL = DecrementPP
        self.DE = wPlayerSelectedMove  #  pointer to the move just used
        self.B = BANK(DecrementPP)
        # self.Bankswitch()
        self.A = [wPlayerMoveEffect]  #  effect of the move just used
        self.HL = ResidualEffects1
        self.DE = 1
        # self.IsInArray()
        # Jump to c, JumpMoveEffect  #  ResidualEffects1 moves skip damage calculation and accuracy tests
        # 	                    ; unless executed as part of their exclusive effect functions

        self.A = [wPlayerMoveEffect]
        self.HL = SpecialEffectsCont
        self.DE = 1
        # self.IsInArray()
        # self.c, JumpMoveEffect()  #  execute the effects of SpecialEffectsCont moves (e.g. Wrap, Thrash) but don't skip anything
        # LABEL: PlayerCalcMoveDamage
        self.A = [wPlayerMoveEffect]
        self.HL = SetDamageEffects
        self.DE = 1
        # self.IsInArray()
        # Jump to c, .moveHitTest  #  SetDamageEffects moves (e.g. Seismic Toss and Super Fang) skip damage calculation
        # self.CriticalHitTest()
        # self.HandleCounterMove()
        # Jump to z, HandleIfPlayerMoveMissed
        # self.GetDamageVarsForPlayerAttack()
        # self.CalculateDamage()
        # Jump to z, PlayerCheckIfFlyOrChargeEffect  #  for moves with 0 BP, skip any further damage calculation and, for now, skip MoveHitTest
        # 	               ; for these moves, accuracy tests will only occur if they are called as part of the effect itself

        # self.AdjustDamageForMoveType()
        # self.RandomizeDamage()
        # .moveHitTest

        # self.MoveHitTest()
        # LABEL: HandleIfPlayerMoveMissed
        self.A = [wMoveMissed]
        self.A = self.A & self.A
        # Jump to z, GetPlayerAnimationType
        self.A = [wPlayerMoveEffect]
        self.A = (self.A - EXPLODE_EFFECT) & 0xFF
        # Jump to z, PlayPlayerMoveAnimation  #  don't play any animation if the move missed, unless it was EXPLODE_EFFECT
        # Jump to PlayerCheckIfFlyOrChargeEffect
        # LABEL: GetPlayerAnimationType
        self.A = [wPlayerMoveEffect]
        self.A = self.A & self.A
        self.A = ANIMATIONTYPE_BLINK_ENEMY_MON_SPRITE  #  move has no effect other than dealing damage
        # Jump to z, PlayPlayerMoveAnimation
        self.A = ANIMATIONTYPE_SHAKE_SCREEN_HORIZONTALLY_LIGHT  #  move has effect
        # LABEL: PlayPlayerMoveAnimation
        # Stack operation: push af
        self.A = [wPlayerBattleStatus2]
        # 	bit HAS_SUBSTITUTE_UP, a

        self.HL = HideSubstituteShowMonAnim
        self.B = BANK(HideSubstituteShowMonAnim)
        # self.nz, Bankswitch()
        # Stack operation: pop af
        # 	ld [wAnimationType], a

        self.A = [wPlayerMoveNum]
        # self.PlayMoveAnimation()
        # self.HandleExplodingAnimation()
        # self.DrawPlayerHUDAndHPBar()
        self.A = [wPlayerBattleStatus2]
        # 	bit HAS_SUBSTITUTE_UP, a

        self.HL = ReshowSubstituteAnim
        self.B = BANK(ReshowSubstituteAnim)
        # self.nz, Bankswitch()
        # Jump to MirrorMoveCheck
        # LABEL: PlayerCheckIfFlyOrChargeEffect
        self.C = 30
        # self.DelayFrames()
        self.A = [wPlayerMoveEffect]
        # Compare A with FLY_EFFECT
        # Jump to z, .playAnim
        # Compare A with CHARGE_EFFECT
        # Jump to z, .playAnim
        # Jump to MirrorMoveCheck
        # .playAnim

        self.A = 0
        # 	ld [wAnimationType], a

        self.A = STATUS_AFFECTED_ANIM
        # self.PlayMoveAnimation()
        # LABEL: MirrorMoveCheck
        self.A = [wPlayerMoveEffect]
        # Compare A with MIRROR_MOVE_EFFECT
        # Jump to nz, .metronomeCheck
        # self.MirrorMoveCopyMove()
        # Jump to z, ExecutePlayerMoveDone
        self.A = 0
        # 	ld [wMonIsDisobedient], a

        # Jump to CheckIfPlayerNeedsToChargeUp  #  if Mirror Move was successful go back to damage calculation for copied move
        # .metronomeCheck

        # Compare A with METRONOME_EFFECT
        # Jump to nz, .next
        # self.MetronomePickMove()
        # Jump to CheckIfPlayerNeedsToChargeUp  #  Go back to damage calculation for the move picked by Metronome
        # .next

        self.A = [wPlayerMoveEffect]
        self.HL = ResidualEffects2
        self.DE = 1
        # self.IsInArray()
        # Jump to c, JumpMoveEffect  #  done here after executing effects of ResidualEffects2
        self.A = [wMoveMissed]
        self.A = self.A & self.A
        # Jump to z, .moveDidNotMiss
        # self.PrintMoveFailureText()
        self.A = [wPlayerMoveEffect]
        # Compare A with EXPLODE_EFFECT  #  even if Explosion or Selfdestruct missed, its effect still needs to be activated
        # Jump to z, .notDone
        # Jump to ExecutePlayerMoveDone  #  otherwise, we're done if the move missed
        # .moveDidNotMiss

        # self.ApplyAttackToEnemyPokemon()
        # self.PrintCriticalOHKOText()
        # 	callfar DisplayEffectiveness

        self.A = 1
        # 	ld [wMoveDidntMiss], a

        # .notDone

        self.A = [wPlayerMoveEffect]
        self.HL = AlwaysHappenSideEffects
        self.DE = 1
        # self.IsInArray()
        # self.c, JumpMoveEffect()  #  not done after executing effects of AlwaysHappenSideEffects
        self.HL = wEnemyMonHP
        self.A = [hli]
        self.B = [hl]
        self.A = self.A | self.B
        # 	ret z ; don't do anything else if the enemy fainted

        # self.HandleBuildingRage()
        # 

        self.HL = wPlayerBattleStatus1
        # 	bit ATTACKING_MULTIPLE_TIMES, [hl]

        # Jump to z, .executeOtherEffects
        self.A = [wPlayerNumAttacksLeft]
        self.A = (self.A - 1) & 0xFF
        # 	ld [wPlayerNumAttacksLeft], a

        # Jump to nz, GetPlayerAnimationType  #  for multi-hit moves, apply attack until PlayerNumAttacksLeft hits 0 or the enemy faints.
        # 	                             ; damage calculation and accuracy tests only happen for the first hit

        # 	res ATTACKING_MULTIPLE_TIMES, [hl] ; clear attacking multiple times status when all attacks are over

        self.HL = MultiHitText
        # self.PrintText()
        self.A = 0
        # 	ld [wPlayerNumHits], a

        # .executeOtherEffects

        self.A = [wPlayerMoveEffect]
        self.A = self.A & self.A
        # Jump to z, ExecutePlayerMoveDone
        self.HL = SpecialEffects
        self.DE = 1
        # self.IsInArray()
        # self.nc, JumpMoveEffect()  #  move effects not included in SpecialEffects or in either of the ResidualEffect arrays,
        # 	; which are the effects not covered yet. Rage effect will be executed for a second time (though it's irrelevant).

        # 	; Includes side effects that only need to be called if the target didn't faint.

        # 	; Responsible for executing Twineedle's second side effect (poison).

        # Jump to ExecutePlayerMoveDone
        # 

        # LABEL: MultiHitText
        # 	text_far _MultiHitText

        # 	text_end

        # 

        # LABEL: ExecutePlayerMoveDone
        self.A = 0
        # 	ld [wActionResultOrTookBattleTurn], a

        self.B = 1
        return
        # 

        # LABEL: PrintGhostText
        # ; print the ghost battle messages

        # self.IsGhostBattle()
        # 	ret nz

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to nz, .Ghost
        self.A = [wBattleMonStatus]  #  player's turn
        self.A = self.A & (1 << FRZ) | SLP_MASK
        # 	ret nz

        self.HL = ScaredText
        # self.PrintText()
        self.A = 0
        return
        # .Ghost ; ghost's turn

        self.HL = GetOutText
        # self.PrintText()
        self.A = 0
        return
        # 

        # LABEL: ScaredText
        # 	text_far _ScaredText

        # 	text_end

        # 

        # LABEL: GetOutText
        # 	text_far _GetOutText

        # 	text_end

        # 

        # LABEL: IsGhostBattle
        self.A = [wIsInBattle]
        self.A = (self.A - 1) & 0xFF
        # 	ret nz

        self.A = [wCurMap]
        # Compare A with POKEMON_TOWER_1F
        # Jump to c, .next
        # Compare A with POKEMON_TOWER_7F + 1
        # Jump to nc, .next
        self.B = SILPH_SCOPE
        # self.IsItemInBag()
        # 	ret z

        # .next

        self.A = 1
        self.A = self.A & self.A
        return
        # 

        # ; checks for various status conditions affecting the player mon

        # ; stores whether the mon cannot use a move this turn in Z flag

        # LABEL: CheckPlayerStatusConditions
        self.HL = wBattleMonStatus
        self.A = [hl]
        self.A = self.A & SLP_MASK
        # Jump to z, .FrozenCheck
        # ; sleeping

        self.A = (self.A - 1) & 0xFF
        # 	ld [wBattleMonStatus], a ; decrement number of turns left

        self.A = self.A & self.A
        # Jump to z, .WakeUp  #  if the number of turns hit 0, wake up
        # ; fast asleep

        self.A = 0
        # 	ld [wAnimationType], a

        self.A = SLP_PLAYER_ANIM
        # self.PlayMoveAnimation()
        self.HL = FastAsleepText
        # self.PrintText()
        # Jump to .sleepDone
        # .WakeUp

        self.HL = WokeUpText
        # self.PrintText()
        # .sleepDone

        self.A = 0
        # 	ld [wPlayerUsedMove], a

        self.HL = ExecutePlayerMoveDone  #  player can't move this turn
        # Jump to .returnToHL
        # 

        # .FrozenCheck

        # 	bit FRZ, [hl] ; frozen?

        # Jump to z, .HeldInPlaceCheck
        self.HL = IsFrozenText
        # self.PrintText()
        self.A = 0
        # 	ld [wPlayerUsedMove], a

        self.HL = ExecutePlayerMoveDone  #  player can't move this turn
        # Jump to .returnToHL
        # 

        # .HeldInPlaceCheck

        self.A = [wEnemyBattleStatus1]
        # 	bit USING_TRAPPING_MOVE, a ; is enemy using a multi-turn move like wrap?

        # Jump to z, .FlinchedCheck
        self.HL = CantMoveText
        # self.PrintText()
        self.HL = ExecutePlayerMoveDone  #  player can't move this turn
        # Jump to .returnToHL
        # 

        # .FlinchedCheck

        self.HL = wPlayerBattleStatus1
        # 	bit FLINCHED, [hl]

        # Jump to z, .HyperBeamCheck
        # 	res FLINCHED, [hl] ; reset player's flinch status

        self.HL = FlinchedText
        # self.PrintText()
        self.HL = ExecutePlayerMoveDone  #  player can't move this turn
        # Jump to .returnToHL
        # 

        # .HyperBeamCheck

        self.HL = wPlayerBattleStatus2
        # 	bit NEEDS_TO_RECHARGE, [hl]

        # Jump to z, .AnyMoveDisabledCheck
        # 	res NEEDS_TO_RECHARGE, [hl] ; reset player's recharge status

        self.HL = MustRechargeText
        # self.PrintText()
        self.HL = ExecutePlayerMoveDone  #  player can't move this turn
        # Jump to .returnToHL
        # 

        # .AnyMoveDisabledCheck

        self.HL = wPlayerDisabledMove
        self.A = [hl]
        self.A = self.A & self.A
        # Jump to z, .ConfusedCheck
        self.A = (self.A - 1) & 0xFF
        # 	ld [hl], a

        self.A = self.A & $F  #  did Disable counter hit 0?
        # Jump to nz, .ConfusedCheck
        # 	ld [hl], a

        # 	ld [wPlayerDisabledMoveNumber], a

        self.HL = DisabledNoMoreText
        # self.PrintText()
        # 

        # .ConfusedCheck

        self.A = [wPlayerBattleStatus1]
        # 	add a ; is player confused?

        # Jump to nc, .TriedToUseDisabledMoveCheck
        self.HL = wPlayerConfusedCounter
        # 	dec [hl]

        # Jump to nz, .IsConfused
        self.HL = wPlayerBattleStatus1
        # 	res CONFUSED, [hl] ; if confused counter hit 0, reset confusion status

        self.HL = ConfusedNoMoreText
        # self.PrintText()
        # Jump to .TriedToUseDisabledMoveCheck
        # .IsConfused

        self.HL = IsConfusedText
        # self.PrintText()
        self.A = 0
        # 	ld [wAnimationType], a

        self.A = CONF_PLAYER_ANIM
        # self.PlayMoveAnimation()
        # self.BattleRandom()
        # Compare A with 50 percent + 1  #  chance to hurt itself
        # Jump to c, .TriedToUseDisabledMoveCheck
        self.HL = wPlayerBattleStatus1
        self.A = [hl]
        self.A = self.A & 1 << CONFUSED  #  if mon hurts itself, clear every other status from wPlayerBattleStatus1
        # 	ld [hl], a

        # self.HandleSelfConfusionDamage()
        # Jump to .MonHurtItselfOrFullyParalysed
        # 

        # .TriedToUseDisabledMoveCheck

        # ; prevents a disabled move that was selected before being disabled from being used

        self.A = [wPlayerDisabledMoveNumber]
        self.A = self.A & self.A
        # Jump to z, .ParalysisCheck
        self.HL = wPlayerSelectedMove
        # Compare A with [hl]
        # Jump to nz, .ParalysisCheck
        # self.PrintMoveIsDisabledText()
        self.HL = ExecutePlayerMoveDone  #  if a disabled move was somehow selected, player can't move this turn
        # Jump to .returnToHL
        # 

        # .ParalysisCheck

        self.HL = wBattleMonStatus
        # 	bit PAR, [hl]

        # Jump to z, .BideCheck
        # self.BattleRandom()
        # Compare A with $3F  #  25% to be fully paralyzed
        # Jump to nc, .BideCheck
        self.HL = FullyParalyzedText
        # self.PrintText()
        # 

        # .MonHurtItselfOrFullyParalysed

        self.HL = wPlayerBattleStatus1
        self.A = [hl]
        # 	; clear bide, thrashing, charging up, and trapping moves such as warp (already cleared for confusion damage)

        self.A = self.A & ~((1 << STORING_ENERGY) | (1 << THRASHING_ABOUT) | (1 << CHARGING_UP) | (1 << USING_TRAPPING_MOVE))
        # 	ld [hl], a

        self.A = [wPlayerMoveEffect]
        # Compare A with FLY_EFFECT
        # Jump to z, .FlyOrChargeEffect
        # Compare A with CHARGE_EFFECT
        # Jump to z, .FlyOrChargeEffect
        # Jump to .NotFlyOrChargeEffect
        # 

        # .FlyOrChargeEffect

        self.A = 0
        # 	ld [wAnimationType], a

        self.A = STATUS_AFFECTED_ANIM
        # self.PlayMoveAnimation()
        # .NotFlyOrChargeEffect

        self.HL = ExecutePlayerMoveDone
        # Jump to .returnToHL  #  if using a two-turn move, we need to recharge the first turn
        # 

        # .BideCheck

        self.HL = wPlayerBattleStatus1
        # 	bit STORING_ENERGY, [hl] ; is mon using bide?

        # Jump to z, .ThrashingAboutCheck
        self.A = 0
        # 	ld [wPlayerMoveNum], a

        self.HL = wDamage
        self.A = [hli]
        self.B = self.A
        self.C = [hl]
        self.HL = wPlayerBideAccumulatedDamage + 1
        self.A = [hl]
        # 	add c ; accumulate damage taken

        # 	ld [hld], a

        self.A = [hl]
        # 	adc b

        # 	ld [hl], a

        self.HL = wPlayerNumAttacksLeft
        # 	dec [hl] ; did Bide counter hit 0?

        # Jump to z, .UnleashEnergy
        self.HL = ExecutePlayerMoveDone
        # Jump to .returnToHL  #  unless mon unleashes energy, can't move this turn
        # .UnleashEnergy

        self.HL = wPlayerBattleStatus1
        # 	res STORING_ENERGY, [hl] ; not using bide any more

        self.HL = UnleashedEnergyText
        # self.PrintText()
        self.A = 1
        # 	ld [wPlayerMovePower], a

        self.HL = wPlayerBideAccumulatedDamage + 1
        self.A = [hld]
        # 	add a

        self.B = self.A
        # 	ld [wDamage + 1], a

        self.A = [hl]
        # 	rl a ; double the damage

        # 	ld [wDamage], a

        self.A = self.A | self.B
        # Jump to nz, .next
        self.A = 1
        # 	ld [wMoveMissed], a

        # .next

        self.A = 0
        # 	ld [hli], a

        # 	ld [hl], a

        self.A = BIDE
        # 	ld [wPlayerMoveNum], a

        self.HL = HandleIfPlayerMoveMissed  #  skip damage calculation, DecrementPP and MoveHitTest
        # Jump to .returnToHL
        # 

        # .ThrashingAboutCheck

        # 	bit THRASHING_ABOUT, [hl] ; is mon using thrash or petal dance?

        # Jump to z, .MultiturnMoveCheck
        self.A = 0xTHRAS
        # 	ld [wPlayerMoveNum], a

        self.HL = ThrashingAboutText
        # self.PrintText()
        self.HL = wPlayerNumAttacksLeft
        # 	dec [hl] ; did Thrashing About counter hit 0?

        self.HL = PlayerCalcMoveDamage  #  skip DecrementPP
        # Jump to nz, .returnToHL
        # Stack operation: push hl
        self.HL = wPlayerBattleStatus1
        # 	res THRASHING_ABOUT, [hl] ; no longer thrashing about

        # 	set CONFUSED, [hl] ; confused

        # self.BattleRandom()
        self.A = self.A & 3
        self.A = (self.A + 1) & 0xFF
        self.A = (self.A + 1) & 0xFF  #  confused for 2-5 turns
        # 	ld [wPlayerConfusedCounter], a

        # Stack operation: pop hl  #  skip DecrementPP
        # Jump to .returnToHL
        # 

        # .MultiturnMoveCheck

        # 	bit USING_TRAPPING_MOVE, [hl] ; is mon using multi-turn move?

        # Jump to z, .RageCheck
        self.HL = AttackContinuesText
        # self.PrintText()
        self.A = [wPlayerNumAttacksLeft]
        self.A = (self.A - 1) & 0xFF  #  did multi-turn move end?
        # 	ld [wPlayerNumAttacksLeft], a

        self.HL = GetPlayerAnimationType  #  if it didn't, skip damage calculation (deal damage equal to last hit),
        # 	                ; DecrementPP and MoveHitTest

        # Jump to nz, .returnToHL
        # Jump to .returnToHL
        # 

        # .RageCheck

        self.A = [wPlayerBattleStatus2]
        # 	bit USING_RAGE, a ; is mon using rage?

        # Jump to z, .checkPlayerStatusConditionsDone  #  if we made it this far, mon can move normally this turn
        self.A = RAGE
        # 	ld [wNamedObjectIndex], a

        # self.GetMoveName()
        # self.CopyToStringBuffer()
        self.A = 0
        # 	ld [wPlayerMoveEffect], a

        self.HL = PlayerCanExecuteMove
        # Jump to .returnToHL
        # 

        # .returnToHL

        self.A = 0
        return
        # 

        # .checkPlayerStatusConditionsDone

        self.A = 0x1
        self.A = self.A & self.A
        return
        # 

        # LABEL: FastAsleepText
        # 	text_far _FastAsleepText

        # 	text_end

        # 

        # LABEL: WokeUpText
        # 	text_far _WokeUpText

        # 	text_end

        # 

        # LABEL: IsFrozenText
        # 	text_far _IsFrozenText

        # 	text_end

        # 

        # LABEL: FullyParalyzedText
        # 	text_far _FullyParalyzedText

        # 	text_end

        # 

        # LABEL: FlinchedText
        # 	text_far _FlinchedText

        # 	text_end

        # 

        # LABEL: MustRechargeText
        # 	text_far _MustRechargeText

        # 	text_end

        # 

        # LABEL: DisabledNoMoreText
        # 	text_far _DisabledNoMoreText

        # 	text_end

        # 

        # LABEL: IsConfusedText
        # 	text_far _IsConfusedText

        # 	text_end

        # 

        # LABEL: HurtItselfText
        # 	text_far _HurtItselfText

        # 	text_end

        # 

        # LABEL: ConfusedNoMoreText
        # 	text_far _ConfusedNoMoreText

        # 	text_end

        # 

        # LABEL: SavingEnergyText
        # 	text_far _SavingEnergyText

        # 	text_end

        # 

        # LABEL: UnleashedEnergyText
        # 	text_far _UnleashedEnergyText

        # 	text_end

        # 

        # LABEL: ThrashingAboutText
        # 	text_far _ThrashingAboutText

        # 	text_end

        # 

        # LABEL: AttackContinuesText
        # 	text_far _AttackContinuesText

        # 	text_end

        # 

        # LABEL: CantMoveText
        # 	text_far _CantMoveText

        # 	text_end

        # 

        # LABEL: PrintMoveIsDisabledText
        self.HL = wPlayerSelectedMove
        self.DE = wPlayerBattleStatus1
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .removeChargingUp
        self.HL = (self.HL + 1) & 0xFF
        self.DE = wEnemyBattleStatus1
        # .removeChargingUp

        self.A = [de]
        # 	res CHARGING_UP, a ; end the pokemon's

        # 	ld [de], a

        self.A = [hl]
        # 	ld [wNamedObjectIndex], a

        # self.GetMoveName()
        self.HL = MoveIsDisabledText
        # Jump to PrintText
        # 

        # LABEL: MoveIsDisabledText
        # 	text_far _MoveIsDisabledText

        # 	text_end

        # 

        # LABEL: HandleSelfConfusionDamage
        self.HL = HurtItselfText
        # self.PrintText()
        self.HL = wEnemyMonDefense
        self.A = [hli]
        # Stack operation: push af
        self.A = [hld]
        # Stack operation: push af
        self.A = [wBattleMonDefense]
        # 	ld [hli], a

        self.A = [wBattleMonDefense + 1]
        # 	ld [hl], a

        self.HL = wPlayerMoveEffect
        # Stack operation: push hl
        self.A = [hl]
        # Stack operation: push af
        self.A = 0
        # 	ld [hli], a

        # 	ld [wCriticalHitOrOHKO], a ; self-inflicted confusion damage can't be a Critical Hit

        self.A = 40  #  40 base power
        # 	ld [hli], a

        self.A = 0
        # 	ld [hl], a

        # self.GetDamageVarsForPlayerAttack()
        # self.CalculateDamage()  #  ignores AdjustDamageForMoveType (type-less damage), RandomizeDamage,
        # 	                     ; and MoveHitTest (always hits)

        # Stack operation: pop af
        # Stack operation: pop hl
        # 	ld [hl], a

        self.HL = wEnemyMonDefense + 1
        # Stack operation: pop af
        # 	ld [hld], a

        # Stack operation: pop af
        # 	ld [hl], a

        self.A = 0
        # 	ld [wAnimationType], a

        self.A = (self.A + 1) & 0xFF
        # 	ldh [hWhoseTurn], a

        # self.PlayMoveAnimation()
        # self.DrawPlayerHUDAndHPBar()
        self.A = 0
        # 	ldh [hWhoseTurn], a

        # Jump to ApplyDamageToPlayerPokemon
        # 

        # LABEL: PrintMonName1Text
        self.HL = MonName1Text
        # Jump to PrintText
        # 

        # ; this function wastes time calling DetermineExclamationPointTextNum

        # ; and choosing between Used1Text and Used2Text, even though

        # ; those text strings are identical and both continue at PrintInsteadText

        # ; this likely had to do with Japanese grammar that got translated,

        # ; but the functionality didn't get removed

        # LABEL: MonName1Text
        # 	text_far _MonName1Text

        # 	text_asm

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.A = [wPlayerMoveNum]
        self.HL = wPlayerUsedMove
        # Jump to z, .playerTurn
        self.A = [wEnemyMoveNum]
        self.HL = wEnemyUsedMove
        # .playerTurn

        # 	ld [hl], a

        # 	ld [wMoveGrammar], a

        # self.DetermineExclamationPointTextNum()
        self.A = [wMonIsDisobedient]
        self.A = self.A & self.A
        self.HL = Used2Text
        # 	ret nz

        self.A = [wMoveGrammar]
        # Compare A with 3
        self.HL = Used2Text
        # 	ret c

        self.HL = Used1Text
        return
        # 

        # LABEL: Used1Text
        # 	text_far _Used1Text

        # 	text_asm

        # Jump to PrintInsteadText
        # 

        # LABEL: Used2Text
        # 	text_far _Used2Text

        # 	text_asm

        # 	; fall through

        # 

        # LABEL: PrintInsteadText
        self.A = [wMonIsDisobedient]
        self.A = self.A & self.A
        # Jump to z, PrintMoveName
        self.HL = InsteadText
        return
        # 

        # LABEL: InsteadText
        # 	text_far _InsteadText

        # 	text_asm

        # 	; fall through

        # 

        # LABEL: PrintMoveName
        self.HL = _PrintMoveName
        return
        # 

        # LABEL: _PrintMoveName
        # 	text_far _MoveNameText

        # 	text_asm

        self.HL = ExclamationPointPointerTable
        self.A = [wMoveGrammar]
        # 	add a

        # Stack operation: push bc
        self.B = 0x0
        self.C = self.A
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop bc
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        return
        # 

        # LABEL: ExclamationPointPointerTable
        # 	dw ExclamationPoint1Text

        # 	dw ExclamationPoint2Text

        # 	dw ExclamationPoint3Text

        # 	dw ExclamationPoint4Text

        # 	dw ExclamationPoint5Text

        # 

        # LABEL: ExclamationPoint1Text
        # 	text_far _ExclamationPoint1Text

        # 	text_end

        # 

        # LABEL: ExclamationPoint2Text
        # 	text_far _ExclamationPoint2Text

        # 	text_end

        # 

        # LABEL: ExclamationPoint3Text
        # 	text_far _ExclamationPoint3Text

        # 	text_end

        # 

        # LABEL: ExclamationPoint4Text
        # 	text_far _ExclamationPoint4Text

        # 	text_end

        # 

        # LABEL: ExclamationPoint5Text
        # 	text_far _ExclamationPoint5Text

        # 	text_end

        # 

        # ; this function does nothing useful

        # ; if the move being used is in set [1-4] from ExclamationPointMoveSets,

        # ; use ExclamationPoint[1-4]Text

        # ; otherwise, use ExclamationPoint5Text

        # ; but all five text strings are identical

        # ; this likely had to do with Japanese grammar that got translated,

        # ; but the functionality didn't get removed

        # LABEL: DetermineExclamationPointTextNum
        # Stack operation: push bc
        self.A = [wMoveGrammar]  #  move ID
        self.C = self.A
        self.B = 0x0
        self.HL = ExclamationPointMoveSets
        # .loop

        self.A = [hli]
        # Compare A with $ff
        # Jump to z, .done
        # Compare A with c
        # Jump to z, .done
        self.A = self.A & self.A
        # Jump to nz, .loop
        self.B = (self.B + 1) & 0xFF
        # Jump to .loop
        # .done

        self.A = self.B
        # 	ld [wMoveGrammar], a

        # Stack operation: pop bc
        return
        # 

        # INCLUDE "data/moves/grammar.asm"

        # 

        # LABEL: PrintMoveFailureText
        self.DE = wPlayerMoveEffect
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .playersTurn
        self.DE = wEnemyMoveEffect
        # .playersTurn

        self.HL = DoesntAffectMonText
        self.A = [wDamageMultipliers]
        self.A = self.A & EFFECTIVENESS_MASK
        # Jump to z, .gotTextToPrint
        self.HL = AttackMissedText
        self.A = [wCriticalHitOrOHKO]
        # Compare A with $ff
        # Jump to nz, .gotTextToPrint
        self.HL = UnaffectedText
        # .gotTextToPrint

        # Stack operation: push de
        # self.PrintText()
        self.A = 0
        # 	ld [wCriticalHitOrOHKO], a

        # Stack operation: pop de
        self.A = [de]
        # Compare A with JUMP_KICK_EFFECT
        # 	ret nz

        # 

        # 	; if you get here, the mon used jump kick or hi jump kick and missed

        self.HL = wDamage  #  since the move missed, wDamage will always contain 0 at this point.
        # 	                ; Thus, recoil damage will always be equal to 1

        # 	                ; even if it was intended to be potential damage/8.

        self.A = [hli]
        self.B = [hl]
        # 	srl a

        # 	rr b

        # 	srl a

        # 	rr b

        # 	srl a

        # 	rr b

        # 	ld [hl], b

        self.HL = (self.HL - 1) & 0xFF
        # 	ld [hli], a

        self.A = self.A | self.B
        # Jump to nz, .applyRecoil
        self.A = (self.A + 1) & 0xFF
        # 	ld [hl], a

        # .applyRecoil

        self.HL = KeptGoingAndCrashedText
        # self.PrintText()
        self.B = 0x4
        # 	predef PredefShakeScreenHorizontally

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to nz, .enemyTurn
        # Jump to ApplyDamageToPlayerPokemon
        # .enemyTurn

        # Jump to ApplyDamageToEnemyPokemon
        # 

        # LABEL: AttackMissedText
        # 	text_far _AttackMissedText

        # 	text_end

        # 

        # LABEL: KeptGoingAndCrashedText
        # 	text_far _KeptGoingAndCrashedText

        # 	text_end

        # 

        # LABEL: UnaffectedText
        # 	text_far _UnaffectedText

        # 	text_end

        # 

        # LABEL: PrintDoesntAffectText
        self.HL = DoesntAffectMonText
        # Jump to PrintText
        # 

        # LABEL: DoesntAffectMonText
        # 	text_far _DoesntAffectMonText

        # 	text_end

        # 

        # ; if there was a critical hit or an OHKO was successful, print the corresponding text

        # LABEL: PrintCriticalOHKOText
        self.A = [wCriticalHitOrOHKO]
        self.A = self.A & self.A
        # Jump to z, .done  #  do nothing if there was no critical hit or successful OHKO
        self.A = (self.A - 1) & 0xFF
        # 	add a

        self.HL = CriticalOHKOTextPointers
        self.B = 0x0
        self.C = self.A
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # self.PrintText()
        self.A = 0
        # 	ld [wCriticalHitOrOHKO], a

        # .done

        self.C = 20
        # Jump to DelayFrames
        # 

        # LABEL: CriticalOHKOTextPointers
        # 	dw CriticalHitText

        # 	dw OHKOText

        # 

        # LABEL: CriticalHitText
        # 	text_far _CriticalHitText

        # 	text_end

        # 

        # LABEL: OHKOText
        # 	text_far _OHKOText

        # 	text_end

        # 

        # ; checks if a traded mon will disobey due to lack of badges

        # ; stores whether the mon will use a move in Z flag

        # LABEL: CheckForDisobedience
        self.A = 0
        # 	ld [wMonIsDisobedient], a

        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # Jump to nz, .checkIfMonIsTraded
        self.A = 0x1
        self.A = self.A & self.A
        return
        # ; compare the mon's original trainer ID with the player's ID to see if it was traded

        # .checkIfMonIsTraded

        self.HL = wPartyMon1OTID
        self.BC = wPartyMon2 - wPartyMon1
        self.A = [wPlayerMonNumber]
        # self.AddNTimes()
        self.A = [wPlayerID]
        # Compare A with [hl]
        # Jump to nz, .monIsTraded
        self.HL = (self.HL + 1) & 0xFF
        self.A = [wPlayerID + 1]
        # Compare A with [hl]
        # Jump to z, .canUseMove
        # ; it was traded

        # .monIsTraded

        # ; what level might disobey?

        self.HL = wObtainedBadges
        # 	bit BIT_EARTHBADGE, [hl]

        self.A = 101
        # Jump to nz, .next
        # 	bit BIT_MARSHBADGE, [hl]

        self.A = 70
        # Jump to nz, .next
        # 	bit BIT_RAINBOWBADGE, [hl]

        self.A = 50
        # Jump to nz, .next
        # 	bit BIT_CASCADEBADGE, [hl]

        self.A = 30
        # Jump to nz, .next
        self.A = 10
        # .next

        self.B = self.A
        self.C = self.A
        self.A = [wBattleMonLevel]
        self.D = self.A
        # 	add b

        self.B = self.A
        # Jump to nc, .noCarry
        self.B = 0xff  #  cap b at $ff
        # .noCarry

        self.A = self.C
        # Compare A with d
        # Jump to nc, .canUseMove
        # .loop1

        # self.BattleRandom()
        # 	swap a

        # Compare A with b
        # Jump to nc, .loop1
        # Compare A with c
        # Jump to c, .canUseMove
        # .loop2

        # self.BattleRandom()
        # Compare A with b
        # Jump to nc, .loop2
        # Compare A with c
        # Jump to c, .useRandomMove
        self.A = self.D
        self.A = (self.A - self.C) & 0xFF
        self.B = self.A
        # self.BattleRandom()
        # 	swap a

        self.A = (self.A - self.B) & 0xFF
        # Jump to c, .monNaps
        # Compare A with b
        # Jump to nc, .monDoesNothing
        self.HL = WontObeyText
        # self.PrintText()
        # self.HandleSelfConfusionDamage()
        # Jump to .cannotUseMove
        # .monNaps

        # self.BattleRandom()
        # 	add a

        # 	swap a

        self.A = self.A & SLP_MASK
        # Jump to z, .monNaps  #  keep trying until we get at least 1 turn of sleep
        # 	ld [wBattleMonStatus], a

        self.HL = BeganToNapText
        # Jump to .printText
        # .monDoesNothing

        # self.BattleRandom()
        self.A = self.A & $3
        self.HL = LoafingAroundText
        self.A = self.A & self.A
        # Jump to z, .printText
        self.HL = WontObeyText
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .printText
        self.HL = TurnedAwayText
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .printText
        self.HL = IgnoredOrdersText
        # .printText

        # self.PrintText()
        # Jump to .cannotUseMove
        # .useRandomMove

        self.A = [wBattleMonMoves + 1]
        self.A = self.A & self.A  #  is the second move slot empty?
        # Jump to z, .monDoesNothing  #  mon will not use move if it only knows one move
        self.A = [wPlayerDisabledMoveNumber]
        self.A = self.A & self.A
        # Jump to nz, .monDoesNothing
        self.A = [wPlayerSelectedMove]
        # Compare A with STRUGGLE
        # Jump to z, .monDoesNothing  #  mon will not use move if struggling
        # ; check if only one move has remaining PP

        self.HL = wBattleMonPP
        # Stack operation: push hl
        self.A = [hli]
        self.A = self.A & PP_MASK
        self.B = self.A
        self.A = [hli]
        self.A = self.A & PP_MASK
        # 	add b

        self.B = self.A
        self.A = [hli]
        self.A = self.A & PP_MASK
        # 	add b

        self.B = self.A
        self.A = [hl]
        self.A = self.A & PP_MASK
        # 	add b

        # Stack operation: pop hl
        # Stack operation: push af
        self.A = [wCurrentMenuItem]
        self.C = self.A
        self.B = 0x0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        self.A = self.A & PP_MASK
        self.B = self.A
        # Stack operation: pop af
        # Compare A with b
        # Jump to z, .monDoesNothing  #  mon will not use move if only one move has remaining PP
        self.A = 0x1
        # 	ld [wMonIsDisobedient], a

        self.A = [wMaxMenuItem]
        self.B = self.A
        self.A = [wCurrentMenuItem]
        self.C = self.A
        # .chooseMove

        # self.BattleRandom()
        self.A = self.A & $3
        # Compare A with b
        # Jump to nc, .chooseMove  #  if the random number is greater than the move count, choose another
        # Compare A with c
        # Jump to z, .chooseMove  #  if the random number matches the move the player selected, choose another
        # 	ld [wCurrentMenuItem], a

        self.HL = wBattleMonPP
        self.E = self.A
        self.D = 0x0
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hl]
        self.A = self.A & self.A  #  does the move have any PP left?
        # Jump to z, .chooseMove  #  if the move has no PP left, choose another
        self.A = [wCurrentMenuItem]
        self.C = self.A
        self.B = 0x0
        self.HL = wBattleMonMoves
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # 	ld [wPlayerSelectedMove], a

        # self.GetCurrentMove()
        # .canUseMove

        self.A = 0x1
        self.A = self.A & self.A  #  clear Z flag
        return
        # .cannotUseMove

        self.A = 0  #  set Z flag
        return
        # 

        # LABEL: LoafingAroundText
        # 	text_far _LoafingAroundText

        # 	text_end

        # 

        # LABEL: BeganToNapText
        # 	text_far _BeganToNapText

        # 	text_end

        # 

        # LABEL: WontObeyText
        # 	text_far _WontObeyText

        # 	text_end

        # 

        # LABEL: TurnedAwayText
        # 	text_far _TurnedAwayText

        # 	text_end

        # 

        # LABEL: IgnoredOrdersText
        # 	text_far _IgnoredOrdersText

        # 	text_end

        # 

        # ; sets b, c, d, and e for the CalculateDamage routine in the case of an attack by the player mon

        # LABEL: GetDamageVarsForPlayerAttack
        self.A = 0
        self.HL = wDamage  #  damage to eventually inflict, initialise to zero
        # 	ld [hli], a

        # 	ld [hl], a

        self.HL = wPlayerMovePower
        self.A = [hli]
        self.A = self.A & self.A
        self.D = self.A  #  d = move power
        # 	ret z ; return if move power is zero

        self.A = [hl]  #  a = [wPlayerMoveType]
        # Compare A with SPECIAL  #  types >= SPECIAL are all special
        # Jump to nc, .specialAttack
        # .physicalAttack

        self.HL = wEnemyMonDefense
        self.A = [hli]
        self.B = self.A
        self.C = [hl]  #  bc = enemy defense
        self.A = [wEnemyBattleStatus3]
        # 	bit HAS_REFLECT_UP, a ; check for Reflect

        # Jump to z, .physicalAttackCritCheck
        # ; if the enemy has used Reflect, double the enemy's defense

        # 	sla c

        # 	rl b

        # .physicalAttackCritCheck

        self.HL = wBattleMonAttack
        self.A = [wCriticalHitOrOHKO]
        self.A = self.A & self.A  #  check for critical hit
        # Jump to z, .scaleStats
        # ; in the case of a critical hit, reset the player's attack and the enemy's defense to their base values

        self.C = STAT_DEFENSE
        # self.GetEnemyMonStat()
        # 	ldh a, [hProduct + 2]

        self.B = self.A
        # 	ldh a, [hProduct + 3]

        self.C = self.A
        # Stack operation: push bc
        self.HL = wPartyMon1Attack
        self.A = [wPlayerMonNumber]
        self.BC = wPartyMon2 - wPartyMon1
        # self.AddNTimes()
        # Stack operation: pop bc
        # Jump to .scaleStats
        # .specialAttack

        self.HL = wEnemyMonSpecial
        self.A = [hli]
        self.B = self.A
        self.C = [hl]  #  bc = enemy special
        self.A = [wEnemyBattleStatus3]
        # 	bit HAS_LIGHT_SCREEN_UP, a ; check for Light Screen

        # Jump to z, .specialAttackCritCheck
        # ; if the enemy has used Light Screen, double the enemy's special

        # 	sla c

        # 	rl b

        # ; reflect and light screen boosts do not cap the stat at MAX_STAT_VALUE, so weird things will happen during stats scaling

        # ; if a Pokemon with 512 or more Defense has used Reflect, or if a Pokemon with 512 or more Special has used Light Screen

        # .specialAttackCritCheck

        self.HL = wBattleMonSpecial
        self.A = [wCriticalHitOrOHKO]
        self.A = self.A & self.A  #  check for critical hit
        # Jump to z, .scaleStats
        # ; in the case of a critical hit, reset the player's and enemy's specials to their base values

        self.C = STAT_SPECIAL
        # self.GetEnemyMonStat()
        # 	ldh a, [hProduct + 2]

        self.B = self.A
        # 	ldh a, [hProduct + 3]

        self.C = self.A
        # Stack operation: push bc
        self.HL = wPartyMon1Special
        self.A = [wPlayerMonNumber]
        self.BC = wPartyMon2 - wPartyMon1
        # self.AddNTimes()
        # Stack operation: pop bc
        # ; if either the offensive or defensive stat is too large to store in a byte, scale both stats by dividing them by 4

        # ; this allows values with up to 10 bits (values up to 1023) to be handled

        # ; anything larger will wrap around

        # .scaleStats

        self.A = [hli]
        self.L = [hl]
        self.H = self.A  #  hl = player's offensive stat
        self.A = self.A | self.B  #  is either high byte nonzero?
        # Jump to z, .next  #  if not, we don't need to scale
        # ; bc /= 4 (scale enemy's defensive stat)

        # 	srl b

        # 	rr c

        # 	srl b

        # 	rr c

        # ; defensive stat can actually end up as 0, leading to a division by 0 freeze during damage calculation

        # ; hl /= 4 (scale player's offensive stat)

        # 	srl h

        # 	rr l

        # 	srl h

        # 	rr l

        self.A = self.L
        self.A = self.A | self.H  #  is the player's offensive stat 0?
        # Jump to nz, .next
        self.L = (self.L + 1) & 0xFF  #  if the player's offensive stat is 0, bump it up to 1
        # .next

        self.B = self.L  #  b = player's offensive stat (possibly scaled)
        # 	        ; (c already contains enemy's defensive stat (possibly scaled))

        self.A = [wBattleMonLevel]
        self.E = self.A  #  e = level
        self.A = [wCriticalHitOrOHKO]
        self.A = self.A & self.A  #  check for critical hit
        # Jump to z, .done
        # 	sla e ; double level if it was a critical hit

        # .done

        self.A = 1
        self.A = self.A & self.A
        return
        # 

        # ; sets b, c, d, and e for the CalculateDamage routine in the case of an attack by the enemy mon

        # LABEL: GetDamageVarsForEnemyAttack
        self.HL = wDamage  #  damage to eventually inflict, initialise to zero
        self.A = 0
        # 	ld [hli], a

        # 	ld [hl], a

        self.HL = wEnemyMovePower
        self.A = [hli]
        self.D = self.A  #  d = move power
        self.A = self.A & self.A
        # 	ret z ; return if move power is zero

        self.A = [hl]  #  a = [wEnemyMoveType]
        # Compare A with SPECIAL  #  types >= SPECIAL are all special
        # Jump to nc, .specialAttack
        # .physicalAttack

        self.HL = wBattleMonDefense
        self.A = [hli]
        self.B = self.A
        self.C = [hl]  #  bc = player defense
        self.A = [wPlayerBattleStatus3]
        # 	bit HAS_REFLECT_UP, a ; check for Reflect

        # Jump to z, .physicalAttackCritCheck
        # ; if the player has used Reflect, double the player's defense

        # 	sla c

        # 	rl b

        # .physicalAttackCritCheck

        self.HL = wEnemyMonAttack
        self.A = [wCriticalHitOrOHKO]
        self.A = self.A & self.A  #  check for critical hit
        # Jump to z, .scaleStats
        # ; in the case of a critical hit, reset the player's defense and the enemy's attack to their base values

        self.HL = wPartyMon1Defense
        self.A = [wPlayerMonNumber]
        self.BC = wPartyMon2 - wPartyMon1
        # self.AddNTimes()
        self.A = [hli]
        self.B = self.A
        self.C = [hl]
        # Stack operation: push bc
        self.C = STAT_ATTACK
        # self.GetEnemyMonStat()
        self.HL = hProduct + 2
        # Stack operation: pop bc
        # Jump to .scaleStats
        # .specialAttack

        self.HL = wBattleMonSpecial
        self.A = [hli]
        self.B = self.A
        self.C = [hl]
        self.A = [wPlayerBattleStatus3]
        # 	bit HAS_LIGHT_SCREEN_UP, a ; check for Light Screen

        # Jump to z, .specialAttackCritCheck
        # ; if the player has used Light Screen, double the player's special

        # 	sla c

        # 	rl b

        # ; reflect and light screen boosts do not cap the stat at MAX_STAT_VALUE, so weird things will happen during stats scaling

        # ; if a Pokemon with 512 or more Defense has used Reflect, or if a Pokemon with 512 or more Special has used Light Screen

        # .specialAttackCritCheck

        self.HL = wEnemyMonSpecial
        self.A = [wCriticalHitOrOHKO]
        self.A = self.A & self.A  #  check for critical hit
        # Jump to z, .scaleStats
        # ; in the case of a critical hit, reset the player's and enemy's specials to their base values

        self.HL = wPartyMon1Special
        self.A = [wPlayerMonNumber]
        self.BC = wPartyMon2 - wPartyMon1
        # self.AddNTimes()
        self.A = [hli]
        self.B = self.A
        self.C = [hl]
        # Stack operation: push bc
        self.C = STAT_SPECIAL
        # self.GetEnemyMonStat()
        self.HL = hProduct + 2
        # Stack operation: pop bc
        # ; if either the offensive or defensive stat is too large to store in a byte, scale both stats by dividing them by 4

        # ; this allows values with up to 10 bits (values up to 1023) to be handled

        # ; anything larger will wrap around

        # .scaleStats

        self.A = [hli]
        self.L = [hl]
        self.H = self.A  #  hl = enemy's offensive stat
        self.A = self.A | self.B  #  is either high byte nonzero?
        # Jump to z, .next  #  if not, we don't need to scale
        # ; bc /= 4 (scale player's defensive stat)

        # 	srl b

        # 	rr c

        # 	srl b

        # 	rr c

        # ; defensive stat can actually end up as 0, leading to a division by 0 freeze during damage calculation

        # ; hl /= 4 (scale enemy's offensive stat)

        # 	srl h

        # 	rr l

        # 	srl h

        # 	rr l

        self.A = self.L
        self.A = self.A | self.H  #  is the enemy's offensive stat 0?
        # Jump to nz, .next
        self.L = (self.L + 1) & 0xFF  #  if the enemy's offensive stat is 0, bump it up to 1
        # .next

        self.B = self.L  #  b = enemy's offensive stat (possibly scaled)
        # 	        ; (c already contains player's defensive stat (possibly scaled))

        self.A = [wEnemyMonLevel]
        self.E = self.A
        self.A = [wCriticalHitOrOHKO]
        self.A = self.A & self.A  #  check for critical hit
        # Jump to z, .done
        # 	sla e ; double level if it was a critical hit

        # .done

        self.A = 0x1
        self.A = self.A & self.A
        self.A = self.A & self.A
        return
        # 

        # ; get stat c of enemy mon

        # ; c: stat to get (STAT_* constant)

        # LABEL: GetEnemyMonStat
        # Stack operation: push de
        # Stack operation: push bc
        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # Jump to nz, .notLinkBattle
        self.HL = wEnemyMon1Stats
        self.C = (self.C - 1) & 0xFF
        # 	sla c

        self.B = 0x0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [wEnemyMonPartyPos]
        self.BC = wEnemyMon2 - wEnemyMon1
        # self.AddNTimes()
        self.A = [hli]
        # 	ldh [hMultiplicand + 1], a

        self.A = [hl]
        # 	ldh [hMultiplicand + 2], a

        # Stack operation: pop bc
        # Stack operation: pop de
        return
        # .notLinkBattle

        self.A = [wEnemyMonLevel]
        # 	ld [wCurEnemyLevel], a

        self.A = [wEnemyMonSpecies]
        # 	ld [wCurSpecies], a

        # self.GetMonHeader()
        self.HL = wEnemyMonDVs
        self.DE = wLoadedMonSpeedExp
        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hl]
        # 	ld [de], a

        # Stack operation: pop bc
        self.B = 0x0
        self.HL = wLoadedMonSpeedExp - $b  #  this base address makes CalcStat look in [wLoadedMonSpeedExp] for DVs
        # self.CalcStat()
        # Stack operation: pop de
        return
        # 

        # LABEL: CalculateDamage
        # ; input:

        # ;   b: attack

        # ;   c: opponent defense

        # ;   d: base power

        # ;   e: level

        # 

        # 	ldh a, [hWhoseTurn] ; whose turn?

        self.A = self.A & self.A
        self.A = [wPlayerMoveEffect]
        # Jump to z, .effect
        self.A = [wEnemyMoveEffect]
        # .effect

        # 

        # ; EXPLODE_EFFECT halves defense.

        # Compare A with EXPLODE_EFFECT
        # Jump to nz, .ok
        # 	srl c

        # Jump to nz, .ok
        self.C = (self.C + 1) & 0xFF  #  ...with a minimum value of 1 (used as a divisor later on)
        # .ok

        # 

        # ; Multi-hit attacks may or may not have 0 bp.

        # Compare A with TWO_TO_FIVE_ATTACKS_EFFECT
        # Jump to z, .skipbp
        # Compare A with EFFECT_1E
        # Jump to z, .skipbp
        # 

        # ; Calculate OHKO damage based on remaining HP.

        # Compare A with OHKO_EFFECT
        # Jump to z, JumpToOHKOMoveEffect
        # 

        # ; Don't calculate damage for moves that don't do any.

        self.A = self.D  #  base power
        self.A = self.A & self.A
        # 	ret z

        # .skipbp

        # 

        self.A = 0
        self.HL = hDividend
        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hl], a

        # 

        # ; Multiply level by 2

        self.A = self.E  #  level
        # 	add a

        # Jump to nc, .nc
        # Stack operation: push af
        self.A = 1
        # 	ld [hl], a

        # Stack operation: pop af
        # .nc

        self.HL = (self.HL + 1) & 0xFF
        # 	ld [hli], a

        # 

        # ; Divide by 5

        self.A = 5
        # 	ld [hld], a

        # Stack operation: push bc
        self.B = 4
        # self.Divide()
        # Stack operation: pop bc
        # 

        # ; Add 2

        # 	inc [hl]

        # 	inc [hl]

        # 

        self.HL = (self.HL + 1) & 0xFF  #  multiplier
        # 

        # ; Multiply by attack base power

        # 	ld [hl], d

        # self.Multiply()
        # 

        # ; Multiply by attack stat

        # 	ld [hl], b

        # self.Multiply()
        # 

        # ; Divide by defender's defense stat

        # 	ld [hl], c

        self.B = 4
        # self.Divide()
        # 

        # ; Divide by 50

        # 	ld [hl], 50

        self.B = 4
        # self.Divide()
        # 

        # ; Update wCurDamage.

        # ; Capped at MAX_NEUTRAL_DAMAGE - MIN_NEUTRAL_DAMAGE: 999 - 2 = 997.

        self.HL = wDamage
        self.B = [hl]
        # 	ldh a, [hQuotient + 3]

        # 	add b

        # 	ldh [hQuotient + 3], a

        # Jump to nc, .dont_cap_1
        # 

        # 	ldh a, [hQuotient + 2]

        self.A = (self.A + 1) & 0xFF
        # 	ldh [hQuotient + 2], a

        self.A = self.A & self.A
        # Jump to z, .cap
        # 

        # .dont_cap_1

        # 	ldh a, [hQuotient]

        self.B = self.A
        # 	ldh a, [hQuotient + 1]

        self.A = self.A | self.A
        # Jump to nz, .cap
        # 

        # 	ldh a, [hQuotient + 2]

        # Compare A with HIGH(MAX_NEUTRAL_DAMAGE - MIN_NEUTRAL_DAMAGE + 1)
        # Jump to c, .dont_cap_2
        # 

        # Compare A with HIGH(MAX_NEUTRAL_DAMAGE - MIN_NEUTRAL_DAMAGE + 1) + 1
        # Jump to nc, .cap
        # 

        # 	ldh a, [hQuotient + 3]

        # Compare A with LOW(MAX_NEUTRAL_DAMAGE - MIN_NEUTRAL_DAMAGE + 1)
        # Jump to nc, .cap
        # 

        # .dont_cap_2

        self.HL = (self.HL + 1) & 0xFF
        # 

        # 	ldh a, [hQuotient + 3]

        self.B = [hl]
        # 	add b

        # 	ld [hld], a

        # 

        # 	ldh a, [hQuotient + 2]

        self.B = [hl]
        # 	adc b

        # 	ld [hl], a

        # Jump to c, .cap
        # 

        self.A = [hl]
        # Compare A with HIGH(MAX_NEUTRAL_DAMAGE - MIN_NEUTRAL_DAMAGE + 1)
        # Jump to c, .dont_cap_3
        # 

        # Compare A with HIGH(MAX_NEUTRAL_DAMAGE - MIN_NEUTRAL_DAMAGE + 1) + 1
        # Jump to nc, .cap
        # 

        self.HL = (self.HL + 1) & 0xFF
        self.A = [hld]
        # Compare A with LOW(MAX_NEUTRAL_DAMAGE - MIN_NEUTRAL_DAMAGE + 1)
        # Jump to c, .dont_cap_3
        # 

        # .cap

        self.A = HIGH(MAX_NEUTRAL_DAMAGE - MIN_NEUTRAL_DAMAGE)
        # 	ld [hli], a

        self.A = LOW(MAX_NEUTRAL_DAMAGE - MIN_NEUTRAL_DAMAGE)
        # 	ld [hld], a

        # 

        # .dont_cap_3

        # ; Add back MIN_NEUTRAL_DAMAGE (capping at 999).

        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]
        # 	add MIN_NEUTRAL_DAMAGE

        # 	ld [hld], a

        # Jump to nc, .dont_floor
        # 	inc [hl]

        # .dont_floor

        # 

        # ; Returns nz and nc.

        self.A = 1
        self.A = self.A & self.A
        return
        # 

        # LABEL: JumpToOHKOMoveEffect
        # self.JumpMoveEffect()
        self.A = [wMoveMissed]
        self.A = (self.A - 1) & 0xFF
        return
        # 

        # INCLUDE "data/battle/unused_critical_hit_moves.asm"

        # 

        # ; determines if attack is a critical hit

        # ; Azure Heights claims "the fastest pokémon (who are, not coincidentally,

        # ; among the most popular) tend to CH about 20 to 25% of the time."

        # LABEL: CriticalHitTest
        self.A = 0
        # 	ld [wCriticalHitOrOHKO], a

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.A = [wEnemyMonSpecies]
        # Jump to nz, .handleEnemy
        self.A = [wBattleMonSpecies]
        # .handleEnemy

        # 	ld [wCurSpecies], a

        # self.GetMonHeader()
        self.A = [wMonHBaseSpeed]
        self.B = self.A
        # 	srl b                        ; (effective (base speed/2))

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.HL = wPlayerMovePower
        self.DE = wPlayerBattleStatus2
        # Jump to z, .calcCriticalHitProbability
        self.HL = wEnemyMovePower
        self.DE = wEnemyBattleStatus2
        # .calcCriticalHitProbability

        self.A = [hld]  #  read base power from RAM
        self.A = self.A & self.A
        # 	ret z                        ; do nothing if zero

        self.HL = (self.HL - 1) & 0xFF
        self.C = [hl]  #  read move id
        self.A = [de]
        # 	bit GETTING_PUMPED, a        ; test for focus energy

        # Jump to nz, .focusEnergyUsed  #  bug: using focus energy causes a shift to the right instead of left,
        # 	                             ; resulting in 1/4 the usual crit chance

        # 	sla b                        ; (effective (base speed/2)*2)

        # Jump to nc, .noFocusEnergyUsed
        self.B = 0xff  #  cap at 255/256
        # Jump to .noFocusEnergyUsed
        # .focusEnergyUsed

        # 	srl b

        # .noFocusEnergyUsed

        self.HL = HighCriticalMoves  #  table of high critical hit moves
        # .Loop

        self.A = [hli]  #  read move from move table
        # Compare A with c  #  does it match the move about to be used?
        # Jump to z, .HighCritical  #  if so, the move about to be used is a high critical hit ratio move
        self.A = (self.A + 1) & 0xFF  #  move on to the next move, FF terminates loop
        # Jump to nz, .Loop  #  check the next move in HighCriticalMoves
        # 	srl b                        ; /2 for regular move (effective (base speed / 2))

        # Jump to .SkipHighCritical  #  continue as a normal move
        # .HighCritical

        # 	sla b                        ; *2 for high critical hit moves

        # Jump to nc, .noCarry
        self.B = 0xff  #  cap at 255/256
        # .noCarry

        # 	sla b                        ; *4 for high critical move (effective (base speed/2)*8))

        # Jump to nc, .SkipHighCritical
        self.B = 0xff
        # .SkipHighCritical

        # self.BattleRandom()  #  generates a random value, in "a"
        # 	rlc a

        # 	rlc a

        # 	rlc a

        # Compare A with b  #  check a against calculated crit rate
        # 	ret nc                       ; no critical hit if no borrow

        self.A = 0x1
        # 	ld [wCriticalHitOrOHKO], a   ; set critical hit flag

        return
        # 

        # INCLUDE "data/battle/critical_hit_moves.asm"

        # 

        # ; function to determine if Counter hits and if so, how much damage it does

        # LABEL: HandleCounterMove
        # ; The variables checked by Counter are updated whenever the cursor points to a new move in the battle selection menu.

        # ; This is irrelevant for the opponent's side outside of link battles, since the move selection is controlled by the AI.

        # ; However, in the scenario where the player switches out and the opponent uses Counter,

        # ; the outcome may be affected by the player's actions in the move selection menu prior to switching the Pokemon.

        # ; This might also lead to desync glitches in link battles.

        # 

        # 	ldh a, [hWhoseTurn] ; whose turn

        self.A = self.A & self.A
        # ; player's turn

        self.HL = wEnemySelectedMove
        self.DE = wEnemyMovePower
        self.A = [wPlayerSelectedMove]
        # Jump to z, .next
        # ; enemy's turn

        self.HL = wPlayerSelectedMove
        self.DE = wPlayerMovePower
        self.A = [wEnemySelectedMove]
        # .next

        # Compare A with COUNTER
        # 	ret nz ; return if not using Counter

        self.A = 0x01
        # 	ld [wMoveMissed], a ; initialize the move missed variable to true (it is set to false below if the move hits)

        self.A = [hl]
        # Compare A with COUNTER
        # 	ret z ; miss if the opponent's last selected move is Counter.

        self.A = [de]
        self.A = self.A & self.A
        # 	ret z ; miss if the opponent's last selected move's Base Power is 0.

        # ; check if the move the target last selected was Normal or Fighting type

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        self.A = self.A & self.A  #  normal type
        # Jump to z, .counterableType
        # Compare A with FIGHTING
        # Jump to z, .counterableType
        # ; if the move wasn't Normal or Fighting type, miss

        self.A = 0
        return
        # .counterableType

        self.HL = wDamage
        self.A = [hli]
        self.A = self.A | [HL]
        # 	ret z ; If we made it here, Counter still misses if the last move used in battle did no damage to its target.

        # 	      ; wDamage is shared by both players, so Counter may strike back damage dealt by the Counter user itself

        # 	      ; if the conditions meet, even though 99% of the times damage will come from the target.

        # ; if it did damage, double it

        self.A = [hl]
        # 	add a

        # 	ld [hld], a

        self.A = [hl]
        # 	adc a

        # 	ld [hl], a

        # Jump to nc, .noCarry
        # ; damage is capped at 0xFFFF

        self.A = 0xff
        # 	ld [hli], a

        # 	ld [hl], a

        # .noCarry

        self.A = 0
        # 	ld [wMoveMissed], a

        # self.MoveHitTest()  #  do the normal move hit test in addition to Counter's special rules
        self.A = 0
        return
        # 

        # LABEL: ApplyAttackToEnemyPokemon
        self.A = [wPlayerMoveEffect]
        # Compare A with OHKO_EFFECT
        # Jump to z, ApplyDamageToEnemyPokemon
        # Compare A with SUPER_FANG_EFFECT
        # Jump to z, .superFangEffect
        # Compare A with SPECIAL_DAMAGE_EFFECT
        # Jump to z, .specialDamage
        self.A = [wPlayerMovePower]
        self.A = self.A & self.A
        # Jump to z, ApplyAttackToEnemyPokemonDone  #  no attack to apply if base power is 0
        # Jump to ApplyDamageToEnemyPokemon
        # .superFangEffect

        # ; set the damage to half the target's HP

        self.HL = wEnemyMonHP
        self.DE = wDamage
        self.A = [hli]
        # 	srl a

        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.B = self.A
        self.A = [hl]
        # 	rr a

        # 	ld [de], a

        self.A = self.A | self.B
        # Jump to nz, ApplyDamageToEnemyPokemon
        # ; make sure Super Fang's damage is always at least 1

        self.A = 0x01
        # 	ld [de], a

        # Jump to ApplyDamageToEnemyPokemon
        # .specialDamage

        self.HL = wBattleMonLevel
        self.A = [hl]
        self.B = self.A  #  Seismic Toss deals damage equal to the user's level
        self.A = [wPlayerMoveNum]
        # Compare A with SEISMIC_TOSS
        # Jump to z, .storeDamage
        # Compare A with NIGHT_SHADE
        # Jump to z, .storeDamage
        self.B = SONICBOOM_DAMAGE  #  20
        # Compare A with SONICBOOM
        # Jump to z, .storeDamage
        self.B = DRAGON_RAGE_DAMAGE  #  40
        # Compare A with DRAGON_RAGE
        # Jump to z, .storeDamage
        # ; Psywave

        self.A = [hl]
        self.B = self.A
        # 	srl a

        # 	add b

        self.B = self.A  #  b = level * 1.5
        # ; loop until a random number in the range [1, b) is found

        # .loop

        # self.BattleRandom()
        self.A = self.A & self.A
        # Jump to z, .loop
        # Compare A with b
        # Jump to nc, .loop
        self.B = self.A
        # .storeDamage ; store damage value at b

        self.HL = wDamage
        self.A = 0
        # 	ld [hli], a

        self.A = self.B
        # 	ld [hl], a

        # 

        # LABEL: ApplyDamageToEnemyPokemon
        self.HL = wDamage
        self.A = [hli]
        self.B = self.A
        self.A = [hl]
        self.A = self.A | self.B
        # Jump to z, ApplyAttackToEnemyPokemonDone  #  we're done if damage is 0
        self.A = [wEnemyBattleStatus2]
        # 	bit HAS_SUBSTITUTE_UP, a ; does the enemy have a substitute?

        # Jump to nz, AttackSubstitute
        # ; subtract the damage from the pokemon's current HP

        # ; also, save the current HP at wHPBarOldHP

        self.A = [hld]
        self.B = self.A
        self.A = [wEnemyMonHP + 1]
        # 	ld [wHPBarOldHP], a

        self.A = (self.A - self.B) & 0xFF
        # 	ld [wEnemyMonHP + 1], a

        self.A = [hl]
        self.B = self.A
        self.A = [wEnemyMonHP]
        # 	ld [wHPBarOldHP+1], a

        # 	sbc b

        # 	ld [wEnemyMonHP], a

        # Jump to nc, .animateHpBar
        # ; if more damage was done than the current HP, zero the HP and set the damage (wDamage)

        # ; equal to how much HP the pokemon had before the attack

        self.A = [wHPBarOldHP+1]
        # 	ld [hli], a

        self.A = [wHPBarOldHP]
        # 	ld [hl], a

        self.A = 0
        self.HL = wEnemyMonHP
        # 	ld [hli], a

        # 	ld [hl], a

        # .animateHpBar

        self.HL = wEnemyMonMaxHP
        self.A = [hli]
        # 	ld [wHPBarMaxHP+1], a

        self.A = [hl]
        # 	ld [wHPBarMaxHP], a

        self.HL = wEnemyMonHP
        self.A = [hli]
        # 	ld [wHPBarNewHP+1], a

        self.A = [hl]
        # 	ld [wHPBarNewHP], a

        # 	hlcoord 2, 2

        self.A = 0
        # 	ld [wHPBarType], a

        # 	predef UpdateHPBar2 ; animate the HP bar shortening

        # LABEL: ApplyAttackToEnemyPokemonDone
        # Jump to DrawHUDsAndHPBars
        # 

        # LABEL: ApplyAttackToPlayerPokemon
        self.A = [wEnemyMoveEffect]
        # Compare A with OHKO_EFFECT
        # Jump to z, ApplyDamageToPlayerPokemon
        # Compare A with SUPER_FANG_EFFECT
        # Jump to z, .superFangEffect
        # Compare A with SPECIAL_DAMAGE_EFFECT
        # Jump to z, .specialDamage
        self.A = [wEnemyMovePower]
        self.A = self.A & self.A
        # Jump to z, ApplyAttackToPlayerPokemonDone
        # Jump to ApplyDamageToPlayerPokemon
        # .superFangEffect

        # ; set the damage to half the target's HP

        self.HL = wBattleMonHP
        self.DE = wDamage
        self.A = [hli]
        # 	srl a

        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.B = self.A
        self.A = [hl]
        # 	rr a

        # 	ld [de], a

        self.A = self.A | self.B
        # Jump to nz, ApplyDamageToPlayerPokemon
        # ; make sure Super Fang's damage is always at least 1

        self.A = 0x01
        # 	ld [de], a

        # Jump to ApplyDamageToPlayerPokemon
        # .specialDamage

        self.HL = wEnemyMonLevel
        self.A = [hl]
        self.B = self.A
        self.A = [wEnemyMoveNum]
        # Compare A with SEISMIC_TOSS
        # Jump to z, .storeDamage
        # Compare A with NIGHT_SHADE
        # Jump to z, .storeDamage
        self.B = SONICBOOM_DAMAGE
        # Compare A with SONICBOOM
        # Jump to z, .storeDamage
        self.B = DRAGON_RAGE_DAMAGE
        # Compare A with DRAGON_RAGE
        # Jump to z, .storeDamage
        # ; Psywave

        self.A = [hl]
        self.B = self.A
        # 	srl a

        # 	add b

        self.B = self.A  #  b = attacker's level * 1.5
        # ; loop until a random number in the range [0, b) is found

        # ; this differs from the range when the player attacks, which is [1, b)

        # ; it's possible for the enemy to do 0 damage with Psywave, but the player always does at least 1 damage

        # .loop

        # self.BattleRandom()
        # Compare A with b
        # Jump to nc, .loop
        self.B = self.A
        # .storeDamage

        self.HL = wDamage
        self.A = 0
        # 	ld [hli], a

        self.A = self.B
        # 	ld [hl], a

        # 

        # LABEL: ApplyDamageToPlayerPokemon
        self.HL = wDamage
        self.A = [hli]
        self.B = self.A
        self.A = [hl]
        self.A = self.A | self.B
        # Jump to z, ApplyAttackToPlayerPokemonDone  #  we're done if damage is 0
        self.A = [wPlayerBattleStatus2]
        # 	bit HAS_SUBSTITUTE_UP, a ; does the player have a substitute?

        # Jump to nz, AttackSubstitute
        # ; subtract the damage from the pokemon's current HP

        # ; also, save the current HP at wHPBarOldHP and the new HP at wHPBarNewHP

        self.A = [hld]
        self.B = self.A
        self.A = [wBattleMonHP + 1]
        # 	ld [wHPBarOldHP], a

        self.A = (self.A - self.B) & 0xFF
        # 	ld [wBattleMonHP + 1], a

        # 	ld [wHPBarNewHP], a

        self.B = [hl]
        self.A = [wBattleMonHP]
        # 	ld [wHPBarOldHP+1], a

        # 	sbc b

        # 	ld [wBattleMonHP], a

        # 	ld [wHPBarNewHP+1], a

        # Jump to nc, .animateHpBar
        # ; if more damage was done than the current HP, zero the HP and set the damage (wDamage)

        # ; equal to how much HP the pokemon had before the attack

        self.A = [wHPBarOldHP+1]
        # 	ld [hli], a

        self.A = [wHPBarOldHP]
        # 	ld [hl], a

        self.A = 0
        self.HL = wBattleMonHP
        # 	ld [hli], a

        # 	ld [hl], a

        self.HL = wHPBarNewHP
        # 	ld [hli], a

        # 	ld [hl], a

        # .animateHpBar

        self.HL = wBattleMonMaxHP
        self.A = [hli]
        # 	ld [wHPBarMaxHP+1], a

        self.A = [hl]
        # 	ld [wHPBarMaxHP], a

        # 	hlcoord 10, 9

        self.A = 0x01
        # 	ld [wHPBarType], a

        # 	predef UpdateHPBar2 ; animate the HP bar shortening

        # LABEL: ApplyAttackToPlayerPokemonDone
        # Jump to DrawHUDsAndHPBars
        # 

        # LABEL: AttackSubstitute
        # ; Unlike the two ApplyAttackToPokemon functions, Attack Substitute is shared by player and enemy.

        # ; Self-confusion damage as well as Hi-Jump Kick and Jump Kick recoil cause a momentary turn swap before being applied.

        # ; If the user has a Substitute up and would take damage because of that,

        # ; damage will be applied to the other player's Substitute.

        # ; Normal recoil such as from Double-Edge isn't affected by this glitch,

        # ; because this function is never called in that case.

        # 

        self.HL = SubstituteTookDamageText
        # self.PrintText()
        # ; values for player turn

        self.DE = wEnemySubstituteHP
        self.BC = wEnemyBattleStatus2
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .applyDamageToSubstitute
        # ; values for enemy turn

        self.DE = wPlayerSubstituteHP
        self.BC = wPlayerBattleStatus2
        # .applyDamageToSubstitute

        self.HL = wDamage
        self.A = [hli]
        self.A = self.A & self.A
        # Jump to nz, .substituteBroke  #  damage > 0xFF always breaks substitutes
        # ; subtract damage from HP of substitute

        self.A = [de]
        self.A = (self.A - [HL]) & 0xFF
        # 	ld [de], a

        # 	ret nc

        # .substituteBroke

        # ; If the target's Substitute breaks, wDamage isn't updated with the amount of HP

        # ; the Substitute had before being attacked.

        self.H = self.B
        self.L = self.C
        # 	res HAS_SUBSTITUTE_UP, [hl] ; unset the substitute bit

        self.HL = SubstituteBrokeText
        # self.PrintText()
        # ; flip whose turn it is for the next function call

        # 	ldh a, [hWhoseTurn]

        # 	xor $01

        # 	ldh [hWhoseTurn], a

        # 	callfar HideSubstituteShowMonAnim ; animate the substitute breaking

        # ; flip the turn back to the way it was

        # 	ldh a, [hWhoseTurn]

        # 	xor $01

        # 	ldh [hWhoseTurn], a

        self.HL = wPlayerMoveEffect  #  value for player's turn
        self.A = self.A & self.A
        # Jump to z, .nullifyEffect
        self.HL = wEnemyMoveEffect  #  value for enemy's turn
        # .nullifyEffect

        self.A = 0
        # 	ld [hl], a ; zero the effect of the attacker's move

        # Jump to DrawHUDsAndHPBars
        # 

        # LABEL: SubstituteTookDamageText
        # 	text_far _SubstituteTookDamageText

        # 	text_end

        # 

        # LABEL: SubstituteBrokeText
        # 	text_far _SubstituteBrokeText

        # 	text_end

        # 

        # ; this function raises the attack modifier of a pokemon using Rage when that pokemon is attacked

        # LABEL: HandleBuildingRage
        # ; values for the player turn

        self.HL = wEnemyBattleStatus2
        self.DE = wEnemyMonStatMods
        self.BC = wEnemyMoveNum
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .next
        # ; values for the enemy turn

        self.HL = wPlayerBattleStatus2
        self.DE = wPlayerMonStatMods
        self.BC = wPlayerMoveNum
        # .next

        # 	bit USING_RAGE, [hl] ; is the pokemon being attacked under the effect of Rage?

        # 	ret z ; return if not

        self.A = [de]
        # Compare A with $0d  #  maximum stat modifier value
        # 	ret z ; return if attack modifier is already maxed

        # 	ldh a, [hWhoseTurn]

        # 	xor $01 ; flip turn for the stat modifier raising function

        # 	ldh [hWhoseTurn], a

        # ; temporarily change the target pokemon's move to $00 and the effect to the one

        # ; that causes the attack modifier to go up one stage

        self.H = self.B
        self.L = self.C
        # 	ld [hl], $00 ; null move number

        self.HL = (self.HL + 1) & 0xFF
        # 	ld [hl], ATTACK_UP1_EFFECT

        # Stack operation: push hl
        self.HL = BuildingRageText
        # self.PrintText()
        # self.StatModifierUpEffect()  #  stat modifier raising function
        # Stack operation: pop hl
        self.A = 0
        # 	ld [hld], a ; null move effect

        self.A = RAGE
        # 	ld [hl], a ; restore the target pokemon's move number to Rage

        # 	ldh a, [hWhoseTurn]

        # 	xor $01 ; flip turn back to the way it was

        # 	ldh [hWhoseTurn], a

        return
        # 

        # LABEL: BuildingRageText
        # 	text_far _BuildingRageText

        # 	text_end

        # 

        # ; copy last move for Mirror Move

        # ; sets zero flag on failure and unsets zero flag on success

        # LABEL: MirrorMoveCopyMove
        # ; Mirror Move makes use of wPlayerUsedMove and wEnemyUsedMove,

        # ; which are mainly used to print the "[Pokemon] used [Move]" text.

        # ; Both are set to 0 whenever a new Pokemon is sent out

        # ; wPlayerUsedMove is also set to 0 whenever the player is fast asleep or frozen solid.

        # ; wEnemyUsedMove is also set to 0 whenever the enemy is fast asleep or frozen solid.

        # 

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # ; values for player turn

        self.A = [wEnemyUsedMove]
        self.HL = wPlayerSelectedMove
        self.DE = wPlayerMoveNum
        # Jump to z, .next
        # ; values for enemy turn

        self.A = [wPlayerUsedMove]
        self.DE = wEnemyMoveNum
        self.HL = wEnemySelectedMove
        # .next

        # 	ld [hl], a

        # Compare A with MIRROR_MOVE  #  did the target Pokemon last use Mirror Move, and miss?
        # Jump to z, .mirrorMoveFailed
        self.A = self.A & self.A  #  has the target selected any move yet?
        # Jump to nz, ReloadMoveData
        # .mirrorMoveFailed

        self.HL = MirrorMoveFailedText
        # self.PrintText()
        self.A = 0
        return
        # 

        # LABEL: MirrorMoveFailedText
        # 	text_far _MirrorMoveFailedText

        # 	text_end

        # 

        # ; function used to reload move data for moves like Mirror Move and Metronome

        # LABEL: ReloadMoveData
        # 	ld [wNamedObjectIndex], a

        self.A = (self.A - 1) & 0xFF
        self.HL = Moves
        self.BC = 0xMOVE_LENGT
        # self.AddNTimes()
        self.A = BANK(Moves)
        # self.FarCopyData()  #  copy the move's stats
        # self.IncrementMovePP()
        # ; the follow two function calls are used to reload the move name

        # self.GetMoveName()
        # self.CopyToStringBuffer()
        self.A = 0x01
        self.A = self.A & self.A
        return
        # 

        # ; function that picks a random move for metronome

        # LABEL: MetronomePickMove
        self.A = 0
        # 	ld [wAnimationType], a

        self.A = METRONOME
        # self.PlayMoveAnimation()  #  play Metronome's animation
        # ; values for player turn

        self.DE = wPlayerMoveNum
        self.HL = wPlayerSelectedMove
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .pickMoveLoop
        # ; values for enemy turn

        self.DE = wEnemyMoveNum
        self.HL = wEnemySelectedMove
        # ; loop to pick a random number in the range of valid moves used by Metronome

        # .pickMoveLoop

        # self.BattleRandom()
        self.A = self.A & self.A
        # Jump to z, .pickMoveLoop
        # Compare A with STRUGGLE
        # 	ASSERT NUM_ATTACKS == STRUGGLE ; random numbers greater than STRUGGLE are not moves

        # Jump to nc, .pickMoveLoop
        # Compare A with METRONOME
        # Jump to z, .pickMoveLoop
        # 	ld [hl], a

        # Jump to ReloadMoveData
        # 

        # ; this function increments the current move's PP

        # ; it's used to prevent moves that run another move within the same turn

        # ; (like Mirror Move and Metronome) from losing 2 PP

        # LABEL: IncrementMovePP
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # ; values for player turn

        self.HL = wBattleMonPP
        self.DE = wPartyMon1PP
        self.A = [wPlayerMoveListIndex]
        # Jump to z, .next
        # ; values for enemy turn

        self.HL = wEnemyMonPP
        self.DE = wEnemyMon1PP
        self.A = [wEnemyMoveListIndex]
        # .next

        self.B = 0x00
        self.C = self.A
        self.HL = (self.HL + BC) & 0xFF
        # 	inc [hl] ; increment PP in the currently battling pokemon memory location

        self.H = self.D
        self.L = self.E
        self.HL = (self.HL + BC) & 0xFF
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.A = [wPlayerMonNumber]  #  value for player turn
        # Jump to z, .updatePP
        self.A = [wEnemyMonPartyPos]  #  value for enemy turn
        # .updatePP

        self.BC = wEnemyMon2 - wEnemyMon1
        # self.AddNTimes()
        # 	inc [hl] ; increment PP in the party memory location

        return
        # 

        # ; function to adjust the base damage of an attack to account for type effectiveness

        # LABEL: AdjustDamageForMoveType
        # ; values for player turn

        self.HL = wBattleMonType
        self.A = [hli]
        self.B = self.A  #  b = type 1 of attacker
        self.C = [hl]  #  c = type 2 of attacker
        self.HL = wEnemyMonType
        self.A = [hli]
        self.D = self.A  #  d = type 1 of defender
        self.E = [hl]  #  e = type 2 of defender
        self.A = [wPlayerMoveType]
        # 	ld [wMoveType], a

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .next
        # ; values for enemy turn

        self.HL = wEnemyMonType
        self.A = [hli]
        self.B = self.A  #  b = type 1 of attacker
        self.C = [hl]  #  c = type 2 of attacker
        self.HL = wBattleMonType
        self.A = [hli]
        self.D = self.A  #  d = type 1 of defender
        self.E = [hl]  #  e = type 2 of defender
        self.A = [wEnemyMoveType]
        # 	ld [wMoveType], a

        # .next

        self.A = [wMoveType]
        # Compare A with b  #  does the move type match type 1 of the attacker?
        # Jump to z, .sameTypeAttackBonus
        # Compare A with c  #  does the move type match type 2 of the attacker?
        # Jump to z, .sameTypeAttackBonus
        # Jump to .skipSameTypeAttackBonus
        # .sameTypeAttackBonus

        # ; if the move type matches one of the attacker's types

        self.HL = wDamage + 1
        self.A = [hld]
        self.H = [hl]
        self.L = self.A  #  hl = damage
        self.B = self.H
        self.C = self.L  #  bc = damage
        # 	srl b

        # 	rr c      ; bc = floor(0.5 * damage)

        self.HL = (self.HL + BC) & 0xFF  #  hl = floor(1.5 * damage)
        # ; store damage

        self.A = self.H
        # 	ld [wDamage], a

        self.A = self.L
        # 	ld [wDamage + 1], a

        self.HL = wDamageMultipliers
        # 	set BIT_STAB_DAMAGE, [hl]

        # .skipSameTypeAttackBonus

        self.A = [wMoveType]
        self.B = self.A
        self.HL = TypeEffects
        # .loop

        self.A = [hli]  #  a = "attacking type" of the current type pair
        # Compare A with $ff
        # Jump to z, .done
        # Compare A with b  #  does move type match "attacking type"?
        # Jump to nz, .nextTypePair
        self.A = [hl]  #  a = "defending type" of the current type pair
        # Compare A with d  #  does type 1 of defender match "defending type"?
        # Jump to z, .matchingPairFound
        # Compare A with e  #  does type 2 of defender match "defending type"?
        # Jump to z, .matchingPairFound
        # Jump to .nextTypePair
        # .matchingPairFound

        # ; if the move type matches the "attacking type" and one of the defender's types matches the "defending type"

        # Stack operation: push hl
        # Stack operation: push bc
        self.HL = (self.HL + 1) & 0xFF
        self.A = [wDamageMultipliers]
        self.A = self.A & 1 << BIT_STAB_DAMAGE
        self.B = self.A
        self.A = [hl]  #  a = damage multiplier
        # 	ldh [hMultiplier], a

        # 	add b

        # 	ld [wDamageMultipliers], a

        self.A = 0
        # 	ldh [hMultiplicand], a

        self.HL = wDamage
        self.A = [hli]
        # 	ldh [hMultiplicand + 1], a

        self.A = [hld]
        # 	ldh [hMultiplicand + 2], a

        # self.Multiply()
        self.A = 10
        # 	ldh [hDivisor], a

        self.B = 4
        # self.Divide()
        # 	ldh a, [hQuotient + 2]

        # 	ld [hli], a

        self.B = self.A
        # 	ldh a, [hQuotient + 3]

        # 	ld [hl], a

        self.A = self.A | self.B  #  is damage 0?
        # Jump to nz, .skipTypeImmunity
        # .typeImmunity

        # ; if damage is 0, make the move miss

        # ; this only occurs if a move that would do 2 or 3 damage is 0.25x effective against the target

        self.A = (self.A + 1) & 0xFF
        # 	ld [wMoveMissed], a

        # .skipTypeImmunity

        # Stack operation: pop bc
        # Stack operation: pop hl
        # .nextTypePair

        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .loop
        # .done

        return
        # 

        # ; function to tell how effective the type of an enemy attack is on the player's current pokemon

        # ; this doesn't take into account the effects that dual types can have

        # ; (e.g. 4x weakness / resistance, weaknesses and resistances canceling)

        # ; the result is stored in [wTypeEffectiveness]

        # ; as far is can tell, this is only used once in some AI code to help decide which move to use

        # LABEL: AIGetTypeEffectiveness
        self.A = [wEnemyMoveType]
        self.D = self.A  #  d = type of enemy move
        self.HL = wBattleMonType
        self.B = [hl]  #  b = type 1 of player's pokemon
        self.HL = (self.HL + 1) & 0xFF
        self.C = [hl]  #  c = type 2 of player's pokemon
        # 	; initialize to neutral effectiveness

        self.A = 0x10  #  bug: should be EFFECTIVE (10)
        # 	ld [wTypeEffectiveness], a

        self.HL = TypeEffects
        # .loop

        self.A = [hli]
        # Compare A with $ff
        # 	ret z

        # Compare A with d  #  match the type of the move
        # Jump to nz, .nextTypePair1
        self.A = [hli]
        # Compare A with b  #  match with type 1 of pokemon
        # Jump to z, .done
        # Compare A with c  #  or match with type 2 of pokemon
        # Jump to z, .done
        # Jump to .nextTypePair2
        # .nextTypePair1

        self.HL = (self.HL + 1) & 0xFF
        # .nextTypePair2

        self.HL = (self.HL + 1) & 0xFF
        # Jump to .loop
        # .done

        self.A = [hl]
        # 	ld [wTypeEffectiveness], a ; store damage multiplier

        return
        # 

        # INCLUDE "data/types/type_matchups.asm"

        # 

        # ; some tests that need to pass for a move to hit

        # LABEL: MoveHitTest
        # ; player's turn

        self.HL = wEnemyBattleStatus1
        self.DE = wPlayerMoveEffect
        self.BC = wEnemyMonStatus
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .dreamEaterCheck
        # ; enemy's turn

        self.HL = wPlayerBattleStatus1
        self.DE = wEnemyMoveEffect
        self.BC = wBattleMonStatus
        # .dreamEaterCheck

        self.A = [de]
        # Compare A with DREAM_EATER_EFFECT
        # Jump to nz, .swiftCheck
        self.A = [bc]
        self.A = self.A & SLP_MASK
        # Jump to z, .moveMissed
        # .swiftCheck

        self.A = [de]
        # Compare A with SWIFT_EFFECT
        # 	ret z ; Swift never misses (this was fixed from the Japanese versions)

        # self.CheckTargetSubstitute()  #  substitute check (note that this overwrites a)
        # Jump to z, .checkForDigOrFlyStatus
        # ; The fix for Swift broke this code. It's supposed to prevent HP draining moves from working on Substitutes.

        # ; Since CheckTargetSubstitute overwrites a with either $00 or $01, it never works.

        # Compare A with DRAIN_HP_EFFECT
        # Jump to z, .moveMissed
        # Compare A with DREAM_EATER_EFFECT
        # Jump to z, .moveMissed
        # .checkForDigOrFlyStatus

        # 	bit INVULNERABLE, [hl]

        # Jump to nz, .moveMissed
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to nz, .enemyTurn
        # .playerTurn

        # ; this checks if the move effect is disallowed by mist

        self.A = [wPlayerMoveEffect]
        # Compare A with ATTACK_DOWN1_EFFECT
        # Jump to c, .skipEnemyMistCheck
        # Compare A with HAZE_EFFECT + 1
        # Jump to c, .enemyMistCheck
        # Compare A with ATTACK_DOWN2_EFFECT
        # Jump to c, .skipEnemyMistCheck
        # Compare A with REFLECT_EFFECT + 1
        # Jump to c, .enemyMistCheck
        # Jump to .skipEnemyMistCheck
        # .enemyMistCheck

        # ; if move effect is from $12 to $19 inclusive or $3a to $41 inclusive

        # ; i.e. the following moves

        # ; GROWL, TAIL WHIP, LEER, STRING SHOT, SAND-ATTACK, SMOKESCREEN, KINESIS,

        # ; FLASH, CONVERSION*, HAZE*, SCREECH, LIGHT SCREEN*, REFLECT*

        # ; the moves that are marked with an asterisk are not affected since this

        # ; function is not called when those moves are used

        self.A = [wEnemyBattleStatus2]
        # 	bit PROTECTED_BY_MIST, a ; is mon protected by mist?

        # Jump to nz, .moveMissed
        # .skipEnemyMistCheck

        self.A = [wPlayerBattleStatus2]
        # 	bit USING_X_ACCURACY, a ; is the player using X Accuracy?

        # 	ret nz ; if so, always hit regardless of accuracy/evasion

        # Jump to .calcHitChance
        # .enemyTurn

        self.A = [wEnemyMoveEffect]
        # Compare A with ATTACK_DOWN1_EFFECT
        # Jump to c, .skipPlayerMistCheck
        # Compare A with HAZE_EFFECT + 1
        # Jump to c, .playerMistCheck
        # Compare A with ATTACK_DOWN2_EFFECT
        # Jump to c, .skipPlayerMistCheck
        # Compare A with REFLECT_EFFECT + 1
        # Jump to c, .playerMistCheck
        # Jump to .skipPlayerMistCheck
        # .playerMistCheck

        # ; similar to enemy mist check

        self.A = [wPlayerBattleStatus2]
        # 	bit PROTECTED_BY_MIST, a ; is mon protected by mist?

        # Jump to nz, .moveMissed
        # .skipPlayerMistCheck

        self.A = [wEnemyBattleStatus2]
        # 	bit USING_X_ACCURACY, a ; is the enemy using X Accuracy?

        # 	ret nz ; if so, always hit regardless of accuracy/evasion

        # .calcHitChance

        # self.CalcHitChance()  #  scale the move accuracy according to attacker's accuracy and target's evasion
        self.A = [wPlayerMoveAccuracy]
        self.B = self.A
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .doAccuracyCheck
        self.A = [wEnemyMoveAccuracy]
        self.B = self.A
        # .doAccuracyCheck

        # ; if the random number generated is greater than or equal to the scaled accuracy, the move misses

        # ; note that this means that even the highest accuracy is still just a 255/256 chance, not 100%

        # self.BattleRandom()
        # Compare A with b
        # Jump to nc, .moveMissed
        return
        # .moveMissed

        self.A = 0
        self.HL = wDamage  #  zero the damage
        # 	ld [hli], a

        # 	ld [hl], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [wMoveMissed], a

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .playerTurn2
        # .enemyTurn2

        self.HL = wEnemyBattleStatus1
        # 	res USING_TRAPPING_MOVE, [hl] ; end multi-turn attack e.g. wrap

        return
        # .playerTurn2

        self.HL = wPlayerBattleStatus1
        # 	res USING_TRAPPING_MOVE, [hl] ; end multi-turn attack e.g. wrap

        return
        # 

        # ; values for player turn

        # LABEL: CalcHitChance
        self.HL = wPlayerMoveAccuracy
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.A = [wPlayerMonAccuracyMod]
        self.B = self.A
        self.A = [wEnemyMonEvasionMod]
        self.C = self.A
        # Jump to z, .next
        # ; values for enemy turn

        self.HL = wEnemyMoveAccuracy
        self.A = [wEnemyMonAccuracyMod]
        self.B = self.A
        self.A = [wPlayerMonEvasionMod]
        self.C = self.A
        # .next

        self.A = 0x0e
        self.A = (self.A - self.C) & 0xFF
        self.C = self.A  #  c = 14 - EVASIONMOD (this "reflects" the value over 7, so that an increase in the target's evasion
        # 	       ; decreases the hit chance instead of increasing the hit chance)

        # ; zero the high bytes of the multiplicand

        self.A = 0
        # 	ldh [hMultiplicand], a

        # 	ldh [hMultiplicand + 1], a

        self.A = [hl]
        # 	ldh [hMultiplicand + 2], a ; set multiplicand to move accuracy

        # Stack operation: push hl
        self.D = 0x02  #  loop has two iterations
        # ; loop to do the calculations, the first iteration multiplies by the accuracy ratio and

        # ; the second iteration multiplies by the evasion ratio

        # .loop

        # Stack operation: push bc
        self.HL = StatModifierRatios  #  stat modifier ratios
        self.B = (self.B - 1) & 0xFF
        # 	sla b

        self.C = self.B
        self.B = 0x00
        self.HL = (self.HL + BC) & 0xFF  #  hl = address of stat modifier ratio
        # Stack operation: pop bc
        self.A = [hli]
        # 	ldh [hMultiplier], a ; set multiplier to the numerator of the ratio

        # self.Multiply()
        self.A = [hl]
        # 	ldh [hDivisor], a ; set divisor to the the denominator of the ratio

        # 	                 ; (the dividend is the product of the previous multiplication)

        self.B = 0x04  #  number of bytes in the dividend
        # self.Divide()
        # 	ldh a, [hQuotient + 3]

        self.B = self.A
        # 	ldh a, [hQuotient + 2]

        self.A = self.A | self.B
        # Jump to nz, .nextCalculation
        # ; make sure the result is always at least one

        # 	ldh [hQuotient + 2], a

        self.A = 0x01
        # 	ldh [hQuotient + 3], a

        # .nextCalculation

        self.B = self.C
        self.D = (self.D - 1) & 0xFF
        # Jump to nz, .loop
        # 	ldh a, [hQuotient + 2]

        self.A = self.A & self.A  #  is the calculated hit chance over 0xFF?
        # 	ldh a, [hQuotient + 3]

        # Jump to z, .storeAccuracy
        # ; if calculated hit chance over 0xFF

        self.A = 0xff  #  set the hit chance to 0xFF
        # .storeAccuracy

        # Stack operation: pop hl
        # 	ld [hl], a ; store the hit chance in the move accuracy variable

        return
        # 

        # ; multiplies damage by a random percentage from ~85% to 100%

        # LABEL: RandomizeDamage
        self.HL = wDamage
        self.A = [hli]
        self.A = self.A & self.A
        # Jump to nz, .DamageGreaterThanOne
        self.A = [hl]
        # Compare A with 2
        # 	ret c ; return if damage is equal to 0 or 1

        # .DamageGreaterThanOne

        self.A = 0
        # 	ldh [hMultiplicand], a

        self.HL = (self.HL - 1) & 0xFF
        self.A = [hli]
        # 	ldh [hMultiplicand + 1], a

        self.A = [hl]
        # 	ldh [hMultiplicand + 2], a

        # ; loop until a random number greater than or equal to 217 is generated

        # .loop

        # self.BattleRandom()
        # 	rrca

        # Compare A with 85 percent + 1
        # Jump to c, .loop
        # 	ldh [hMultiplier], a

        # self.Multiply()  #  multiply damage by the random number, which is in the range [217, 255]
        self.A = 255
        # 	ldh [hDivisor], a

        self.B = 0x4
        # self.Divide()  #  divide the result by 255
        # ; store the modified damage

        # 	ldh a, [hQuotient + 2]

        self.HL = wDamage
        # 	ld [hli], a

        # 	ldh a, [hQuotient + 3]

        # 	ld [hl], a

        return
        # 

        # ; for more detailed commentary, see equivalent function for player side (ExecutePlayerMove)

        # LABEL: ExecuteEnemyMove
        self.A = [wEnemySelectedMove]
        # 	ASSERT CANNOT_MOVE == $ff

        self.A = (self.A + 1) & 0xFF
        # Jump to z, ExecuteEnemyMoveDone
        # self.PrintGhostText()
        # Jump to z, ExecuteEnemyMoveDone
        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # Jump to nz, .executeEnemyMove
        self.B = 0x1
        self.A = [wSerialExchangeNybbleReceiveData]
        # Compare A with LINKBATTLE_STRUGGLE
        # Jump to z, .executeEnemyMove
        # Compare A with 4
        # 	ret nc

        # .executeEnemyMove

        self.HL = wAILayer2Encouragement
        # 	inc [hl]

        self.A = 0
        # 	ld [wMoveMissed], a

        # 	ld [wMoveDidntMiss], a

        self.A = EFFECTIVE
        # 	ld [wDamageMultipliers], a

        # self.CheckEnemyStatusConditions()
        # Jump to nz, .enemyHasNoSpecialConditions
        # Jump to hl
        # .enemyHasNoSpecialConditions

        self.HL = wEnemyBattleStatus1
        # 	bit CHARGING_UP, [hl] ; is the enemy charging up for attack?

        # Jump to nz, EnemyCanExecuteChargingMove  #  if so, jump
        # self.GetCurrentMove()
        # 

        # LABEL: CheckIfEnemyNeedsToChargeUp
        self.A = [wEnemyMoveEffect]
        # Compare A with CHARGE_EFFECT
        # Jump to z, JumpMoveEffect
        # Compare A with FLY_EFFECT
        # Jump to z, JumpMoveEffect
        # Jump to EnemyCanExecuteMove
        # LABEL: EnemyCanExecuteChargingMove
        self.HL = wEnemyBattleStatus1
        # 	res CHARGING_UP, [hl] ; no longer charging up for attack

        # 	res INVULNERABLE, [hl] ; no longer invulnerable to typical attacks

        self.A = [wEnemyMoveNum]
        # 	ld [wNameListIndex], a

        self.A = BANK(MoveNames)
        # 	ld [wPredefBank], a

        self.A = MOVE_NAME
        # 	ld [wNameListType], a

        # self.GetName()
        self.DE = wNameBuffer
        # self.CopyToStringBuffer()
        # LABEL: EnemyCanExecuteMove
        self.A = 0
        # 	ld [wMonIsDisobedient], a

        # self.PrintMonName1Text()
        self.A = [wEnemyMoveEffect]
        self.HL = ResidualEffects1
        self.DE = 0x1
        # self.IsInArray()
        # Jump to c, JumpMoveEffect
        self.A = [wEnemyMoveEffect]
        self.HL = SpecialEffectsCont
        self.DE = 0x1
        # self.IsInArray()
        # self.c, JumpMoveEffect()
        # LABEL: EnemyCalcMoveDamage
        # self.SwapPlayerAndEnemyLevels()
        self.A = [wEnemyMoveEffect]
        self.HL = SetDamageEffects
        self.DE = 0x1
        # self.IsInArray()
        # Jump to c, EnemyMoveHitTest
        # self.CriticalHitTest()
        # self.HandleCounterMove()
        # Jump to z, HandleIfEnemyMoveMissed
        # self.SwapPlayerAndEnemyLevels()
        # self.GetDamageVarsForEnemyAttack()
        # self.SwapPlayerAndEnemyLevels()
        # self.CalculateDamage()
        # Jump to z, EnemyCheckIfFlyOrChargeEffect
        # self.AdjustDamageForMoveType()
        # self.RandomizeDamage()
        # 

        # LABEL: EnemyMoveHitTest
        # self.MoveHitTest()
        # LABEL: HandleIfEnemyMoveMissed
        self.A = [wMoveMissed]
        self.A = self.A & self.A
        # Jump to z, .moveDidNotMiss
        self.A = [wEnemyMoveEffect]
        # Compare A with EXPLODE_EFFECT
        # Jump to z, HandleExplosionMiss
        # Jump to EnemyCheckIfFlyOrChargeEffect
        # .moveDidNotMiss

        # self.SwapPlayerAndEnemyLevels()
        # 

        # LABEL: GetEnemyAnimationType
        self.A = [wEnemyMoveEffect]
        self.A = self.A & self.A
        self.A = ANIMATIONTYPE_SHAKE_SCREEN_VERTICALLY
        # Jump to z, PlayEnemyMoveAnimation
        self.A = ANIMATIONTYPE_SHAKE_SCREEN_HORIZONTALLY_HEAVY
        # Jump to PlayEnemyMoveAnimation
        # LABEL: HandleExplosionMiss
        # self.SwapPlayerAndEnemyLevels()
        self.A = 0
        # LABEL: PlayEnemyMoveAnimation
        # Stack operation: push af
        self.A = [wEnemyBattleStatus2]
        # 	bit HAS_SUBSTITUTE_UP, a ; does mon have a substitute?

        self.HL = HideSubstituteShowMonAnim
        self.B = BANK(HideSubstituteShowMonAnim)
        # self.nz, Bankswitch()
        # Stack operation: pop af
        # 	ld [wAnimationType], a

        self.A = [wEnemyMoveNum]
        # self.PlayMoveAnimation()
        # self.HandleExplodingAnimation()
        # self.DrawEnemyHUDAndHPBar()
        self.A = [wEnemyBattleStatus2]
        # 	bit HAS_SUBSTITUTE_UP, a ; does mon have a substitute?

        self.HL = ReshowSubstituteAnim
        self.B = BANK(ReshowSubstituteAnim)
        # self.nz, Bankswitch()  #  slide the substitute's sprite out
        # Jump to EnemyCheckIfMirrorMoveEffect
        # 

        # LABEL: EnemyCheckIfFlyOrChargeEffect
        # self.SwapPlayerAndEnemyLevels()
        self.C = 30
        # self.DelayFrames()
        self.A = [wEnemyMoveEffect]
        # Compare A with FLY_EFFECT
        # Jump to z, .playAnim
        # Compare A with CHARGE_EFFECT
        # Jump to z, .playAnim
        # Jump to EnemyCheckIfMirrorMoveEffect
        # .playAnim

        self.A = 0
        # 	ld [wAnimationType], a

        self.A = STATUS_AFFECTED_ANIM
        # self.PlayMoveAnimation()
        # LABEL: EnemyCheckIfMirrorMoveEffect
        self.A = [wEnemyMoveEffect]
        # Compare A with MIRROR_MOVE_EFFECT
        # Jump to nz, .notMirrorMoveEffect
        # self.MirrorMoveCopyMove()
        # Jump to z, ExecuteEnemyMoveDone
        # Jump to CheckIfEnemyNeedsToChargeUp
        # .notMirrorMoveEffect

        # Compare A with METRONOME_EFFECT
        # Jump to nz, .notMetronomeEffect
        # self.MetronomePickMove()
        # Jump to CheckIfEnemyNeedsToChargeUp
        # .notMetronomeEffect

        self.A = [wEnemyMoveEffect]
        self.HL = ResidualEffects2
        self.DE = 0x1
        # self.IsInArray()
        # Jump to c, JumpMoveEffect
        self.A = [wMoveMissed]
        self.A = self.A & self.A
        # Jump to z, .moveDidNotMiss
        # self.PrintMoveFailureText()
        self.A = [wEnemyMoveEffect]
        # Compare A with EXPLODE_EFFECT
        # Jump to z, .handleExplosionMiss
        # Jump to ExecuteEnemyMoveDone
        # .moveDidNotMiss

        # self.ApplyAttackToPlayerPokemon()
        # self.PrintCriticalOHKOText()
        # 	callfar DisplayEffectiveness

        self.A = 1
        # 	ld [wMoveDidntMiss], a

        # .handleExplosionMiss

        self.A = [wEnemyMoveEffect]
        self.HL = AlwaysHappenSideEffects
        self.DE = 0x1
        # self.IsInArray()
        # self.c, JumpMoveEffect()
        self.HL = wBattleMonHP
        self.A = [hli]
        self.B = [hl]
        self.A = self.A | self.B
        # 	ret z

        # self.HandleBuildingRage()
        self.HL = wEnemyBattleStatus1
        # 	bit ATTACKING_MULTIPLE_TIMES, [hl] ; is mon hitting multiple times? (example: double kick)

        # Jump to z, .notMultiHitMove
        # Stack operation: push hl
        self.HL = wEnemyNumAttacksLeft
        # 	dec [hl]

        # Stack operation: pop hl
        # Jump to nz, GetEnemyAnimationType
        # 	res ATTACKING_MULTIPLE_TIMES, [hl] ; mon is no longer hitting multiple times

        self.HL = HitXTimesText
        # self.PrintText()
        self.A = 0
        # 	ld [wEnemyNumHits], a

        # .notMultiHitMove

        self.A = [wEnemyMoveEffect]
        self.A = self.A & self.A
        # Jump to z, ExecuteEnemyMoveDone
        self.HL = SpecialEffects
        self.DE = 0x1
        # self.IsInArray()
        # self.nc, JumpMoveEffect()
        # Jump to ExecuteEnemyMoveDone
        # 

        # LABEL: HitXTimesText
        # 	text_far _HitXTimesText

        # 	text_end

        # 

        # LABEL: ExecuteEnemyMoveDone
        self.B = 0x1
        return
        # 

        # ; checks for various status conditions affecting the enemy mon

        # ; stores whether the mon cannot use a move this turn in Z flag

        # LABEL: CheckEnemyStatusConditions
        self.HL = wEnemyMonStatus
        self.A = [hl]
        self.A = self.A & SLP_MASK
        # Jump to z, .checkIfFrozen
        self.A = (self.A - 1) & 0xFF  #  decrement number of turns left
        # 	ld [wEnemyMonStatus], a

        self.A = self.A & self.A
        # Jump to z, .wokeUp  #  if the number of turns hit 0, wake up
        self.HL = FastAsleepText
        # self.PrintText()
        self.A = 0
        # 	ld [wAnimationType], a

        self.A = SLP_ANIM
        # self.PlayMoveAnimation()
        # Jump to .sleepDone
        # .wokeUp

        self.HL = WokeUpText
        # self.PrintText()
        # .sleepDone

        self.A = 0
        # 	ld [wEnemyUsedMove], a

        self.HL = ExecuteEnemyMoveDone  #  enemy can't move this turn
        # Jump to .enemyReturnToHL
        # .checkIfFrozen

        # 	bit FRZ, [hl]

        # Jump to z, .checkIfTrapped
        self.HL = IsFrozenText
        # self.PrintText()
        self.A = 0
        # 	ld [wEnemyUsedMove], a

        self.HL = ExecuteEnemyMoveDone  #  enemy can't move this turn
        # Jump to .enemyReturnToHL
        # .checkIfTrapped

        self.A = [wPlayerBattleStatus1]
        # 	bit USING_TRAPPING_MOVE, a ; is the player using a multi-turn attack like warp

        # Jump to z, .checkIfFlinched
        self.HL = CantMoveText
        # self.PrintText()
        self.HL = ExecuteEnemyMoveDone  #  enemy can't move this turn
        # Jump to .enemyReturnToHL
        # .checkIfFlinched

        self.HL = wEnemyBattleStatus1
        # 	bit FLINCHED, [hl] ; check if enemy mon flinched

        # Jump to z, .checkIfMustRecharge
        # 	res FLINCHED, [hl]

        self.HL = FlinchedText
        # self.PrintText()
        self.HL = ExecuteEnemyMoveDone  #  enemy can't move this turn
        # Jump to .enemyReturnToHL
        # .checkIfMustRecharge

        self.HL = wEnemyBattleStatus2
        # 	bit NEEDS_TO_RECHARGE, [hl] ; check if enemy mon has to recharge after using a move

        # Jump to z, .checkIfAnyMoveDisabled
        # 	res NEEDS_TO_RECHARGE, [hl]

        self.HL = MustRechargeText
        # self.PrintText()
        self.HL = ExecuteEnemyMoveDone  #  enemy can't move this turn
        # Jump to .enemyReturnToHL
        # .checkIfAnyMoveDisabled

        self.HL = wEnemyDisabledMove
        self.A = [hl]
        self.A = self.A & self.A
        # Jump to z, .checkIfConfused
        self.A = (self.A - 1) & 0xFF  #  decrement disable counter
        # 	ld [hl], a

        self.A = self.A & $F  #  did disable counter hit 0?
        # Jump to nz, .checkIfConfused
        # 	ld [hl], a

        # 	ld [wEnemyDisabledMoveNumber], a

        self.HL = DisabledNoMoreText
        # self.PrintText()
        # .checkIfConfused

        self.A = [wEnemyBattleStatus1]
        # 	add a ; check if enemy mon is confused

        # Jump to nc, .checkIfTriedToUseDisabledMove
        self.HL = wEnemyConfusedCounter
        # 	dec [hl]

        # Jump to nz, .isConfused
        self.HL = wEnemyBattleStatus1
        # 	res CONFUSED, [hl] ; if confused counter hit 0, reset confusion status

        self.HL = ConfusedNoMoreText
        # self.PrintText()
        # Jump to .checkIfTriedToUseDisabledMove
        # .isConfused

        self.HL = IsConfusedText
        # self.PrintText()
        self.A = 0
        # 	ld [wAnimationType], a

        self.A = CONF_ANIM
        # self.PlayMoveAnimation()
        # self.BattleRandom()
        # Compare A with $80
        # Jump to c, .checkIfTriedToUseDisabledMove
        self.HL = wEnemyBattleStatus1
        self.A = [hl]
        self.A = self.A & 1 << CONFUSED  #  if mon hurts itself, clear every other status from wEnemyBattleStatus1
        # 	ld [hl], a

        self.HL = HurtItselfText
        # self.PrintText()
        self.HL = wBattleMonDefense
        self.A = [hli]
        # Stack operation: push af
        self.A = [hld]
        # Stack operation: push af
        self.A = [wEnemyMonDefense]
        # 	ld [hli], a

        self.A = [wEnemyMonDefense + 1]
        # 	ld [hl], a

        self.HL = wEnemyMoveEffect
        # Stack operation: push hl
        self.A = [hl]
        # Stack operation: push af
        self.A = 0
        # 	ld [hli], a

        # 	ld [wCriticalHitOrOHKO], a

        self.A = 40
        # 	ld [hli], a

        self.A = 0
        # 	ld [hl], a

        # self.GetDamageVarsForEnemyAttack()
        # self.CalculateDamage()
        # Stack operation: pop af
        # Stack operation: pop hl
        # 	ld [hl], a

        self.HL = wBattleMonDefense + 1
        # Stack operation: pop af
        # 	ld [hld], a

        # Stack operation: pop af
        # 	ld [hl], a

        self.A = 0
        # 	ld [wAnimationType], a

        # 	ldh [hWhoseTurn], a

        self.A = POUND
        # self.PlayMoveAnimation()
        self.A = 0x1
        # 	ldh [hWhoseTurn], a

        # self.ApplyDamageToEnemyPokemon()
        # Jump to .monHurtItselfOrFullyParalysed
        # .checkIfTriedToUseDisabledMove

        # ; prevents a disabled move that was selected before being disabled from being used

        self.A = [wEnemyDisabledMoveNumber]
        self.A = self.A & self.A
        # Jump to z, .checkIfParalysed
        self.HL = wEnemySelectedMove
        # Compare A with [hl]
        # Jump to nz, .checkIfParalysed
        # self.PrintMoveIsDisabledText()
        self.HL = ExecuteEnemyMoveDone  #  if a disabled move was somehow selected, player can't move this turn
        # Jump to .enemyReturnToHL
        # .checkIfParalysed

        self.HL = wEnemyMonStatus
        # 	bit PAR, [hl]

        # Jump to z, .checkIfUsingBide
        # self.BattleRandom()
        # Compare A with 25 percent  #  chance to be fully paralysed
        # Jump to nc, .checkIfUsingBide
        self.HL = FullyParalyzedText
        # self.PrintText()
        # .monHurtItselfOrFullyParalysed

        self.HL = wEnemyBattleStatus1
        self.A = [hl]
        # 	; clear bide, thrashing about, charging up, and multi-turn moves such as warp

        self.A = self.A & ~((1 << STORING_ENERGY) | (1 << THRASHING_ABOUT) | (1 << CHARGING_UP) | (1 << USING_TRAPPING_MOVE))
        # 	ld [hl], a

        self.A = [wEnemyMoveEffect]
        # Compare A with FLY_EFFECT
        # Jump to z, .flyOrChargeEffect
        # Compare A with CHARGE_EFFECT
        # Jump to z, .flyOrChargeEffect
        # Jump to .notFlyOrChargeEffect
        # .flyOrChargeEffect

        self.A = 0
        # 	ld [wAnimationType], a

        self.A = STATUS_AFFECTED_ANIM
        # self.PlayMoveAnimation()
        # .notFlyOrChargeEffect

        self.HL = ExecuteEnemyMoveDone
        # Jump to .enemyReturnToHL  #  if using a two-turn move, enemy needs to recharge the first turn
        # .checkIfUsingBide

        self.HL = wEnemyBattleStatus1
        # 	bit STORING_ENERGY, [hl] ; is mon using bide?

        # Jump to z, .checkIfThrashingAbout
        self.A = 0
        # 	ld [wEnemyMoveNum], a

        self.HL = wDamage
        self.A = [hli]
        self.B = self.A
        self.C = [hl]
        self.HL = wEnemyBideAccumulatedDamage + 1
        self.A = [hl]
        # 	add c ; accumulate damage taken

        # 	ld [hld], a

        self.A = [hl]
        # 	adc b

        # 	ld [hl], a

        self.HL = wEnemyNumAttacksLeft
        # 	dec [hl] ; did Bide counter hit 0?

        # Jump to z, .unleashEnergy
        self.HL = ExecuteEnemyMoveDone
        # Jump to .enemyReturnToHL  #  unless mon unleashes energy, can't move this turn
        # .unleashEnergy

        self.HL = wEnemyBattleStatus1
        # 	res STORING_ENERGY, [hl] ; not using bide any more

        self.HL = UnleashedEnergyText
        # self.PrintText()
        self.A = 0x1
        # 	ld [wEnemyMovePower], a

        self.HL = wEnemyBideAccumulatedDamage + 1
        self.A = [hld]
        # 	add a

        self.B = self.A
        # 	ld [wDamage + 1], a

        self.A = [hl]
        # 	rl a ; double the damage

        # 	ld [wDamage], a

        self.A = self.A | self.B
        # Jump to nz, .next
        self.A = 0x1
        # 	ld [wMoveMissed], a

        # .next

        self.A = 0
        # 	ld [hli], a

        # 	ld [hl], a

        self.A = BIDE
        # 	ld [wEnemyMoveNum], a

        # self.SwapPlayerAndEnemyLevels()
        self.HL = HandleIfEnemyMoveMissed  #  skip damage calculation, DecrementPP and MoveHitTest
        # Jump to .enemyReturnToHL
        # .checkIfThrashingAbout

        # 	bit THRASHING_ABOUT, [hl] ; is mon using thrash or petal dance?

        # Jump to z, .checkIfUsingMultiturnMove
        self.A = 0xTHRAS
        # 	ld [wEnemyMoveNum], a

        self.HL = ThrashingAboutText
        # self.PrintText()
        self.HL = wEnemyNumAttacksLeft
        # 	dec [hl] ; did Thrashing About counter hit 0?

        self.HL = EnemyCalcMoveDamage  #  skip DecrementPP
        # Jump to nz, .enemyReturnToHL
        # Stack operation: push hl
        self.HL = wEnemyBattleStatus1
        # 	res THRASHING_ABOUT, [hl] ; mon is no longer using thrash or petal dance

        # 	set CONFUSED, [hl] ; mon is now confused

        # self.BattleRandom()
        self.A = self.A & $3
        self.A = (self.A + 1) & 0xFF
        self.A = (self.A + 1) & 0xFF  #  confused for 2-5 turns
        # 	ld [wEnemyConfusedCounter], a

        # Stack operation: pop hl  #  skip DecrementPP
        # Jump to .enemyReturnToHL
        # .checkIfUsingMultiturnMove

        # 	bit USING_TRAPPING_MOVE, [hl] ; is mon using multi-turn move?

        # Jump to z, .checkIfUsingRage
        self.HL = AttackContinuesText
        # self.PrintText()
        self.HL = wEnemyNumAttacksLeft
        # 	dec [hl] ; did multi-turn move end?

        self.HL = GetEnemyAnimationType  #  if it didn't, skip damage calculation (deal damage equal to last hit),
        # 	                             ; DecrementPP and MoveHitTest

        # Jump to nz, .enemyReturnToHL
        # Jump to .enemyReturnToHL
        # .checkIfUsingRage

        self.A = [wEnemyBattleStatus2]
        # 	bit USING_RAGE, a ; is mon using rage?

        # Jump to z, .checkEnemyStatusConditionsDone  #  if we made it this far, mon can move normally this turn
        self.A = RAGE
        # 	ld [wNamedObjectIndex], a

        # self.GetMoveName()
        # self.CopyToStringBuffer()
        self.A = 0
        # 	ld [wEnemyMoveEffect], a

        self.HL = EnemyCanExecuteMove
        # Jump to .enemyReturnToHL
        # .enemyReturnToHL

        self.A = 0  #  set Z flag
        return
        # .checkEnemyStatusConditionsDone

        self.A = 0x1
        self.A = self.A & self.A  #  clear Z flag
        return
        # 

        # LABEL: GetCurrentMove
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .player
        self.DE = wEnemyMoveNum
        self.A = [wEnemySelectedMove]
        # Jump to .selected
        # .player

        self.DE = wPlayerMoveNum
        # 	; Apply InitBattleVariables to TestBattle.

        self.A = [wStatusFlags7]
        # 	bit BIT_TEST_BATTLE, a

        self.A = [wTestBattlePlayerSelectedMove]
        # Jump to nz, .selected
        self.A = [wPlayerSelectedMove]
        # .selected

        # 	ld [wNameListIndex], a

        self.A = (self.A - 1) & 0xFF
        self.HL = Moves
        self.BC = 0xMOVE_LENGT
        # self.AddNTimes()
        self.A = BANK(Moves)
        # self.FarCopyData()
        # 

        self.A = BANK(MoveNames)
        # 	ld [wPredefBank], a

        self.A = MOVE_NAME
        # 	ld [wNameListType], a

        # self.GetName()
        self.DE = wNameBuffer
        # Jump to CopyToStringBuffer
        # 

        # LABEL: LoadEnemyMonData
        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # Jump to z, LoadEnemyMonFromParty
        self.A = [wEnemyMonSpecies2]
        # 	ld [wEnemyMonSpecies], a

        # 	ld [wCurSpecies], a

        # self.GetMonHeader()
        self.A = [wEnemyBattleStatus3]
        # 	bit TRANSFORMED, a ; is enemy mon transformed?

        self.HL = wTransformedEnemyMonOriginalDVs  #  original DVs before transforming
        self.A = [hli]
        self.B = [hl]
        # Jump to nz, .storeDVs
        self.A = [wIsInBattle]
        # Compare A with $2  #  is it a trainer battle?
        # ; fixed DVs for trainer mon

        self.A = ATKDEFDV_TRAINER
        self.B = SPDSPCDV_TRAINER
        # Jump to z, .storeDVs
        # ; random DVs for wild mon

        # self.BattleRandom()
        self.B = self.A
        # self.BattleRandom()
        # .storeDVs

        self.HL = wEnemyMonDVs
        # 	ld [hli], a

        # 	ld [hl], b

        self.DE = wEnemyMonLevel
        self.A = [wCurEnemyLevel]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.B = 0x0
        self.HL = wEnemyMonHP
        # Stack operation: push hl
        # self.CalcStats()
        # Stack operation: pop hl
        self.A = [wIsInBattle]
        # Compare A with $2  #  is it a trainer battle?
        # Jump to z, .copyHPAndStatusFromPartyData
        self.A = [wEnemyBattleStatus3]
        # 	bit TRANSFORMED, a ; is enemy mon transformed?

        # Jump to nz, .copyTypes  #  if transformed, jump
        # ; if it's a wild mon and not transformed, init the current HP to max HP and the status to 0

        self.A = [wEnemyMonMaxHP]
        # 	ld [hli], a

        self.A = [wEnemyMonMaxHP+1]
        # 	ld [hli], a

        self.A = 0
        self.HL = (self.HL + 1) & 0xFF
        # 	ld [hl], a ; init status to 0

        # Jump to .copyTypes
        # ; if it's a trainer mon, copy the HP and status from the enemy party data

        # .copyHPAndStatusFromPartyData

        self.HL = wEnemyMon1HP
        self.A = [wWhichPokemon]
        self.BC = wEnemyMon2 - wEnemyMon1
        # self.AddNTimes()
        self.A = [hli]
        # 	ld [wEnemyMonHP], a

        self.A = [hli]
        # 	ld [wEnemyMonHP + 1], a

        self.A = [wWhichPokemon]
        # 	ld [wEnemyMonPartyPos], a

        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]
        # 	ld [wEnemyMonStatus], a

        # Jump to .copyTypes
        # .copyTypes

        self.HL = wMonHTypes
        self.DE = wEnemyMonType
        self.A = [hli]  #  copy type 1
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hli]  #  copy type 2
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hli]  #  copy catch rate
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [wIsInBattle]
        # Compare A with $2  #  is it a trainer battle?
        # Jump to nz, .copyStandardMoves
        # ; if it's a trainer battle, copy moves from enemy party data

        self.HL = wEnemyMon1Moves
        self.A = [wWhichPokemon]
        self.BC = wEnemyMon2 - wEnemyMon1
        # self.AddNTimes()
        self.BC = NUM_MOVES
        # self.CopyData()
        # Jump to .loadMovePPs
        # .copyStandardMoves

        # ; for a wild mon, first copy default moves from the mon header

        self.HL = wMonHMoves
        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hl]
        # 	ld [de], a

        self.DE = (self.DE - 1) & 0xFF
        self.DE = (self.DE - 1) & 0xFF
        self.DE = (self.DE - 1) & 0xFF
        self.A = 0
        # 	ld [wLearningMovesFromDayCare], a

        # 	predef WriteMonMoves ; get moves based on current level

        # .loadMovePPs

        self.HL = wEnemyMonMoves
        self.DE = wEnemyMonPP - 1
        # 	predef LoadMovePPs

        self.HL = wMonHBaseStats
        self.DE = wEnemyMonBaseStats
        self.B = NUM_STATS
        # .copyBaseStatsLoop

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .copyBaseStatsLoop
        self.HL = wMonHCatchRate
        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hl]  #  base exp
        # 	ld [de], a

        self.A = [wEnemyMonSpecies2]
        # 	ld [wNamedObjectIndex], a

        # self.GetMonName()
        self.HL = wNameBuffer
        self.DE = wEnemyMonNick
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        self.A = [wEnemyMonSpecies2]
        # 	ld [wPokedexNum], a

        # 	predef IndexToPokedex

        self.A = [wPokedexNum]
        self.A = (self.A - 1) & 0xFF
        self.C = self.A
        self.B = FLAG_SET
        self.HL = wPokedexSeen
        # 	predef FlagActionPredef ; mark this mon as seen in the pokedex

        self.HL = wEnemyMonLevel
        self.DE = wEnemyMonUnmodifiedLevel
        self.BC = 1 + NUM_STATS * 2
        # self.CopyData()
        self.A = 0x7  #  default stat mod
        self.B = NUM_STAT_MODS  #  number of stat mods
        self.HL = wEnemyMonStatMods
        # .statModLoop

        # 	ld [hli], a

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .statModLoop
        return
        # 

        # ; calls BattleTransition to show the battle transition animation and initializes some battle variables

        # LABEL: DoBattleTransitionAndInitBattleVariables
        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # Jump to nz, .next
        # ; link battle

        self.A = 0
        # 	ld [wMenuJoypadPollCount], a

        # 	callfar DisplayLinkBattleVersusTextBox

        self.A = 0x1
        # 	ld [wUpdateSpritesEnabled], a

        # self.ClearScreen()
        # .next

        # self.DelayFrame()
        # 	predef BattleTransition

        # 	callfar LoadHudAndHpBarAndStatusTilePatterns

        self.A = 0x1
        # 	ldh [hAutoBGTransferEnabled], a

        self.A = 0xff
        # 	ld [wUpdateSpritesEnabled], a

        # self.ClearSprites()
        # self.ClearScreen()
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # 	ldh [hWY], a

        # 	ldh [rWY], a

        # 	ldh [hTileAnimations], a

        self.HL = wPlayerStatsToDouble
        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hl], a

        # 	ld [wPlayerDisabledMove], a

        return
        # 

        # ; swaps the level values of the BattleMon and EnemyMon structs

        # LABEL: SwapPlayerAndEnemyLevels
        # Stack operation: push bc
        self.A = [wBattleMonLevel]
        self.B = self.A
        self.A = [wEnemyMonLevel]
        # 	ld [wBattleMonLevel], a

        self.A = self.B
        # 	ld [wEnemyMonLevel], a

        # Stack operation: pop bc
        return
        # 

        # ; loads either red back pic or old man back pic

        # ; also writes OAM data and loads tile patterns for the Red or Old Man back sprite's head

        # ; (for use when scrolling the player sprite and enemy's silhouettes on screen)

        # LABEL: LoadPlayerBackPic
        self.A = [wBattleType]
        self.A = (self.A - 1) & 0xFF  #  is it the old man tutorial?
        self.DE = RedPicBack
        # Jump to nz, .next
        self.DE = OldManPicBack
        # .next

        self.A = BANK(RedPicBack)
        # 	ASSERT BANK(RedPicBack) == BANK(OldManPicBack)

        # self.UncompressSpriteFromDE()
        # 	predef ScaleSpriteByTwo

        self.HL = wShadowOAM
        self.A = 0
        # 	ldh [hOAMTile], a ; initial tile number

        self.B = 0x7  #  7 columns
        self.E = 0xa0  #  X for the left-most column
        # .loop ; each loop iteration writes 3 OAM entries in a vertical column

        self.C = 0x3  #  3 tiles per column
        self.D = 0x38  #  Y for the top of each column
        # .innerLoop ; each loop iteration writes 1 OAM entry in the column

        # 	ld [hl], d ; OAM Y

        self.HL = (self.HL + 1) & 0xFF
        # 	ld [hl], e ; OAM X

        self.A = 0x8  #  height of tile
        # 	add d ; increase Y by height of tile

        self.D = self.A
        self.HL = (self.HL + 1) & 0xFF
        # 	ldh a, [hOAMTile]

        # 	ld [hli], a ; OAM tile number

        self.A = (self.A + 1) & 0xFF  #  increment tile number
        # 	ldh [hOAMTile], a

        self.HL = (self.HL + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .innerLoop
        # 	ldh a, [hOAMTile]

        # 	add $4 ; increase tile number by 4

        # 	ldh [hOAMTile], a

        self.A = 0x8  #  width of tile
        # 	add e ; increase X by width of tile

        self.E = self.A
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        self.DE = vBackPic
        # self.InterlaceMergeSpriteBuffers()
        self.A = RAMG_SRAM_ENABLE
        # 	ld [rRAMG], a

        self.A = 0
        # 	ld [rRAMB], a

        self.HL = vSprites
        self.DE = sSpriteBuffer1
        # 	ldh a, [hLoadedROMBank]

        self.B = self.A
        self.C = 7 * 7
        # self.CopyVideoData()
        self.A = 0
        # 	ld [rRAMG], a

        self.A = 0x31
        # 	ldh [hStartTileID], a

        # 	hlcoord 1, 5

        # 	predef_jump CopyUncompressedPicToTilemap

        # 

        # ; does nothing since no stats are ever selected (barring glitches)

        # LABEL: DoubleOrHalveSelectedStats
        # 	callfar DoubleSelectedStats

        # 	jpfar HalveSelectedStats

        # 

        # LABEL: ScrollTrainerPicAfterBattle
        # 	jpfar _ScrollTrainerPicAfterBattle

        # 

        # LABEL: ApplyBurnAndParalysisPenaltiesToPlayer
        self.A = 0x1
        # Jump to ApplyBurnAndParalysisPenalties
        # 

        # LABEL: ApplyBurnAndParalysisPenaltiesToEnemy
        self.A = 0
        # 

        # LABEL: ApplyBurnAndParalysisPenalties
        # 	ldh [hWhoseTurn], a

        # self.QuarterSpeedDueToParalysis()
        # Jump to HalveAttackDueToBurn
        # 

        # LABEL: QuarterSpeedDueToParalysis
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .playerTurn
        # .enemyTurn ; quarter the player's speed

        self.A = [wBattleMonStatus]
        self.A = self.A & 1 << PAR
        # 	ret z ; return if player not paralysed

        self.HL = wBattleMonSpeed + 1
        self.A = [hld]
        self.B = self.A
        self.A = [hl]
        # 	srl a

        # 	rr b

        # 	srl a

        # 	rr b

        # 	ld [hli], a

        self.A = self.A | self.B
        # Jump to nz, .storePlayerSpeed
        self.B = 1  #  give the player a minimum of at least one speed point
        # .storePlayerSpeed

        # 	ld [hl], b

        return
        # .playerTurn ; quarter the enemy's speed

        self.A = [wEnemyMonStatus]
        self.A = self.A & 1 << PAR
        # 	ret z ; return if enemy not paralysed

        self.HL = wEnemyMonSpeed + 1
        self.A = [hld]
        self.B = self.A
        self.A = [hl]
        # 	srl a

        # 	rr b

        # 	srl a

        # 	rr b

        # 	ld [hli], a

        self.A = self.A | self.B
        # Jump to nz, .storeEnemySpeed
        self.B = 1  #  give the enemy a minimum of at least one speed point
        # .storeEnemySpeed

        # 	ld [hl], b

        return
        # 

        # LABEL: HalveAttackDueToBurn
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .playerTurn
        # .enemyTurn ; halve the player's attack

        self.A = [wBattleMonStatus]
        self.A = self.A & 1 << BRN
        # 	ret z ; return if player not burnt

        self.HL = wBattleMonAttack + 1
        self.A = [hld]
        self.B = self.A
        self.A = [hl]
        # 	srl a

        # 	rr b

        # 	ld [hli], a

        self.A = self.A | self.B
        # Jump to nz, .storePlayerAttack
        self.B = 1  #  give the player a minimum of at least one attack point
        # .storePlayerAttack

        # 	ld [hl], b

        return
        # .playerTurn ; halve the enemy's attack

        self.A = [wEnemyMonStatus]
        self.A = self.A & 1 << BRN
        # 	ret z ; return if enemy not burnt

        self.HL = wEnemyMonAttack + 1
        self.A = [hld]
        self.B = self.A
        self.A = [hl]
        # 	srl a

        # 	rr b

        # 	ld [hli], a

        self.A = self.A | self.B
        # Jump to nz, .storeEnemyAttack
        self.B = 1  #  give the enemy a minimum of at least one attack point
        # .storeEnemyAttack

        # 	ld [hl], b

        return
        # 

        # LABEL: CalculateModifiedStats
        self.C = 0
        # .loop

        # self.CalculateModifiedStat()
        self.C = (self.C + 1) & 0xFF
        self.A = self.C
        # Compare A with NUM_STATS - 1
        # Jump to nz, .loop
        return
        # 

        # ; calculate modified stat for stat c (0 = attack, 1 = defense, 2 = speed, 3 = special)

        # LABEL: CalculateModifiedStat
        # Stack operation: push bc
        # Stack operation: push bc
        self.A = [wCalculateWhoseStats]
        self.A = self.A & self.A
        self.A = self.C
        self.HL = wBattleMonAttack
        self.DE = wPlayerMonUnmodifiedAttack
        self.BC = wPlayerMonStatMods
        # Jump to z, .next
        self.HL = wEnemyMonAttack
        self.DE = wEnemyMonUnmodifiedAttack
        self.BC = wEnemyMonStatMods
        # .next

        # 	add c

        self.C = self.A
        # Jump to nc, .noCarry1
        self.B = (self.B + 1) & 0xFF
        # .noCarry1

        self.A = [bc]
        # Stack operation: pop bc
        self.B = self.A
        # Stack operation: push bc
        # 	sla c

        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.A = self.C
        # 	add e

        self.E = self.A
        # Jump to nc, .noCarry2
        self.D = (self.D + 1) & 0xFF
        # .noCarry2

        # Stack operation: pop bc
        # Stack operation: push hl
        self.HL = StatModifierRatios
        self.B = (self.B - 1) & 0xFF
        # 	sla b

        self.C = self.B
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.A = 0
        # 	ldh [hMultiplicand], a

        self.A = [de]
        # 	ldh [hMultiplicand + 1], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        # 	ldh [hMultiplicand + 2], a

        self.A = [hli]
        # 	ldh [hMultiplier], a

        # self.Multiply()
        self.A = [hl]
        # 	ldh [hDivisor], a

        self.B = 0x4
        # self.Divide()
        # Stack operation: pop hl
        # 	ldh a, [hDividend + 3]

        self.A = (self.A - LOW(MAX_STAT_VALUE)) & 0xFF
        # 	ldh a, [hDividend + 2]

        # 	sbc HIGH(MAX_STAT_VALUE)

        # Jump to c, .storeNewStatValue
        # ; cap the stat at MAX_STAT_VALUE (999)

        self.A = HIGH(MAX_STAT_VALUE)
        # 	ldh [hDividend + 2], a

        self.A = LOW(MAX_STAT_VALUE)
        # 	ldh [hDividend + 3], a

        # .storeNewStatValue

        # 	ldh a, [hDividend + 2]

        # 	ld [hli], a

        self.B = self.A
        # 	ldh a, [hDividend + 3]

        # 	ld [hl], a

        self.A = self.A | self.B
        # Jump to nz, .done
        # 	inc [hl] ; if the stat is 0, bump it up to 1

        # .done

        # Stack operation: pop bc
        return
        # 

        # LABEL: ApplyBadgeStatBoosts
        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # 	ret z ; return if link battle

        self.A = [wObtainedBadges]
        self.B = self.A
        self.HL = wBattleMonAttack
        self.C = 0x4
        # ; the boost is applied for badges whose bit position is even

        # ; the order of boosts matches the order they are laid out in RAM

        # ; Boulder (bit 0) - attack

        # ; Thunder (bit 2) - defense

        # ; Soul (bit 4) - speed

        # ; Volcano (bit 6) - special

        # .loop

        # 	srl b

        # self.c, .applyBoostToStat()
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # 	srl b

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # ; multiply stat at hl by 1.125

        # ; cap stat at MAX_STAT_VALUE

        # .applyBoostToStat

        self.A = [hli]
        self.D = self.A
        self.E = [hl]
        # 	srl d

        # 	rr e

        # 	srl d

        # 	rr e

        # 	srl d

        # 	rr e

        self.A = [hl]
        # 	add e

        # 	ld [hld], a

        self.A = [hl]
        # 	adc d

        # 	ld [hli], a

        self.A = [hld]
        self.A = (self.A - LOW(MAX_STAT_VALUE)) & 0xFF
        self.A = [hl]
        # 	sbc HIGH(MAX_STAT_VALUE)

        # 	ret c

        self.A = HIGH(MAX_STAT_VALUE)
        # 	ld [hli], a

        self.A = LOW(MAX_STAT_VALUE)
        # 	ld [hld], a

        return
        # 

        # LABEL: LoadHudAndHpBarAndStatusTilePatterns
        # self.LoadHpBarAndStatusTilePatterns()
        # 

        # LABEL: LoadHudTilePatterns
        # 	ldh a, [rLCDC]

        # 	add a ; is LCD disabled?

        # Jump to c, .lcdEnabled
        # .lcdDisabled

        self.HL = BattleHudTiles1
        self.DE = vChars2 tile $6d
        self.BC = BattleHudTiles1End - BattleHudTiles1
        self.A = BANK(BattleHudTiles1)
        # self.FarCopyDataDouble()
        self.HL = BattleHudTiles2
        self.DE = vChars2 tile $73
        self.BC = BattleHudTiles3End - BattleHudTiles2
        self.A = BANK(BattleHudTiles2)
        # Jump to FarCopyDataDouble
        # .lcdEnabled

        self.DE = BattleHudTiles1
        self.HL = vChars2 tile $6d
        # 	lb bc, BANK(BattleHudTiles1), (BattleHudTiles1End - BattleHudTiles1) / $8

        # self.CopyVideoDataDouble()
        self.DE = BattleHudTiles2
        self.HL = vChars2 tile $73
        # 	lb bc, BANK(BattleHudTiles2), (BattleHudTiles3End - BattleHudTiles2) / $8

        # Jump to CopyVideoDataDouble
        # 

        # LABEL: PrintEmptyString
        self.HL = .emptyString
        # Jump to PrintText
        # 

        # .emptyString

        # 	db "@"

        # 

        # 

        # LABEL: BattleRandom
        # ; Link battles use a shared PRNG.

        # 

        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # Jump to nz, Random
        # 

        # Stack operation: push hl
        # Stack operation: push bc
        self.A = [wLinkBattleRandomNumberListIndex]
        self.C = self.A
        self.B = 0
        self.HL = wLinkBattleRandomNumberList
        self.HL = (self.HL + BC) & 0xFF
        self.A = (self.A + 1) & 0xFF
        # 	ld [wLinkBattleRandomNumberListIndex], a

        # Compare A with SERIAL_RNS_LENGTH - 1
        self.A = [hl]
        # Stack operation: pop bc
        # Stack operation: pop hl
        # 	vc_hook Unknown_BattleRandom_ret_c

        # 	vc_patch BattleRandom_ret

        # IF DEF(_RED_VC) || DEF(_BLUE_VC)

        return
        # ELSE

        # 	ret c

        # ENDC

        # 	vc_patch_end

        # 

        # ; if we picked the last seed, we need to recalculate the nine seeds

        # Stack operation: push hl
        # Stack operation: push bc
        # Stack operation: push af
        # 

        # ; point to seed 0 so we pick the first number the next time

        self.A = 0
        # 	ld [wLinkBattleRandomNumberListIndex], a

        # 

        self.HL = wLinkBattleRandomNumberList
        self.B = SERIAL_RNS_LENGTH - 1
        # .loop

        self.A = [hl]
        self.C = self.A
        # ; multiply by 5

        # 	add a

        # 	add a

        # 	add c

        # ; add 1

        self.A = (self.A + 1) & 0xFF
        # 	ld [hli], a

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        # 

        # Stack operation: pop af
        # Stack operation: pop bc
        # Stack operation: pop hl
        return
        # 

        # 

        # LABEL: HandleExplodingAnimation
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.HL = wEnemyMonType1
        self.DE = wEnemyBattleStatus1
        self.A = [wPlayerMoveNum]
        # Jump to z, .player
        self.HL = wBattleMonType1
        self.DE = wEnemyBattleStatus1
        self.A = [wEnemyMoveNum]
        # .player

        # Compare A with SELFDESTRUCT
        # Jump to z, .isExplodingMove
        # Compare A with EXPLOSION
        # 	ret nz

        # .isExplodingMove

        self.A = [de]
        # 	bit INVULNERABLE, a ; fly/dig

        # 	ret nz

        self.A = [hli]
        # Compare A with GHOST
        # 	ret z

        self.A = [hl]
        # Compare A with GHOST
        # 	ret z

        self.A = [wMoveMissed]
        self.A = self.A & self.A
        # 	ret nz

        self.A = ANIMATIONTYPE_SHAKE_SCREEN_HORIZONTALLY_LIGHT
        # 	ld [wAnimationType], a

        # 	ASSERT ANIMATIONTYPE_SHAKE_SCREEN_HORIZONTALLY_LIGHT == MEGA_PUNCH

        # 	; ld a, MEGA_PUNCH

        # ; fallthrough

        # LABEL: PlayMoveAnimation
        # 	ld [wAnimationID], a

        # 	vc_hook_red Reduce_move_anim_flashing_Confusion

        # self.Delay3()
        # 	vc_hook_red Reduce_move_anim_flashing_Psychic

        # 	predef_jump MoveAnimation

        # 

        # LABEL: InitBattle:
        self.A = [wCurOpponent]
        self.A = self.A & self.A
        # Jump to z, DetermineWildOpponent
        # 

        # LABEL: InitOpponent
        self.A = [wCurOpponent]
        # 	ld [wCurPartySpecies], a

        # 	ld [wEnemyMonSpecies2], a

        # Jump to InitBattleCommon
        # 

        # LABEL: DetermineWildOpponent
        self.A = [wStatusFlags6]
        # 	bit BIT_DEBUG_MODE, a

        # Jump to z, .notDebugMode
        # 	ldh a, [hJoyHeld]

        # 	bit B_PAD_B, a ; disable wild encounters

        # 	ret nz

        # .notDebugMode

        self.A = [wNumberOfNoRandomBattleStepsLeft]
        self.A = self.A & self.A
        # 	ret nz

        # 	callfar TryDoWildEncounter

        # 	ret nz

        # LABEL: InitBattleCommon
        self.A = [wMapPalOffset]
        # Stack operation: push af
        self.HL = wLetterPrintingDelayFlags
        self.A = [hl]
        # Stack operation: push af
        # 	res BIT_TEXT_DELAY, [hl] ; no delay

        # 	callfar InitBattleVariables

        self.A = [wEnemyMonSpecies2]
        self.A = (self.A - OPP_ID_OFFSET) & 0xFF
        # Jump to c, InitWildBattle
        # 	ld [wTrainerClass], a

        # self.GetTrainerInformation()
        # 	callfar ReadTrainer

        # self.DoBattleTransitionAndInitBattleVariables()
        # self._LoadTrainerPic()
        self.A = 0
        # 	ld [wEnemyMonSpecies2], a

        # 	ldh [hStartTileID], a

        self.A = (self.A - 1) & 0xFF
        # 	ld [wAICount], a

        # 	hlcoord 12, 0

        # 	predef CopyUncompressedPicToTilemap

        self.A = 0xff
        # 	ld [wEnemyMonPartyPos], a

        self.A = 0x2
        # 	ld [wIsInBattle], a

        # Jump to _InitBattleCommon
        # 

        # LABEL: InitWildBattle
        self.A = 0x1
        # 	ld [wIsInBattle], a

        # self.LoadEnemyMonData()
        # self.DoBattleTransitionAndInitBattleVariables()
        self.A = [wCurOpponent]
        # Compare A with RESTLESS_SOUL
        # Jump to z, .isGhost
        # self.IsGhostBattle()
        # Jump to nz, .isNoGhost
        # .isGhost

        self.HL = wMonHSpriteDim
        self.A = 0x66
        # 	ld [hli], a   ; write sprite dimensions

        self.BC = GhostPic
        self.A = self.C
        # 	ld [hli], a   ; write front sprite pointer

        # 	ld [hl], b

        self.HL = wEnemyMonNick  #  set name to "GHOST"
        self.A = "G"
        # 	ld [hli], a

        self.A = "H"
        # 	ld [hli], a

        self.A = "O"
        # 	ld [hli], a

        self.A = "S"
        # 	ld [hli], a

        self.A = "T"
        # 	ld [hli], a

        # 	ld [hl], "@"

        self.A = [wCurPartySpecies]
        # Stack operation: push af
        self.A = MON_GHOST
        # 	ld [wCurPartySpecies], a

        self.DE = vFrontPic
        # self.LoadMonFrontSprite()  #  load ghost sprite
        # Stack operation: pop af
        # 	ld [wCurPartySpecies], a

        # Jump to .spriteLoaded
        # .isNoGhost

        self.DE = vFrontPic
        # self.LoadMonFrontSprite()  #  load mon sprite
        # .spriteLoaded

        self.A = 0
        # 	ld [wTrainerClass], a

        # 	ldh [hStartTileID], a

        # 	hlcoord 12, 0

        # 	predef CopyUncompressedPicToTilemap

        # 

        # ; common code that executes after init battle code specific to trainer or wild battles

        # LABEL: _InitBattleCommon
        self.B = SET_PAL_BATTLE_BLACK
        # self.RunPaletteCommand()
        # self.SlidePlayerAndEnemySilhouettesOnScreen()
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        self.HL = .emptyString
        # self.PrintText()
        # self.SaveScreenTilesToBuffer1()
        # self.ClearScreen()
        self.A = HIGH(vBGMap0)
        # 	ldh [hAutoBGTransferDest + 1], a

        self.A = 0x1
        # 	ldh [hAutoBGTransferEnabled], a

        # self.Delay3()
        self.A = HIGH(vBGMap1)
        # 	ldh [hAutoBGTransferDest + 1], a

        # self.LoadScreenTilesFromBuffer1()
        # 	hlcoord 9, 7

        # 	lb bc, 5, 10

        # self.ClearScreenArea()
        # 	hlcoord 1, 0

        # 	lb bc, 4, 10

        # self.ClearScreenArea()
        # self.ClearSprites()
        self.A = [wIsInBattle]
        self.A = (self.A - 1) & 0xFF  #  is it a wild battle?
        # self.z, DrawEnemyHUDAndHPBar()  #  draw enemy HUD and HP bar if it's a wild battle
        # self.StartBattle()
        # 	callfar EndOfBattle

        # Stack operation: pop af
        # 	ld [wLetterPrintingDelayFlags], a

        # Stack operation: pop af
        # 	ld [wMapPalOffset], a

        self.A = [wSavedTileAnimations]
        # 	ldh [hTileAnimations], a

        # 	scf

        return
        # .emptyString

        # 	db "@"

        # 

        # LABEL: _LoadTrainerPic
        self.A = [wTrainerPicPointer]
        self.E = self.A
        self.A = [wTrainerPicPointer + 1]
        self.D = self.A  #  de contains pointer to trainer pic
        self.A = [wLinkState]
        self.A = self.A & self.A
        self.A = BANK("Trainer Pics")
        # Jump to z, .loadSprite
        self.A = BANK(RedPicFront)
        # .loadSprite

        # self.UncompressSpriteFromDE()
        self.DE = vFrontPic
        self.A = 0x77
        self.C = self.A
        # Jump to LoadUncompressedSpriteData
        # 

        # ; unreferenced

        # LABEL: ResetCryModifiers
        self.A = 0
        # 	ld [wFrequencyModifier], a

        # 	ld [wTempoModifier], a

        # Jump to PlaySound
        # 

        # ; animates the mon "growing" out of the pokeball

        # LABEL: AnimateSendingOutMon
        self.A = [wPredefHL]
        self.H = self.A
        self.A = [wPredefHL + 1]
        self.L = self.A
        # 	ldh a, [hStartTileID]

        # 	ldh [hBaseTileID], a

        self.B = 0x4c
        self.A = [wIsInBattle]
        self.A = self.A & self.A
        # Jump to z, .notInBattle
        # 	add b

        # 	ld [hl], a

        # self.Delay3()
        self.BC = -(SCREEN_WIDTH * 2 + 1)
        self.HL = (self.HL + BC) & 0xFF
        self.A = 1
        # 	ld [wDownscaledMonSize], a

        # 	lb bc, 3, 3

        # 	predef CopyDownscaledMonTiles

        self.C = 4
        # self.DelayFrames()
        self.BC = -(SCREEN_WIDTH * 2 + 1)
        self.HL = (self.HL + BC) & 0xFF
        self.A = 0
        # 	ld [wDownscaledMonSize], a

        # 	lb bc, 5, 5

        # 	predef CopyDownscaledMonTiles

        self.C = 5
        # self.DelayFrames()
        self.BC = -(SCREEN_WIDTH * 2 + 1)
        # Jump to .next
        # .notInBattle

        self.BC = -(SCREEN_WIDTH * 6 + 3)
        # .next

        self.HL = (self.HL + BC) & 0xFF
        # 	ldh a, [hBaseTileID]

        # 	add $31

        # Jump to CopyUncompressedPicToHL
        # 

        # LABEL: CopyUncompressedPicToTilemap
        self.A = [wPredefHL]
        self.H = self.A
        self.A = [wPredefHL + 1]
        self.L = self.A
        # 	ldh a, [hStartTileID]

        # LABEL: CopyUncompressedPicToHL:
        # 	lb bc, 7, 7

        self.DE = 0xSCREEN_WIDT
        # Stack operation: push af
        self.A = [wSpriteFlipped]
        self.A = self.A & self.A
        # Jump to nz, .flipped
        # Stack operation: pop af
        # .loop

        # Stack operation: push bc
        # Stack operation: push hl
        # .innerLoop

        # 	ld [hl], a

        self.HL = (self.HL + DE) & 0xFF
        self.A = (self.A + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .innerLoop
        # Stack operation: pop hl
        self.HL = (self.HL + 1) & 0xFF
        # Stack operation: pop bc
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # .flipped

        # Stack operation: push bc
        self.B = 0
        self.C = (self.C - 1) & 0xFF
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop bc
        # Stack operation: pop af
        # .flippedLoop

        # Stack operation: push bc
        # Stack operation: push hl
        # .flippedInnerLoop

        # 	ld [hl], a

        self.HL = (self.HL + DE) & 0xFF
        self.A = (self.A + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .flippedInnerLoop
        # Stack operation: pop hl
        self.HL = (self.HL - 1) & 0xFF
        # Stack operation: pop bc
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .flippedLoop
        return
        # 

        # LABEL: LoadMonBackPic
        # ; Assumes the monster's attributes have

        # ; been loaded with GetMonHeader.

        self.A = [wBattleMonSpecies2]
        # 	ld [wCurPartySpecies], a

        # 	hlcoord 1, 5

        self.B = 7
        self.C = 8
        # self.ClearScreenArea()
        self.HL = wMonHBackSprite - wMonHeader
        # self.UncompressMonSprite()
        # 	predef ScaleSpriteByTwo

        self.DE = vBackPic
        # self.InterlaceMergeSpriteBuffers()  #  combine the two buffers to a single 2bpp sprite
        self.HL = vSprites
        self.DE = vBackPic
        self.C = (2 * SPRITEBUFFERSIZE) / 16  #  count of 16-byte chunks to be copied
        # 	ldh a, [hLoadedROMBank]

        self.B = self.A
        # Jump to CopyVideoData

