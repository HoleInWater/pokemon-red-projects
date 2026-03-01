class Z80_engine_pokemon_learn_move:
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
        # LABEL: LearnMove
        # self.SaveScreenTilesToBuffer1()
        self.A = [wWhichPokemon]
        self.HL = wPartyMonNicks
        # self.GetPartyMonName()
        self.HL = wNameBuffer
        self.DE = wLearnMoveMonName
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        # 

        # LABEL: DontAbandonLearning
        self.HL = wPartyMon1Moves
        self.BC = wPartyMon2Moves - wPartyMon1Moves
        self.A = [wWhichPokemon]
        # self.AddNTimes()
        self.D = self.H
        self.E = self.L
        self.B = NUM_MOVES
        # .findEmptyMoveSlotLoop

        self.A = [hl]
        self.A = self.A & self.A
        # Jump to z, .next
        self.HL = (self.HL + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .findEmptyMoveSlotLoop
        # Stack operation: push de
        # self.TryingToLearn()
        # Stack operation: pop de
        # Jump to c, AbandonLearning
        # Stack operation: push hl
        # Stack operation: push de
        # 	ld [wNamedObjectIndex], a

        # self.GetMoveName()
        self.HL = OneTwoAndText
        # self.PrintText()
        # Stack operation: pop de
        # Stack operation: pop hl
        # .next

        self.A = [wMoveNum]
        # 	ld [hl], a

        self.BC = wPartyMon1PP - wPartyMon1Moves
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: push hl
        # Stack operation: push de
        self.A = (self.A - 1) & 0xFF
        self.HL = Moves
        self.BC = 0xMOVE_LENGT
        # self.AddNTimes()
        self.DE = wBuffer
        self.A = BANK(Moves)
        # self.FarCopyData()
        self.A = [wBuffer + 5]  #  a = move's max PP
        # Stack operation: pop de
        # Stack operation: pop hl
        # 	ld [hl], a

        self.A = [wIsInBattle]
        self.A = self.A & self.A
        # Jump to z, PrintLearnedMove
        self.A = [wWhichPokemon]
        self.B = self.A
        self.A = [wPlayerMonNumber]
        # Compare A with b
        # Jump to nz, PrintLearnedMove
        self.H = self.D
        self.L = self.E
        self.DE = wBattleMonMoves
        self.BC = NUM_MOVES
        # self.CopyData()
        self.BC = wPartyMon1PP - wPartyMon1OTID
        self.HL = (self.HL + BC) & 0xFF
        self.DE = wBattleMonPP
        self.BC = NUM_MOVES
        # self.CopyData()
        # Jump to PrintLearnedMove
        # 

        # LABEL: AbandonLearning
        self.HL = AbandonLearningText
        # self.PrintText()
        # 	hlcoord 14, 7

        # 	lb bc, 8, 15

        self.A = TWO_OPTION_MENU
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()  #  yes/no menu
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, DontAbandonLearning
        self.HL = DidNotLearnText
        # self.PrintText()
        self.B = 0
        return
        # 

        # LABEL: PrintLearnedMove
        self.HL = LearnedMove1Text
        # self.PrintText()
        self.B = 1
        return
        # 

        # LABEL: TryingToLearn
        # Stack operation: push hl
        self.HL = TryingToLearnText
        # self.PrintText()
        # 	hlcoord 14, 7

        # 	lb bc, 8, 15

        self.A = TWO_OPTION_MENU
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()  #  yes/no menu
        # Stack operation: pop hl
        self.A = [wCurrentMenuItem]
        # 	rra

        # 	ret c

        self.BC = -NUM_MOVES
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: push hl
        self.DE = wMoves
        self.BC = NUM_MOVES
        # self.CopyData()
        # 	callfar FormatMovesString

        # Stack operation: pop hl
        # .loop

        # Stack operation: push hl
        self.HL = WhichMoveToForgetText
        # self.PrintText()
        # 	hlcoord 4, 7

        self.B = 4
        self.C = 14
        # self.TextBoxBorder()
        # 	hlcoord 6, 8

        self.DE = wMovesString
        # 	ldh a, [hUILayoutFlags]

        # 	set BIT_SINGLE_SPACED_LINES, a

        # 	ldh [hUILayoutFlags], a

        # self.PlaceString()
        # 	ldh a, [hUILayoutFlags]

        # 	res BIT_SINGLE_SPACED_LINES, a

        # 	ldh [hUILayoutFlags], a

        self.HL = wTopMenuItemY
        self.A = 8
        # 	ld [hli], a ; wTopMenuItemY

        self.A = 5
        # 	ld [hli], a ; wTopMenuItemX

        self.A = 0
        # 	ld [hli], a ; wCurrentMenuItem

        self.HL = (self.HL + 1) & 0xFF
        self.A = [wNumMovesMinusOne]
        # 	ld [hli], a ; wMaxMenuItem

        self.A = PAD_A | PAD_B
        # 	ld [hli], a ; wMenuWatchedKeys

        # 	ld [hl], 0 ; wLastMenuItem

        self.HL = hUILayoutFlags
        # 	set BIT_DOUBLE_SPACED_MENU, [hl]

        # self.HandleMenuInput()
        self.HL = hUILayoutFlags
        # 	res BIT_DOUBLE_SPACED_MENU, [hl]

        # Stack operation: push af
        # self.LoadScreenTilesFromBuffer1()
        # Stack operation: pop af
        # Stack operation: pop hl
        # 	bit B_PAD_B, a

        # Jump to nz, .cancel
        # Stack operation: push hl
        self.A = [wCurrentMenuItem]
        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # Stack operation: push af
        # Stack operation: push bc
        # self.IsMoveHM()
        # Stack operation: pop bc
        # Stack operation: pop de
        self.A = self.D
        # Jump to c, .hm
        # Stack operation: pop hl
        self.HL = (self.HL + BC) & 0xFF
        self.A = self.A & self.A
        return
        # .hm

        self.HL = HMCantDeleteText
        # self.PrintText()
        # Stack operation: pop hl
        # Jump to .loop
        # .cancel

        # 	scf

        return
        # 

        # LABEL: LearnedMove1Text
        # 	text_far _LearnedMove1Text

        # 	sound_get_item_1 ; plays SFX_GET_ITEM_1 in the party menu (rare candy) and plays SFX_LEVEL_UP in battle

        # 	text_promptbutton

        # 	text_end

        # 

        # LABEL: WhichMoveToForgetText
        # 	text_far _WhichMoveToForgetText

        # 	text_end

        # 

        # LABEL: AbandonLearningText
        # 	text_far _AbandonLearningText

        # 	text_end

        # 

        # LABEL: DidNotLearnText
        # 	text_far _DidNotLearnText

        # 	text_end

        # 

        # LABEL: TryingToLearnText
        # 	text_far _TryingToLearnText

        # 	text_end

        # 

        # LABEL: OneTwoAndText
        # 	text_far _OneTwoAndText

        # 	text_pause

        # 	text_asm

        self.A = SFX_SWAP
        # self.PlaySoundWaitForCurrent()
        self.HL = PoofText
        return
        # 

        # LABEL: PoofText
        # 	text_far _PoofText

        # 	text_pause

        # LABEL: ForgotAndText
        # 	text_far _ForgotAndText

        # 	text_end

        # 

        # LABEL: HMCantDeleteText
        # 	text_far _HMCantDeleteText

        # 	text_end


