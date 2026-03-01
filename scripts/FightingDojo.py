class Z80_scripts_FightingDojo:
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
        # LABEL: FightingDojo_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = FightingDojoTrainerHeaders
        self.DE = FightingDojo_ScriptPointers
        self.A = [wFightingDojoCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wFightingDojoCurScript], a

        return
        # 

        # LABEL: FightingDojoResetScripts
        self.A = 0  #  SCRIPT_FIGHTINGDOJO_DEFAULT
        # 	ld [wJoyIgnore], a

        # 	ld [wFightingDojoCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: FightingDojo_ScriptPointers
        # 	def_script_pointers

        # 	dw_const FightingDojoDefaultScript,                SCRIPT_FIGHTINGDOJO_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle,    SCRIPT_FIGHTINGDOJO_START_BATTLE

        # 	dw_const EndTrainerBattle,                         SCRIPT_FIGHTINGDOJO_END_BATTLE

        # 	dw_const FightingDojoKarateMasterPostBattleScript, SCRIPT_FIGHTINGDOJO_KARATE_MASTER_POST_BATTLE

        # 

        # LABEL: FightingDojoDefaultScript
        # 	CheckEvent EVENT_DEFEATED_FIGHTING_DOJO

        # 	ret nz

        # self.CheckFightingMapTrainers()
        self.A = [wTrainerHeaderFlagBit]
        self.A = self.A & self.A
        # 	ret nz

        # 	CheckEvent EVENT_BEAT_KARATE_MASTER

        # 	ret nz

        self.A = 0
        # 	ldh [hJoyHeld], a

        # 	ld [wSavedCoordIndex], a

        self.A = [wYCoord]
        # Compare A with 3
        # 	ret nz

        self.A = [wXCoord]
        # Compare A with 4
        # 	ret nz

        self.A = 1
        # 	ld [wSavedCoordIndex], a

        self.A = PLAYER_DIR_RIGHT
        # 	ld [wPlayerMovingDirection], a

        self.A = FIGHTINGDOJO_KARATE_MASTER
        # 	ldh [hSpriteIndex], a

        self.A = SPRITE_FACING_LEFT
        # 	ldh [hSpriteFacingDirection], a

        # self.SetSpriteFacingDirectionAndDelay()
        self.A = TEXT_FIGHTINGDOJO_KARATE_MASTER
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        return
        # 

        # LABEL: FightingDojoKarateMasterPostBattleScript
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, FightingDojoResetScripts
        self.A = [wSavedCoordIndex]
        self.A = self.A & self.A  #  nz if the player was at (4, 3), left of the Karate Master
        # Jump to z, .already_facing
        self.A = PLAYER_DIR_RIGHT
        # 	ld [wPlayerMovingDirection], a

        self.A = FIGHTINGDOJO_KARATE_MASTER
        # 	ldh [hSpriteIndex], a

        self.A = SPRITE_FACING_LEFT
        # 	ldh [hSpriteFacingDirection], a

        # self.SetSpriteFacingDirectionAndDelay()
        # .already_facing

        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        # 	SetEventRange EVENT_BEAT_KARATE_MASTER, EVENT_BEAT_FIGHTING_DOJO_TRAINER_3

        self.A = TEXT_FIGHTINGDOJO_KARATE_MASTER_I_WILL_GIVE_YOU_A_POKEMON
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = 0  #  SCRIPT_FIGHTINGDOJO_DEFAULT
        # 	ld [wJoyIgnore], a

        # 	ld [wFightingDojoCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: FightingDojo_TextPointers
        # 	def_text_pointers

        # 	dw_const FightingDojoKarateMasterText,                          TEXT_FIGHTINGDOJO_KARATE_MASTER

        # 	dw_const FightingDojoBlackbelt1Text,                            TEXT_FIGHTINGDOJO_BLACKBELT1

        # 	dw_const FightingDojoBlackbelt2Text,                            TEXT_FIGHTINGDOJO_BLACKBELT2

        # 	dw_const FightingDojoBlackbelt3Text,                            TEXT_FIGHTINGDOJO_BLACKBELT3

        # 	dw_const FightingDojoBlackbelt4Text,                            TEXT_FIGHTINGDOJO_BLACKBELT4

        # 	dw_const FightingDojoHitmonleePokeBallText,                     TEXT_FIGHTINGDOJO_HITMONLEE_POKE_BALL

        # 	dw_const FightingDojoHitmonchanPokeBallText,                    TEXT_FIGHTINGDOJO_HITMONCHAN_POKE_BALL

        # 	dw_const FightingDojoKarateMasterText.IWillGiveYouAPokemonText, TEXT_FIGHTINGDOJO_KARATE_MASTER_I_WILL_GIVE_YOU_A_POKEMON

        # 

        # LABEL: FightingDojoTrainerHeaders
        # 	def_trainers 2

        # LABEL: FightingDojoTrainerHeader0
        # 	trainer EVENT_BEAT_FIGHTING_DOJO_TRAINER_0, 4, FightingDojoBlackbelt1BattleText, FightingDojoBlackbelt1EndBattleText, FightingDojoBlackbelt1AfterBattleText

        # LABEL: FightingDojoTrainerHeader1
        # 	trainer EVENT_BEAT_FIGHTING_DOJO_TRAINER_1, 4, FightingDojoBlackbelt2BattleText, FightingDojoBlackbelt2EndBattleText, FightingDojoBlackbelt2AfterBattleText

        # LABEL: FightingDojoTrainerHeader2
        # 	trainer EVENT_BEAT_FIGHTING_DOJO_TRAINER_2, 3, FightingDojoBlackbelt3BattleText, FightingDojoBlackbelt3EndBattleText, FightingDojoBlackbelt3AfterBattleText

        # LABEL: FightingDojoTrainerHeader3
        # 	trainer EVENT_BEAT_FIGHTING_DOJO_TRAINER_3, 3, FightingDojoBlackbelt4BattleText, FightingDojoBlackbelt4EndBattleText, FightingDojoBlackbelt4AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: FightingDojoKarateMasterText
        # 	text_asm

        # 	CheckEvent EVENT_DEFEATED_FIGHTING_DOJO

        # Jump to nz, .defeated_dojo
        # 	CheckEventReuseA EVENT_BEAT_KARATE_MASTER

        # Jump to nz, .defeated_master
        self.HL = .Text
        # self.PrintText()
        self.HL = wStatusFlags3
        # 	set BIT_TALKED_TO_TRAINER, [hl]

        # 	set BIT_PRINT_END_BATTLE_TEXT, [hl]

        self.HL = .DefeatedText
        self.DE = .DefeatedText
        # self.SaveEndBattleTextPointers()
        # 	ldh a, [hSpriteIndex]

        # 	ld [wSpriteIndex], a

        # self.EngageMapTrainer()
        # self.InitBattleEnemyParameters()
        self.A = SCRIPT_FIGHTINGDOJO_KARATE_MASTER_POST_BATTLE
        # 	ld [wFightingDojoCurScript], a

        # 	ld [wCurMapScript], a

        # Jump to .end
        # .defeated_dojo

        self.HL = .StayAndTrainWithUsText
        # self.PrintText()
        # Jump to .end
        # .defeated_master

        self.HL = .IWillGiveYouAPokemonText
        # self.PrintText()
        # .end

        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _FightingDojoKarateMasterText

        # 	text_end

        # 

        # LABEL: .DefeatedText
        # 	text_far _FightingDojoKarateMasterDefeatedText

        # 	text_end

        # 

        # LABEL: .IWillGiveYouAPokemonText
        # 	text_far _FightingDojoKarateMasterIWillGiveYouAPokemonText

        # 	text_end

        # 

        # LABEL: .StayAndTrainWithUsText
        # 	text_far _FightingDojoKarateMasterStayAndTrainWithUsText

        # 	text_end

        # 

        # LABEL: FightingDojoBlackbelt1Text
        # 	text_asm

        self.HL = FightingDojoTrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: FightingDojoBlackbelt1BattleText
        # 	text_far _FightingDojoBlackbelt1BattleText

        # 	text_end

        # 

        # LABEL: FightingDojoBlackbelt1EndBattleText
        # 	text_far _FightingDojoBlackbelt1EndBattleText

        # 	text_end

        # 

        # LABEL: FightingDojoBlackbelt1AfterBattleText
        # 	text_far _FightingDojoBlackbelt1AfterBattleText

        # 	text_end

        # 

        # LABEL: FightingDojoBlackbelt2Text
        # 	text_asm

        self.HL = FightingDojoTrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: FightingDojoBlackbelt2BattleText
        # 	text_far _FightingDojoBlackbelt2BattleText

        # 	text_end

        # 

        # LABEL: FightingDojoBlackbelt2EndBattleText
        # 	text_far _FightingDojoBlackbelt2EndBattleText

        # 	text_end

        # 

        # LABEL: FightingDojoBlackbelt2AfterBattleText
        # 	text_far _FightingDojoBlackbelt2AfterBattleText

        # 	text_end

        # 

        # LABEL: FightingDojoBlackbelt3Text
        # 	text_asm

        self.HL = FightingDojoTrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: FightingDojoBlackbelt3BattleText
        # 	text_far _FightingDojoBlackbelt3BattleText

        # 	text_end

        # 

        # LABEL: FightingDojoBlackbelt3EndBattleText
        # 	text_far _FightingDojoBlackbelt3EndBattleText

        # 	text_end

        # 

        # LABEL: FightingDojoBlackbelt3AfterBattleText
        # 	text_far _FightingDojoBlackbelt3AfterBattleText

        # 	text_end

        # 

        # LABEL: FightingDojoBlackbelt4Text
        # 	text_asm

        self.HL = FightingDojoTrainerHeader3
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: FightingDojoBlackbelt4BattleText
        # 	text_far _FightingDojoBlackbelt4BattleText

        # 	text_end

        # 

        # LABEL: FightingDojoBlackbelt4EndBattleText
        # 	text_far _FightingDojoBlackbelt4EndBattleText

        # 	text_end

        # 

        # LABEL: FightingDojoBlackbelt4AfterBattleText
        # 	text_far _FightingDojoBlackbelt4AfterBattleText

        # 	text_end

        # 

        # LABEL: FightingDojoHitmonleePokeBallText
        # 	text_asm

        # 	CheckEitherEventSet EVENT_GOT_HITMONLEE, EVENT_GOT_HITMONCHAN

        # Jump to z, .GetMon
        self.HL = FightingDojoBetterNotGetGreedyText
        # self.PrintText()
        # Jump to .done
        # .GetMon

        self.A = HITMONLEE
        # self.DisplayPokedex()
        self.HL = .Text
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .done
        self.A = [wCurPartySpecies]
        self.B = self.A
        self.C = 30
        # self.GivePokemon()
        # Jump to nc, .done
        # 

        # 	; once Poké Ball is taken, hide sprite

        self.A = HS_FIGHTING_DOJO_GIFT_1
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        # 	SetEvents EVENT_GOT_HITMONLEE, EVENT_DEFEATED_FIGHTING_DOJO

        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _FightingDojoHitmonleePokeBallText

        # 	text_end

        # 

        # LABEL: FightingDojoHitmonchanPokeBallText
        # 	text_asm

        # 	CheckEitherEventSet EVENT_GOT_HITMONLEE, EVENT_GOT_HITMONCHAN

        # Jump to z, .GetMon
        self.HL = FightingDojoBetterNotGetGreedyText
        # self.PrintText()
        # Jump to .done
        # .GetMon

        self.A = HITMONCHAN
        # self.DisplayPokedex()
        self.HL = .Text
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .done
        self.A = [wCurPartySpecies]
        self.B = self.A
        self.C = 30
        # self.GivePokemon()
        # Jump to nc, .done
        # 	SetEvents EVENT_GOT_HITMONCHAN, EVENT_DEFEATED_FIGHTING_DOJO

        # 

        # 	; once Poké Ball is taken, hide sprite

        self.A = HS_FIGHTING_DOJO_GIFT_2
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _FightingDojoHitmonchanPokeBallText

        # 	text_end

        # 

        # LABEL: FightingDojoBetterNotGetGreedyText
        # 	text_far _FightingDojoBetterNotGetGreedyText

        # 	text_end


