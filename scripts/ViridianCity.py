class Z80_scripts_ViridianCity:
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
        # LABEL: ViridianCity_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = ViridianCity_ScriptPointers
        self.A = [wViridianCityCurScript]
        # Jump to CallFunctionInTable
        # 

        # LABEL: ViridianCity_ScriptPointers
        # 	def_script_pointers

        # 	dw_const ViridianCityDefaultScript,                  SCRIPT_VIRIDIANCITY_DEFAULT

        # 	dw_const ViridianCityOldManStartCatchTrainingScript, SCRIPT_VIRIDIANCITY_OLD_MAN_START_CATCH_TRAINING

        # 	dw_const ViridianCityOldManEndCatchTrainingScript,   SCRIPT_VIRIDIANCITY_OLD_MAN_END_CATCH_TRAINING

        # 	dw_const ViridianCityPlayerMovingDownScript,         SCRIPT_VIRIDIANCITY_PLAYER_MOVING_DOWN

        # 

        # LABEL: ViridianCityDefaultScript
        # self.ViridianCityCheckGymOpenScript()
        # Jump to ViridianCityCheckGotPokedexScript
        # 

        # LABEL: ViridianCityCheckGymOpenScript
        # 	CheckEvent EVENT_VIRIDIAN_GYM_OPEN

        # 	ret nz

        self.A = [wObtainedBadges]
        # Compare A with ~(1 << BIT_EARTHBADGE)
        # Jump to nz, .gym_closed
        # 	SetEvent EVENT_VIRIDIAN_GYM_OPEN

        return
        # .gym_closed

        self.A = [wYCoord]
        # Compare A with 8
        # 	ret nz

        self.A = [wXCoord]
        # Compare A with 32
        # 	ret nz

        self.A = TEXT_VIRIDIANCITY_GYM_LOCKED
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = 0
        # 	ldh [hJoyHeld], a

        # self.ViridianCityMovePlayerDownScript()
        self.A = SCRIPT_VIRIDIANCITY_PLAYER_MOVING_DOWN
        # 	ld [wViridianCityCurScript], a

        return
        # 

        # LABEL: ViridianCityCheckGotPokedexScript
        # 	CheckEvent EVENT_GOT_POKEDEX

        # 	ret nz

        self.A = [wYCoord]
        # Compare A with 9
        # 	ret nz

        self.A = [wXCoord]
        # Compare A with 19
        # 	ret nz

        self.A = TEXT_VIRIDIANCITY_OLD_MAN_SLEEPY
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = 0
        # 	ldh [hJoyHeld], a

        # self.ViridianCityMovePlayerDownScript()
        self.A = SCRIPT_VIRIDIANCITY_PLAYER_MOVING_DOWN
        # 	ld [wViridianCityCurScript], a

        return
        # 

        # LABEL: ViridianCityOldManStartCatchTrainingScript
        self.A = [wSprite03StateData1YPixels]
        # 	ldh [hSpriteScreenYCoord], a

        self.A = [wSprite03StateData1XPixels]
        # 	ldh [hSpriteScreenXCoord], a

        self.A = [wSprite03StateData2MapY]
        # 	ldh [hSpriteMapYCoord], a

        self.A = [wSprite03StateData2MapX]
        # 	ldh [hSpriteMapXCoord], a

        self.A = 0
        # 	ld [wListScrollOffset], a

        # 

        # 	; set up battle for Old Man

        self.A = BATTLE_TYPE_OLD_MAN
        # 	ld [wBattleType], a

        self.A = 5
        # 	ld [wCurEnemyLevel], a

        self.A = WEEDLE
        # 	ld [wCurOpponent], a

        self.A = SCRIPT_VIRIDIANCITY_OLD_MAN_END_CATCH_TRAINING
        # 	ld [wViridianCityCurScript], a

        return
        # 

        # LABEL: ViridianCityOldManEndCatchTrainingScript
        # 	ldh a, [hSpriteScreenYCoord]

        # 	ld [wSprite03StateData1YPixels], a

        # 	ldh a, [hSpriteScreenXCoord]

        # 	ld [wSprite03StateData1XPixels], a

        # 	ldh a, [hSpriteMapYCoord]

        # 	ld [wSprite03StateData2MapY], a

        # 	ldh a, [hSpriteMapXCoord]

        # 	ld [wSprite03StateData2MapX], a

        # self.UpdateSprites()
        # self.Delay3()
        self.A = 0
        # 	ld [wJoyIgnore], a

        self.A = TEXT_VIRIDIANCITY_OLD_MAN_YOU_NEED_TO_WEAKEN_THE_TARGET
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = 0
        # 	ld [wBattleType], a

        # 	ld [wJoyIgnore], a

        self.A = SCRIPT_VIRIDIANCITY_DEFAULT
        # 	ld [wViridianCityCurScript], a

        return
        # 

        # LABEL: ViridianCityPlayerMovingDownScript
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        # self.Delay3()
        self.A = SCRIPT_VIRIDIANCITY_DEFAULT
        # 	ld [wViridianCityCurScript], a

        return
        # 

        # LABEL: ViridianCityMovePlayerDownScript
        # self.StartSimulatingJoypadStates()
        self.A = 0x1
        # 	ld [wSimulatedJoypadStatesIndex], a

        self.A = PAD_DOWN
        # 	ld [wSimulatedJoypadStatesEnd], a

        self.A = 0
        # 	ld [wSpritePlayerStateData1FacingDirection], a

        # 	ld [wJoyIgnore], a

        return
        # 

        # LABEL: ViridianCity_TextPointers
        # 	def_text_pointers

        # 	dw_const ViridianCityYoungster1Text,                     TEXT_VIRIDIANCITY_YOUNGSTER1

        # 	dw_const ViridianCityGambler1Text,                       TEXT_VIRIDIANCITY_GAMBLER1

        # 	dw_const ViridianCityYoungster2Text,                     TEXT_VIRIDIANCITY_YOUNGSTER2

        # 	dw_const ViridianCityGirlText,                           TEXT_VIRIDIANCITY_GIRL

        # 	dw_const ViridianCityOldManSleepyText,                   TEXT_VIRIDIANCITY_OLD_MAN_SLEEPY

        # 	dw_const ViridianCityFisherText,                         TEXT_VIRIDIANCITY_FISHER

        # 	dw_const ViridianCityOldManText,                         TEXT_VIRIDIANCITY_OLD_MAN

        # 	dw_const ViridianCitySignText,                           TEXT_VIRIDIANCITY_SIGN

        # 	dw_const ViridianCityTrainerTips1Text,                   TEXT_VIRIDIANCITY_TRAINER_TIPS1

        # 	dw_const ViridianCityTrainerTips2Text,                   TEXT_VIRIDIANCITY_TRAINER_TIPS2

        # 	dw_const MartSignText,                                   TEXT_VIRIDIANCITY_MART_SIGN

        # 	dw_const PokeCenterSignText,                             TEXT_VIRIDIANCITY_POKECENTER_SIGN

        # 	dw_const ViridianCityGymSignText,                        TEXT_VIRIDIANCITY_GYM_SIGN

        # 	dw_const ViridianCityGymLockedText,                      TEXT_VIRIDIANCITY_GYM_LOCKED

        # 	dw_const ViridianCityOldManYouNeedToWeakenTheTargetText, TEXT_VIRIDIANCITY_OLD_MAN_YOU_NEED_TO_WEAKEN_THE_TARGET

        # 

        # LABEL: ViridianCityYoungster1Text
        # 	text_far _ViridianCityYoungster1Text

        # 	text_end

        # 

        # LABEL: ViridianCityGambler1Text
        # 	text_asm

        self.A = [wObtainedBadges]
        # Compare A with ~(1 << BIT_EARTHBADGE)
        self.HL = .GymLeaderReturnedText
        # Jump to z, .print_text
        # 	CheckEvent EVENT_BEAT_VIRIDIAN_GYM_GIOVANNI

        # Jump to nz, .print_text
        self.HL = .GymAlwaysClosedText
        # .print_text

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .GymAlwaysClosedText
        # 	text_far _ViridianCityGambler1GymAlwaysClosedText

        # 	text_end

        # 

        # LABEL: .GymLeaderReturnedText
        # 	text_far _ViridianCityGambler1GymLeaderReturnedText

        # 	text_end

        # 

        # LABEL: ViridianCityYoungster2Text
        # 	text_asm

        self.HL = .YouWantToKnowAboutText
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .no
        self.HL = .CaterpieAndWeedleDescriptionText
        # self.PrintText()
        # Jump to .text_script_end
        # .no

        self.HL = .OkThenText
        # self.PrintText()
        # .text_script_end

        # Jump to TextScriptEnd
        # 

        # LABEL: .YouWantToKnowAboutText
        # 	text_far _ViridianCityYoungster2YouWantToKnowAboutText

        # 	text_end

        # 

        # LABEL: .OkThenText
        # 	text_far ViridianCityYoungster2OkThenText

        # 	text_end

        # 

        # LABEL: .CaterpieAndWeedleDescriptionText
        # 	text_far ViridianCityYoungster2CaterpieAndWeedleDescriptionText

        # 	text_end

        # 

        # LABEL: ViridianCityGirlText
        # 	text_asm

        # 	CheckEvent EVENT_GOT_POKEDEX

        # Jump to nz, .got_pokedex
        self.HL = .HasntHadHisCoffeeYetText
        # self.PrintText()
        # Jump to .text_script_end
        # .got_pokedex

        self.HL = .WhenIGoShopText
        # self.PrintText()
        # .text_script_end

        # Jump to TextScriptEnd
        # 

        # LABEL: .HasntHadHisCoffeeYetText
        # 	text_far _ViridianCityGirlHasntHadHisCoffeeYetText

        # 	text_end

        # 

        # LABEL: .WhenIGoShopText
        # 	text_far _ViridianCityGirlWhenIGoShopText

        # 	text_end

        # 

        # LABEL: ViridianCityOldManSleepyText
        # 	text_asm

        self.HL = .PrivatePropertyText
        # self.PrintText()
        # self.ViridianCityMovePlayerDownScript()
        self.A = SCRIPT_VIRIDIANCITY_PLAYER_MOVING_DOWN
        # 	ld [wViridianCityCurScript], a

        # Jump to TextScriptEnd
        # 

        # LABEL: .PrivatePropertyText
        # 	text_far _ViridianCityOldManSleepyPrivatePropertyText

        # 	text_end

        # 

        # LABEL: ViridianCityFisherText
        # 	text_asm

        # 	CheckEvent EVENT_GOT_TM42

        # Jump to nz, .got_item
        self.HL = .YouCanHaveThisText
        # self.PrintText()
        # 	lb bc, TM_DREAM_EATER, 1

        # self.GiveItem()
        # Jump to nc, .bag_full
        self.HL = .ReceivedTM42Text
        # self.PrintText()
        # 	SetEvent EVENT_GOT_TM42

        # Jump to .done
        # .bag_full

        self.HL = .TM42NoRoomText
        # self.PrintText()
        # Jump to .done
        # .got_item

        self.HL = .TM42ExplanationText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .YouCanHaveThisText
        # 	text_far ViridianCityFisherYouCanHaveThisText

        # 	text_end

        # 

        # LABEL: .ReceivedTM42Text
        # 	text_far _ViridianCityFisherReceivedTM42Text

        # 	sound_get_item_2

        # 	text_end

        # 

        # LABEL: .TM42ExplanationText
        # 	text_far _ViridianCityFisherTM42ExplanationText

        # 	text_end

        # 

        # LABEL: .TM42NoRoomText
        # 	text_far _ViridianCityFisherTM42NoRoomText

        # 	text_end

        # 

        # LABEL: ViridianCityOldManText
        # 	text_asm

        self.HL = .HadMyCoffeeNowText
        # self.PrintText()
        self.C = 2
        # self.DelayFrames()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to z, .refused
        self.HL = .KnowHowToCatchPokemonText
        # self.PrintText()
        self.A = SCRIPT_VIRIDIANCITY_OLD_MAN_START_CATCH_TRAINING
        # 	ld [wViridianCityCurScript], a

        # Jump to .done
        # .refused

        self.HL = .TimeIsMoneyText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .HadMyCoffeeNowText
        # 	text_far _ViridianCityOldManHadMyCoffeeNowText

        # 	text_end

        # 

        # LABEL: .KnowHowToCatchPokemonText
        # 	text_far _ViridianCityOldManKnowHowToCatchPokemonText

        # 	text_end

        # 

        # LABEL: .TimeIsMoneyText
        # 	text_far _ViridianCityOldManTimeIsMoneyText

        # 	text_end

        # 

        # LABEL: ViridianCityOldManYouNeedToWeakenTheTargetText
        # 	text_far _ViridianCityOldManYouNeedToWeakenTheTargetText

        # 	text_end

        # 

        # LABEL: ViridianCitySignText
        # 	text_far _ViridianCitySignText

        # 	text_end

        # 

        # LABEL: ViridianCityTrainerTips1Text
        # 	text_far _ViridianCityTrainerTips1Text

        # 	text_end

        # 

        # LABEL: ViridianCityTrainerTips2Text
        # 	text_far _ViridianCityTrainerTips2Text

        # 	text_end

        # 

        # LABEL: ViridianCityGymSignText
        # 	text_far _ViridianCityGymSignText

        # 	text_end

        # 

        # LABEL: ViridianCityGymLockedText
        # 	text_far _ViridianCityGymLockedText

        # 	text_end


