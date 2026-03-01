class Z80_scripts_GameCorner:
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
        # LABEL: GameCorner_Script
        # self.GameCornerSelectLuckySlotMachine()
        # self.GameCornerSetRocketHideoutDoorTile()
        # self.EnableAutoTextBoxDrawing()
        self.HL = GameCorner_ScriptPointers
        self.A = [wGameCornerCurScript]
        # Jump to CallFunctionInTable
        # 

        # LABEL: GameCornerSelectLuckySlotMachine
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_2, [hl]

        # 	res BIT_CUR_MAP_LOADED_2, [hl]

        # 	ret z

        # self.Random()
        # 	ldh a, [hRandomAdd]

        # Compare A with $7
        # Jump to nc, .not_max
        self.A = 0x8
        # .not_max

        # 	srl a

        # 	srl a

        # 	srl a

        # 	ld [wLuckySlotHiddenObjectIndex], a

        return
        # 

        # LABEL: GameCornerSetRocketHideoutDoorTile
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # 	ret z

        # 	CheckEvent EVENT_FOUND_ROCKET_HIDEOUT

        # 	ret nz

        self.A = 0x2a
        # 	ld [wNewTileBlockID], a

        # 	lb bc, 2, 8

        # 	predef_jump ReplaceTileBlock

        # 

        # LABEL: GameCornerReenterMapAfterPlayerLoss
        self.A = 0  #  SCRIPT_GAMECORNER_DEFAULT
        # 	ld [wJoyIgnore], a

        # 	ld [wGameCornerCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: GameCorner_ScriptPointers
        # 	def_script_pointers

        # 	dw_const GameCornerDefaultScript,      SCRIPT_GAMECORNER_DEFAULT

        # 	dw_const GameCornerRocketBattleScript, SCRIPT_GAMECORNER_ROCKET_BATTLE

        # 	dw_const GameCornerRocketExitScript,   SCRIPT_GAMECORNER_ROCKET_EXIT

        # 

        # LABEL: GameCornerDefaultScript
        return
        # 

        # LABEL: GameCornerRocketBattleScript
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, GameCornerReenterMapAfterPlayerLoss
        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = TEXT_GAMECORNER_ROCKET_AFTER_BATTLE
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = GAMECORNER_ROCKET
        # 	ldh [hSpriteIndex], a

        # self.SetSpriteMovementBytesToFF()
        self.DE = GameCornerMovement_Rocket_WalkAroundPlayer
        self.A = [wYCoord]
        # Compare A with 6
        # Jump to nz, .not_direct_movement
        self.DE = GameCornerMovement_Rocket_WalkDirect
        # Jump to .got_rocket_movement
        # .not_direct_movement

        self.A = [wXCoord]
        # Compare A with 8
        # Jump to nz, .got_rocket_movement
        self.DE = GameCornerMovement_Rocket_WalkDirect
        # .got_rocket_movement

        self.A = GAMECORNER_ROCKET
        # 	ldh [hSpriteIndex], a

        # self.MoveSprite()
        self.A = SCRIPT_GAMECORNER_ROCKET_EXIT
        # 	ld [wGameCornerCurScript], a

        return
        # 

        # LABEL: GameCornerMovement_Rocket_WalkAroundPlayer
        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_UP

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db -1 ; end

        # 

        # LABEL: GameCornerMovement_Rocket_WalkDirect
        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db -1 ; end

        # 

        # LABEL: GameCornerRocketExitScript
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        self.A = 0
        # 	ld [wJoyIgnore], a

        self.A = HS_GAME_CORNER_ROCKET
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.HL = wCurrentMapScriptFlags
        # 	set BIT_CUR_MAP_LOADED_1, [hl]

        # 	set BIT_CUR_MAP_LOADED_2, [hl]

        self.A = SCRIPT_GAMECORNER_DEFAULT
        # 	ld [wGameCornerCurScript], a

        return
        # 

        # LABEL: GameCorner_TextPointers
        # 	def_text_pointers

        # 	dw_const GameCornerBeauty1Text,           TEXT_GAMECORNER_BEAUTY1

        # 	dw_const GameCornerClerk1Text,            TEXT_GAMECORNER_CLERK1

        # 	dw_const GameCornerMiddleAgedMan1Text,    TEXT_GAMECORNER_MIDDLE_AGED_MAN1

        # 	dw_const GameCornerBeauty2Text,           TEXT_GAMECORNER_BEAUTY2

        # 	dw_const GameCornerFishingGuruText,       TEXT_GAMECORNER_FISHING_GURU

        # 	dw_const GameCornerMiddleAgedWomanText,   TEXT_GAMECORNER_MIDDLE_AGED_WOMAN

        # 	dw_const GameCornerGymGuideText,          TEXT_GAMECORNER_GYM_GUIDE

        # 	dw_const GameCornerGamblerText,           TEXT_GAMECORNER_GAMBLER

        # 	dw_const GameCornerClerk2Text,            TEXT_GAMECORNER_CLERK2

        # 	dw_const GameCornerGentlemanText,         TEXT_GAMECORNER_GENTLEMAN

        # 	dw_const GameCornerRocketText,            TEXT_GAMECORNER_ROCKET

        # 	dw_const GameCornerPosterText,            TEXT_GAMECORNER_POSTER

        # 	dw_const GameCornerRocketAfterBattleText, TEXT_GAMECORNER_ROCKET_AFTER_BATTLE

        # 

        # LABEL: GameCornerBeauty1Text
        # 	text_far _GameCornerBeauty1Text

        # 	text_end

        # 

        # LABEL: GameCornerClerk1Text
        # 	text_asm

        # 	; Show player's coins

        # self.GameCornerDrawCoinBox()
        self.HL = .DoYouNeedSomeGameCoins
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .declined
        # 	; Can only get more coins if you

        # 	; - have the Coin Case

        self.B = COIN_CASE
        # self.IsItemInBag()
        # Jump to z, .no_coin_case
        # 	; - have room in the Coin Case for at least 9 coins

        # self.Has9990Coins()
        # Jump to nc, .coin_case_full
        # 	; - have at least 1000 yen

        self.A = 0
        # 	ldh [hMoney], a

        # 	ldh [hMoney + 2], a

        self.A = 0x10
        # 	ldh [hMoney + 1], a

        # self.HasEnoughMoney()
        # Jump to nc, .buy_coins
        self.HL = .CantAffordTheCoins
        # Jump to .print_ret
        # .buy_coins

        # 	; Spend 1000 yen

        self.A = 0
        # 	ldh [hMoney], a

        # 	ldh [hMoney + 2], a

        self.A = 0x10
        # 	ldh [hMoney + 1], a

        self.HL = hMoney + 2
        self.DE = wPlayerMoney + 2
        self.C = 0x3
        # 	predef SubBCDPredef

        # 	; Receive 50 coins

        self.A = 0
        # 	ldh [hUnusedCoinsByte], a

        # 	ldh [hCoins], a

        self.A = 0x50
        # 	ldh [hCoins + 1], a

        self.DE = wPlayerCoins + 1
        self.HL = hCoins + 1
        self.C = 0x2
        # 	predef AddBCDPredef

        # 	; Update display

        # self.GameCornerDrawCoinBox()
        self.HL = .ThanksHereAre50Coins
        # Jump to .print_ret
        # .declined

        self.HL = .PleaseComePlaySometime
        # Jump to .print_ret
        # .coin_case_full

        self.HL = .CoinCaseIsFull
        # Jump to .print_ret
        # .no_coin_case

        self.HL = .DontHaveCoinCase
        # .print_ret

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .DoYouNeedSomeGameCoins
        # 	text_far _GameCornerClerk1DoYouNeedSomeGameCoinsText

        # 	text_end

        # 

        # LABEL: .ThanksHereAre50Coins
        # 	text_far _GameCornerClerk1ThanksHereAre50CoinsText

        # 	text_end

        # 

        # LABEL: .PleaseComePlaySometime
        # 	text_far _GameCornerClerk1PleaseComePlaySometimeText

        # 	text_end

        # 

        # LABEL: .CantAffordTheCoins
        # 	text_far _GameCornerClerk1CantAffordTheCoinsText

        # 	text_end

        # 

        # LABEL: .CoinCaseIsFull
        # 	text_far _GameCornerClerk1CoinCaseIsFullText

        # 	text_end

        # 

        # LABEL: .DontHaveCoinCase
        # 	text_far _GameCornerClerk1DontHaveCoinCaseText

        # 	text_end

        # 

        # LABEL: GameCornerMiddleAgedMan1Text
        # 	text_far _GameCornerMiddleAgedMan1Text

        # 	text_end

        # 

        # LABEL: GameCornerBeauty2Text
        # 	text_far _GameCornerBeauty2Text

        # 	text_end

        # 

        # LABEL: GameCornerFishingGuruText
        # 	text_asm

        # 	CheckEvent EVENT_GOT_10_COINS

        # Jump to nz, .alreadyGotNpcCoins
        self.HL = .WantToPlayText
        # self.PrintText()
        self.B = COIN_CASE
        # self.IsItemInBag()
        # Jump to z, .dontHaveCoinCase
        # self.Has9990Coins()
        # Jump to nc, .coinCaseFull
        self.A = 0
        # 	ldh [hUnusedCoinsByte], a

        # 	ldh [hCoins], a

        self.A = 0x10
        # 	ldh [hCoins + 1], a

        self.DE = wPlayerCoins + 1
        self.HL = hCoins + 1
        self.C = 0x2
        # 	predef AddBCDPredef

        # 	SetEvent EVENT_GOT_10_COINS

        self.A = 0x1
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        self.HL = .Received10CoinsText
        # Jump to .print_ret
        # .alreadyGotNpcCoins

        self.HL = .WinsComeAndGoText
        # Jump to .print_ret
        # .coinCaseFull

        self.HL = .DontNeedMyCoinsText
        # Jump to .print_ret
        # .dontHaveCoinCase

        self.HL = GameCornerOopsForgotCoinCaseText
        # .print_ret

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .WantToPlayText
        # 	text_far _GameCornerFishingGuruWantToPlayText

        # 	text_end

        # 

        # LABEL: .Received10CoinsText
        # 	text_far _GameCornerFishingGuruReceived10CoinsText

        # 	sound_get_item_1

        # 	text_end

        # 

        # LABEL: .DontNeedMyCoinsText
        # 	text_far _GameCornerFishingGuruDontNeedMyCoinsText

        # 	text_end

        # 

        # LABEL: .WinsComeAndGoText
        # 	text_far _GameCornerFishingGuruWinsComeAndGoText

        # 	text_end

        # 

        # LABEL: GameCornerMiddleAgedWomanText
        # 	text_far _GameCornerMiddleAgedWomanText

        # 	text_end

        # 

        # LABEL: GameCornerGymGuideText
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_ERIKA

        self.HL = GameCornerGymGuideChampInMakingText
        # Jump to z, .not_defeated
        self.HL = GameCornerGymGuideTheyOfferRarePokemonText
        # .not_defeated

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: GameCornerGymGuideChampInMakingText
        # 	text_far _GameCornerGymGuideChampInMakingText

        # 	text_end

        # 

        # LABEL: GameCornerGymGuideTheyOfferRarePokemonText
        # 	text_far _GameCornerGymGuideTheyOfferRarePokemonText

        # 	text_end

        # 

        # LABEL: GameCornerGamblerText
        # 	text_far _GameCornerGamblerText

        # 	text_end

        # 

        # LABEL: GameCornerClerk2Text
        # 	text_asm

        # 	CheckEvent EVENT_GOT_20_COINS_2

        # Jump to nz, .alreadyGotNpcCoins
        self.HL = .WantSomeCoinsText
        # self.PrintText()
        self.B = COIN_CASE
        # self.IsItemInBag()
        # Jump to z, .dontHaveCoinCase
        # self.Has9990Coins()
        # Jump to nc, .coinCaseFull
        self.A = 0
        # 	ldh [hUnusedCoinsByte], a

        # 	ldh [hCoins], a

        self.A = 0x20
        # 	ldh [hCoins + 1], a

        self.DE = wPlayerCoins + 1
        self.HL = hCoins + 1
        self.C = 0x2
        # 	predef AddBCDPredef

        # 	SetEvent EVENT_GOT_20_COINS_2

        self.HL = .Received20CoinsText
        # Jump to .print_ret
        # .alreadyGotNpcCoins

        self.HL = .INeedMoreCoinsText
        # Jump to .print_ret
        # .coinCaseFull

        self.HL = .YouHaveLotsOfCoinsText
        # Jump to .print_ret
        # .dontHaveCoinCase

        self.HL = GameCornerOopsForgotCoinCaseText
        # .print_ret

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .WantSomeCoinsText
        # 	text_far _GameCornerClerk2WantSomeCoinsText

        # 	text_end

        # 

        # LABEL: .Received20CoinsText
        # 	text_far _GameCornerClerk2Received20CoinsText

        # 	sound_get_item_1

        # 	text_end

        # 

        # LABEL: .YouHaveLotsOfCoinsText
        # 	text_far _GameCornerClerk2YouHaveLotsOfCoinsText

        # 	text_end

        # 

        # LABEL: .INeedMoreCoinsText
        # 	text_far _GameCornerClerk2INeedMoreCoinsText

        # 	text_end

        # 

        # LABEL: GameCornerGentlemanText
        # 	text_asm

        # 	CheckEvent EVENT_GOT_20_COINS

        # Jump to nz, .alreadyGotNpcCoins
        self.HL = .ThrowingMeOffText
        # self.PrintText()
        self.B = COIN_CASE
        # self.IsItemInBag()
        # Jump to z, .dontHaveCoinCase
        # self.Has9990Coins()
        # Jump to z, .coinCaseFull
        self.A = 0
        # 	ldh [hUnusedCoinsByte], a

        # 	ldh [hCoins], a

        self.A = 0x20
        # 	ldh [hCoins + 1], a

        self.DE = wPlayerCoins + 1
        self.HL = hCoins + 1
        self.C = 0x2
        # 	predef AddBCDPredef

        # 	SetEvent EVENT_GOT_20_COINS

        self.HL = .Received20CoinsText
        # Jump to .print_ret
        # .alreadyGotNpcCoins

        self.HL = .CloselyWatchTheReelsText
        # Jump to .print_ret
        # .coinCaseFull

        self.HL = .YouGotYourOwnCoinsText
        # Jump to .print_ret
        # .dontHaveCoinCase

        self.HL = GameCornerOopsForgotCoinCaseText
        # .print_ret

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .ThrowingMeOffText
        # 	text_far _GameCornerGentlemanThrowingMeOffText

        # 	text_end

        # 

        # LABEL: .Received20CoinsText
        # 	text_far _GameCornerGentlemanReceived20CoinsText

        # 	sound_get_item_1

        # 	text_end

        # 

        # LABEL: .YouGotYourOwnCoinsText
        # 	text_far _GameCornerGentlemanYouGotYourOwnCoinsText

        # 	text_end

        # 

        # LABEL: .CloselyWatchTheReelsText
        # 	text_far _GameCornerGentlemanCloselyWatchTheReelsText

        # 	text_end

        # 

        # LABEL: GameCornerRocketText
        # 	text_asm

        self.HL = .ImGuardingThisPosterText
        # self.PrintText()
        self.HL = wStatusFlags3
        # 	set BIT_TALKED_TO_TRAINER, [hl]

        # 	set BIT_PRINT_END_BATTLE_TEXT, [hl]

        self.HL = .BattleEndText
        self.DE = .BattleEndText
        # self.SaveEndBattleTextPointers()
        # 	ldh a, [hSpriteIndex]

        # 	ld [wSpriteIndex], a

        # self.EngageMapTrainer()
        # self.InitBattleEnemyParameters()
        self.A = 0
        # 	ldh [hJoyHeld], a

        # 	ldh [hJoyPressed], a

        # 	ldh [hJoyReleased], a

        self.A = SCRIPT_GAMECORNER_ROCKET_BATTLE
        # 	ld [wGameCornerCurScript], a

        # Jump to TextScriptEnd
        # 

        # LABEL: .ImGuardingThisPosterText
        # 	text_far _GameCornerRocketImGuardingThisPosterText

        # 	text_end

        # 

        # LABEL: .BattleEndText
        # 	text_far _GameCornerRocketBattleEndText

        # 	text_end

        # 

        # LABEL: GameCornerRocketAfterBattleText
        # 	text_far _GameCornerRocketAfterBattleText

        # 	text_end

        # 

        # LABEL: GameCornerPosterText
        # 	text_asm

        self.A = 0x1
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        self.HL = .SwitchBehindPosterText
        # self.PrintText()
        # self.WaitForSoundToFinish()
        self.A = SFX_GO_INSIDE
        # self.PlaySound()
        # self.WaitForSoundToFinish()
        # 	SetEvent EVENT_FOUND_ROCKET_HIDEOUT

        self.A = 0x43
        # 	ld [wNewTileBlockID], a

        # 	lb bc, 2, 8

        # 	predef ReplaceTileBlock

        # Jump to TextScriptEnd
        # 

        # LABEL: .SwitchBehindPosterText
        # 	text_far _GameCornerPosterSwitchBehindPosterText

        # 	text_asm

        self.A = 0xSFX_SWITC
        # self.PlaySound()
        # self.WaitForSoundToFinish()
        # Jump to TextScriptEnd
        # 

        # LABEL: GameCornerOopsForgotCoinCaseText
        # 	text_far _GameCornerOopsForgotCoinCaseText

        # 	text_end

        # 

        # LABEL: GameCornerDrawCoinBox
        self.HL = wStatusFlags5
        # 	set BIT_NO_TEXT_DELAY, [hl]

        # 	hlcoord 11, 0

        self.B = 5
        self.C = 7
        # self.TextBoxBorder()
        # self.UpdateSprites()
        # 	hlcoord 12, 1

        self.B = 4
        self.C = 7
        # self.ClearScreenArea()
        # 	hlcoord 12, 2

        self.DE = GameCornerMoneyText
        # self.PlaceString()
        # 	hlcoord 12, 3

        self.DE = GameCornerBlankText1
        # self.PlaceString()
        # 	hlcoord 12, 3

        self.DE = wPlayerMoney
        self.C = 3 | MONEY_SIGN | LEADING_ZEROES
        # self.PrintBCDNumber()
        # 	hlcoord 12, 4

        self.DE = GameCornerCoinText
        # self.PlaceString()
        # 	hlcoord 12, 5

        self.DE = GameCornerBlankText2
        # self.PlaceString()
        # 	hlcoord 15, 5

        self.DE = wPlayerCoins
        self.C = 2 | LEADING_ZEROES
        # self.PrintBCDNumber()
        self.HL = wStatusFlags5
        # 	res BIT_NO_TEXT_DELAY, [hl]

        return
        # 

        # LABEL: GameCornerMoneyText
        # 	db "MONEY@"

        # 

        # LABEL: GameCornerCoinText
        # 	db "COIN@"

        # 

        # LABEL: GameCornerBlankText1
        # 	db "       @"

        # 

        # LABEL: GameCornerBlankText2
        # 	db "       @"

        # 

        # LABEL: Has9990Coins
        self.A = 0x99
        # 	ldh [hCoins], a

        self.A = 0x90
        # 	ldh [hCoins + 1], a

        # Jump to HasEnoughCoins

