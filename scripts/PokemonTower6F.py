class Z80_scripts_PokemonTower6F:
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
        # LABEL: PokemonTower6F_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = PokemonTower6TrainerHeaders
        self.DE = PokemonTower6F_ScriptPointers
        self.A = [wPokemonTower6FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wPokemonTower6FCurScript], a

        return
        # 

        # LABEL: PokemonTower6FSetDefaultScript
        self.A = 0
        # 	ld [wJoyIgnore], a

        # 	ld [wPokemonTower6FCurScript], a ; SCRIPT_POKEMONTOWER6F_DEFAULT

        # 	ld [wCurMapScript], a ; SCRIPT_POKEMONTOWER6F_DEFAULT

        return
        # 

        # LABEL: PokemonTower6F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const PokemonTower6FDefaultScript,           SCRIPT_POKEMONTOWER6F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_POKEMONTOWER6F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_POKEMONTOWER6F_END_BATTLE

        # 	dw_const PokemonTower6FPlayerMovingScript,      SCRIPT_POKEMONTOWER6F_PLAYER_MOVING

        # 	dw_const PokemonTower6FMarowakBattleScript,     SCRIPT_POKEMONTOWER6F_MAROWAK_BATTLE

        # 

        # LABEL: PokemonTower6FDefaultScript
        # 	CheckEvent EVENT_BEAT_GHOST_MAROWAK

        # Jump to nz, CheckFightingMapTrainers
        self.HL = PokemonTower6FMarowakCoords
        # self.ArePlayerCoordsInArray()
        # Jump to nc, CheckFightingMapTrainers
        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = TEXT_POKEMONTOWER6F_BEGONE
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = RESTLESS_SOUL
        # 	ld [wCurOpponent], a

        self.A = 30
        # 	ld [wCurEnemyLevel], a

        self.A = SCRIPT_POKEMONTOWER6F_MAROWAK_BATTLE
        # 	ld [wPokemonTower6FCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: PokemonTower6FMarowakCoords
        # 	dbmapcoord 10, 16

        # 	db -1 ; end

        # 

        # LABEL: PokemonTower6FMarowakBattleScript
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, PokemonTower6FSetDefaultScript
        self.A = PAD_BUTTONS | PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = [wStatusFlags3]
        # 	bit BIT_TALKED_TO_TRAINER, a

        # 	ret nz

        # self.UpdateSprites()
        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = [wBattleResult]
        self.A = self.A & self.A
        # Jump to nz, .did_not_defeat
        # 	SetEvent EVENT_BEAT_GHOST_MAROWAK

        self.A = TEXT_POKEMONTOWER6F_MAROWAK_DEPARTED
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = 0
        # 	ld [wJoyIgnore], a

        self.A = SCRIPT_POKEMONTOWER6F_DEFAULT
        # 	ld [wPokemonTower6FCurScript], a

        # 	ld [wCurMapScript], a

        return
        # .did_not_defeat

        self.A = 0x1
        # 	ld [wSimulatedJoypadStatesIndex], a

        self.A = PAD_RIGHT
        # 	ld [wSimulatedJoypadStatesEnd], a

        self.A = 0
        # 	ld [wSpritePlayerStateData2MovementByte1], a

        # 	ld [wOverrideSimulatedJoypadStatesMask], a

        self.HL = wStatusFlags5
        # 	set BIT_SCRIPTED_MOVEMENT_STATE, [hl]

        self.A = SCRIPT_POKEMONTOWER6F_PLAYER_MOVING
        # 	ld [wPokemonTower6FCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: PokemonTower6FPlayerMovingScript
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        # self.Delay3()
        self.A = 0
        # 	ld [wPokemonTower6FCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: PokemonTower6F_TextPointers
        # 	def_text_pointers

        # 	dw_const PokemonTower6FChanneler1Text,      TEXT_POKEMONTOWER6F_CHANNELER1

        # 	dw_const PokemonTower6FChanneler2Text,      TEXT_POKEMONTOWER6F_CHANNELER2

        # 	dw_const PokemonTower6FChanneler3Text,      TEXT_POKEMONTOWER6F_CHANNELER3

        # 	dw_const PickUpItemText,                    TEXT_POKEMONTOWER6F_RARE_CANDY

        # 	dw_const PickUpItemText,                    TEXT_POKEMONTOWER6F_X_ACCURACY

        # 	dw_const PokemonTower6FBeGoneText,          TEXT_POKEMONTOWER6F_BEGONE

        # 	dw_const PokemonTower6FMarowakDepartedText, TEXT_POKEMONTOWER6F_MAROWAK_DEPARTED

        # 

        # LABEL: PokemonTower6TrainerHeaders
        # 	def_trainers

        # LABEL: PokemonTower6TrainerHeader0
        # 	trainer EVENT_BEAT_POKEMONTOWER_6_TRAINER_0, 3, PokemonTower6FChanneler1BattleText, PokemonTower6FChanneler1EndBattleText, PokemonTower6FChanneler1AfterBattleText

        # LABEL: PokemonTower6TrainerHeader1
        # 	trainer EVENT_BEAT_POKEMONTOWER_6_TRAINER_1, 3, PokemonTower6FChanneler2BattleText, PokemonTower6FChanneler2EndBattleText, PokemonTower6FChanneler2AfterBattleText

        # LABEL: PokemonTower6TrainerHeader2
        # 	trainer EVENT_BEAT_POKEMONTOWER_6_TRAINER_2, 2, PokemonTower6FChanneler3BattleText, PokemonTower6FChanneler3EndBattleText, PokemonTower6FChanneler3AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: PokemonTower6FChanneler1Text
        # 	text_asm

        self.HL = PokemonTower6TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: PokemonTower6FChanneler2Text
        # 	text_asm

        self.HL = PokemonTower6TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: PokemonTower6FChanneler3Text
        # 	text_asm

        self.HL = PokemonTower6TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: PokemonTower6FMarowakDepartedText
        # 	text_asm

        self.HL = PokemonTower6FGhostWasCubonesMotherText
        # self.PrintText()
        self.A = RESTLESS_SOUL
        # self.PlayCry()
        # self.WaitForSoundToFinish()
        self.C = 30
        # self.DelayFrames()
        self.HL = PokemonTower6FSoulWasCalmedText
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: PokemonTower6FGhostWasCubonesMotherText
        # 	text_far _PokemonTower6FGhostWasCubonesMotherText

        # 	text_end

        # 

        # LABEL: PokemonTower6FSoulWasCalmedText
        # 	text_far _PokemonTower6FSoulWasCalmedText

        # 	text_end

        # 

        # LABEL: PokemonTower6FChanneler1BattleText
        # 	text_far _PokemonTower6FChanneler1BattleText

        # 	text_end

        # 

        # LABEL: PokemonTower6FChanneler1EndBattleText
        # 	text_far _PokemonTower6FChanneler1EndBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower6FChanneler1AfterBattleText
        # 	text_far _PokemonTower6FChanneler1AfterBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower6FChanneler2BattleText
        # 	text_far _PokemonTower6FChanneler2BattleText

        # 	text_end

        # 

        # LABEL: PokemonTower6FChanneler2EndBattleText
        # 	text_far _PokemonTower6FChanneler2EndBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower6FChanneler2AfterBattleText
        # 	text_far _PokemonTower6FChanneler2AfterBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower6FChanneler3BattleText
        # 	text_far _PokemonTower6FChanneler3BattleText

        # 	text_end

        # 

        # LABEL: PokemonTower6FChanneler3EndBattleText
        # 	text_far _PokemonTower6FChanneler3EndBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower6FChanneler3AfterBattleText
        # 	text_far _PokemonTower6FChanneler3AfterBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower6FBeGoneText
        # 	text_far _PokemonTower6FBeGoneText

        # 	text_end


