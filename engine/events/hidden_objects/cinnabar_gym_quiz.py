class Z80_engine_events_hidden_objects_cinnabar_gym_quiz:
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
        # LABEL: PrintCinnabarQuiz
        self.A = [wSpritePlayerStateData1FacingDirection]
        # Compare A with SPRITE_FACING_UP
        # 	ret nz

        # self.EnableAutoTextBoxDrawing()
        # 	tx_pre_jump CinnabarGymQuiz

        # 

        # LABEL: CinnabarGymQuiz:
        # 	text_asm

        self.A = 0
        # 	ld [wOpponentAfterWrongAnswer], a

        self.A = [wHiddenObjectFunctionArgument]
        # Stack operation: push af
        self.A = self.A & $F
        # 	ldh [hGymGateIndex], a

        # Stack operation: pop af
        self.A = self.A & $F0
        # 	swap a

        # 	ldh [hGymGateAnswer], a

        self.HL = CinnabarGymQuizIntroText
        # self.PrintText()
        # 	ldh a, [hGymGateIndex]

        self.A = (self.A - 1) & 0xFF
        # 	add a

        self.D = 0
        self.E = self.A
        self.HL = CinnabarQuizQuestions
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # self.PrintText()
        self.A = 1
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        # self.CinnabarGymQuiz_AskQuestion()
        # Jump to TextScriptEnd
        # 

        # LABEL: CinnabarGymQuizIntroText
        # 	text_far _CinnabarGymQuizIntroText

        # 	text_end

        # 

        # LABEL: CinnabarQuizQuestions
        # 	dw CinnabarQuizQuestionsText1

        # 	dw CinnabarQuizQuestionsText2

        # 	dw CinnabarQuizQuestionsText3

        # 	dw CinnabarQuizQuestionsText4

        # 	dw CinnabarQuizQuestionsText5

        # 	dw CinnabarQuizQuestionsText6

        # 

        # LABEL: CinnabarQuizQuestionsText1
        # 	text_far _CinnabarQuizQuestionsText1

        # 	text_end

        # 

        # LABEL: CinnabarQuizQuestionsText2
        # 	text_far _CinnabarQuizQuestionsText2

        # 	text_end

        # 

        # LABEL: CinnabarQuizQuestionsText3
        # 	text_far _CinnabarQuizQuestionsText3

        # 	text_end

        # 

        # LABEL: CinnabarQuizQuestionsText4
        # 	text_far _CinnabarQuizQuestionsText4

        # 	text_end

        # 

        # LABEL: CinnabarQuizQuestionsText5
        # 	text_far _CinnabarQuizQuestionsText5

        # 	text_end

        # 

        # LABEL: CinnabarQuizQuestionsText6
        # 	text_far _CinnabarQuizQuestionsText6

        # 	text_end

        # 

        # LABEL: CinnabarGymGateFlagAction
        # 	EventFlagAddress hl, EVENT_CINNABAR_GYM_GATE0_UNLOCKED

        # 	predef_jump FlagActionPredef

        # 

        # LABEL: CinnabarGymQuiz_AskQuestion
        # self.YesNoChoice()
        # 	ldh a, [hGymGateAnswer]

        self.C = self.A
        self.A = [wCurrentMenuItem]
        # Compare A with c
        # Jump to nz, .wrongAnswer
        self.HL = wCurrentMapScriptFlags
        # 	set BIT_CUR_MAP_LOADED_1, [hl]

        # 	ldh a, [hGymGateIndex]

        # 	ldh [hBackupGymGateIndex], a

        self.HL = CinnabarGymQuizCorrectText
        # self.PrintText()
        # 	ldh a, [hBackupGymGateIndex]

        # 	AdjustEventBit EVENT_CINNABAR_GYM_GATE0_UNLOCKED, 0

        self.C = self.A
        self.B = FLAG_SET
        # self.CinnabarGymGateFlagAction()
        # Jump to UpdateCinnabarGymGateTileBlocks_
        # .wrongAnswer

        # self.WaitForSoundToFinish()
        self.A = SFX_DENIED
        # self.PlaySound()
        # self.WaitForSoundToFinish()
        self.HL = CinnabarGymQuizIncorrectText
        # self.PrintText()
        # 	ldh a, [hGymGateIndex]

        # 	add $2

        # 	AdjustEventBit EVENT_BEAT_CINNABAR_GYM_TRAINER_0, 2

        self.C = self.A
        self.B = FLAG_TEST
        # 	EventFlagAddress hl, EVENT_BEAT_CINNABAR_GYM_TRAINER_0

        # 	predef FlagActionPredef

        self.A = self.C
        self.A = self.A & self.A
        # 	ret nz

        # 	ldh a, [hGymGateIndex]

        # 	add $2

        # 	ld [wOpponentAfterWrongAnswer], a

        return
        # 

        # LABEL: CinnabarGymQuizCorrectText
        # 	sound_get_item_1

        # 	text_far _CinnabarGymQuizCorrectText

        # 	text_promptbutton

        # 	text_asm

        # 

        # 	ldh a, [hBackupGymGateIndex]

        # 	AdjustEventBit EVENT_CINNABAR_GYM_GATE0_UNLOCKED, 0

        self.C = self.A
        self.B = FLAG_TEST
        # self.CinnabarGymGateFlagAction()
        self.A = self.C
        self.A = self.A & self.A
        # Jump to nz, TextScriptEnd
        # self.WaitForSoundToFinish()
        self.A = SFX_GO_INSIDE
        # self.PlaySound()
        # self.WaitForSoundToFinish()
        # Jump to TextScriptEnd
        # 

        # LABEL: CinnabarGymQuizIncorrectText
        # 	text_far _CinnabarGymQuizIncorrectText

        # 	text_end

        # 

        # LABEL: UpdateCinnabarGymGateTileBlocks_:
        # ; Update the overworld map with open floor blocks or locked gate blocks

        # ; depending on event flags.

        self.A = 6
        # 	ldh [hGymGateIndex], a

        # .loop

        # 	ldh a, [hGymGateIndex]

        self.A = (self.A - 1) & 0xFF
        # 	add a

        # 	add a

        self.D = 0
        self.E = self.A
        self.HL = CinnabarGymGateCoords
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]
        self.B = [hl]
        self.C = self.A
        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]
        # 	ld [wGymGateTileBlock], a

        # Stack operation: push bc
        # 	ldh a, [hGymGateIndex]

        # 	ldh [hBackupGymGateIndex], a

        # 	AdjustEventBit EVENT_CINNABAR_GYM_GATE0_UNLOCKED, 0

        self.C = self.A
        self.B = FLAG_TEST
        # self.CinnabarGymGateFlagAction()
        self.A = self.C
        self.A = self.A & self.A
        # Jump to nz, .unlocked
        self.A = [wGymGateTileBlock]
        # Jump to .next
        # .unlocked

        self.A = 0xe
        # .next

        # Stack operation: pop bc
        # 	ld [wNewTileBlockID], a

        # 	predef ReplaceTileBlock

        self.HL = hGymGateIndex
        # 	dec [hl]

        # Jump to nz, .loop
        return
        # 

        # MACRO gym_gate_coord

        # 	db \1, \2, \3, 0

        # ENDM

        # 

        # DEF HORIZONTAL_GATE_BLOCK EQU $54

        # DEF VERTICAL_GATE_BLOCK   EQU $5f

        # 

        # LABEL: CinnabarGymGateCoords
        # 	; x coord, y coord, block id

        # 	gym_gate_coord 9, 3, HORIZONTAL_GATE_BLOCK

        # 	gym_gate_coord 6, 3, HORIZONTAL_GATE_BLOCK

        # 	gym_gate_coord 6, 6, HORIZONTAL_GATE_BLOCK

        # 	gym_gate_coord 3, 8, VERTICAL_GATE_BLOCK

        # 	gym_gate_coord 2, 6, HORIZONTAL_GATE_BLOCK

        # 	gym_gate_coord 2, 3, HORIZONTAL_GATE_BLOCK


