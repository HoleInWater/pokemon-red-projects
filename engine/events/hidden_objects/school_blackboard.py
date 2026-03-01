class Z80_engine_events_hidden_objects_school_blackboard:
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
        # LABEL: PrintBlackboardLinkCableText
        # self.EnableAutoTextBoxDrawing()
        self.A = 0x1
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        self.A = [wHiddenObjectFunctionArgument]
        # self.PrintPredefTextID()
        return
        # 

        # LABEL: LinkCableHelp:
        # 	text_asm

        # self.SaveScreenTilesToBuffer1()
        self.HL = LinkCableHelpText1
        # self.PrintText()
        self.A = 0
        # 	ld [wMenuItemOffset], a ; not used

        # 	ld [wCurrentMenuItem], a

        # 	ld [wLastMenuItem], a

        self.A = PAD_A | PAD_B
        # 	ld [wMenuWatchedKeys], a

        self.A = 3
        # 	ld [wMaxMenuItem], a

        self.A = 2
        # 	ld [wTopMenuItemY], a

        self.A = 1
        # 	ld [wTopMenuItemX], a

        # .linkHelpLoop

        self.HL = wStatusFlags5
        # 	set BIT_NO_TEXT_DELAY, [hl]

        # 	hlcoord 0, 0

        self.B = 8
        self.C = 13
        # self.TextBoxBorder()
        # 	hlcoord 2, 2

        self.DE = HowToLinkText
        # self.PlaceString()
        self.HL = LinkCableHelpText2
        # self.PrintText()
        # self.HandleMenuInput()
        # 	bit B_PAD_B, a

        # Jump to nz, .exit
        self.A = [wCurrentMenuItem]
        # Compare A with 3  #  pressed a on "STOP READING"
        # Jump to z, .exit
        self.HL = wStatusFlags5
        # 	res BIT_NO_TEXT_DELAY, [hl]

        self.HL = LinkCableInfoTexts
        # 	add a

        self.D = 0
        self.E = self.A
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # self.PrintText()
        # Jump to .linkHelpLoop
        # .exit

        self.HL = wStatusFlags5
        # 	res BIT_NO_TEXT_DELAY, [hl]

        # self.LoadScreenTilesFromBuffer1()
        # Jump to TextScriptEnd
        # 

        # LABEL: LinkCableHelpText1
        # 	text_far _LinkCableHelpText1

        # 	text_end

        # 

        # LABEL: LinkCableHelpText2
        # 	text_far _LinkCableHelpText2

        # 	text_end

        # 

        # LABEL: HowToLinkText
        # 	db   "HOW TO LINK"

        # 	next "COLOSSEUM"

        # 	next "TRADE CENTER"

        # 	next "STOP READING@"

        # 

        # LABEL: LinkCableInfoTexts
        # 	dw LinkCableInfoText1

        # 	dw LinkCableInfoText2

        # 	dw LinkCableInfoText3

        # 

        # LABEL: LinkCableInfoText1
        # 	text_far _LinkCableInfoText1

        # 	text_end

        # 

        # LABEL: LinkCableInfoText2
        # 	text_far _LinkCableInfoText2

        # 	text_end

        # 

        # LABEL: LinkCableInfoText3
        # 	text_far _LinkCableInfoText3

        # 	text_end

        # 

        # LABEL: ViridianSchoolBlackboard:
        # 	text_asm

        # self.SaveScreenTilesToBuffer1()
        self.HL = ViridianSchoolBlackboardText1
        # self.PrintText()
        self.A = 0
        # 	ld [wMenuItemOffset], a

        # 	ld [wCurrentMenuItem], a

        # 	ld [wLastMenuItem], a

        self.A = PAD_LEFT | PAD_RIGHT | PAD_A | PAD_B
        # 	ld [wMenuWatchedKeys], a

        self.A = 2
        # 	ld [wMaxMenuItem], a

        self.A = 2
        # 	ld [wTopMenuItemY], a

        self.A = 1
        # 	ld [wTopMenuItemX], a

        # .blackboardLoop

        self.HL = wStatusFlags5
        # 	set BIT_NO_TEXT_DELAY, [hl]

        # 	hlcoord 0, 0

        # 	lb bc, 6, 10

        # self.TextBoxBorder()
        # 	hlcoord 1, 2

        self.DE = StatusAilmentText1
        # self.PlaceString()
        # 	hlcoord 6, 2

        self.DE = StatusAilmentText2
        # self.PlaceString()
        self.HL = ViridianSchoolBlackboardText2
        # self.PrintText()
        # self.HandleMenuInput()  #  pressing up and down is handled in here
        # 	bit B_PAD_B, a ; pressed b

        # Jump to nz, .exitBlackboard
        # 	bit B_PAD_RIGHT, a

        # Jump to z, .didNotPressRight
        # 	; move cursor to right column

        self.A = 2
        # 	ld [wMaxMenuItem], a

        self.A = 2
        # 	ld [wTopMenuItemY], a

        self.A = 6
        # 	ld [wTopMenuItemX], a

        self.A = 3  #  in the the right column, use an offset to prevent overlap
        # 	ld [wMenuItemOffset], a

        # Jump to .blackboardLoop
        # .didNotPressRight

        # 	bit B_PAD_LEFT, a

        # Jump to z, .didNotPressLeftOrRight
        # 	; move cursor to left column

        self.A = 2
        # 	ld [wMaxMenuItem], a

        self.A = 2
        # 	ld [wTopMenuItemY], a

        self.A = 1
        # 	ld [wTopMenuItemX], a

        self.A = 0
        # 	ld [wMenuItemOffset], a

        # Jump to .blackboardLoop
        # .didNotPressLeftOrRight

        self.A = [wCurrentMenuItem]
        self.B = self.A
        self.A = [wMenuItemOffset]
        # 	add b

        # Compare A with 5  #  cursor is pointing to "QUIT"
        # Jump to z, .exitBlackboard
        # 	; we must have pressed a on a status condition

        # 	; so print the text

        self.HL = wStatusFlags5
        # 	res BIT_NO_TEXT_DELAY, [hl]

        self.HL = ViridianBlackboardStatusPointers
        # 	add a

        self.D = 0
        self.E = self.A
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # self.PrintText()
        # Jump to .blackboardLoop
        # .exitBlackboard

        self.HL = wStatusFlags5
        # 	res BIT_NO_TEXT_DELAY, [hl]

        # self.LoadScreenTilesFromBuffer1()
        # Jump to TextScriptEnd
        # 

        # LABEL: ViridianSchoolBlackboardText1
        # 	text_far _ViridianSchoolBlackboardText1

        # 	text_end

        # 

        # LABEL: ViridianSchoolBlackboardText2
        # 	text_far _ViridianSchoolBlackboardText2

        # 	text_end

        # 

        # LABEL: StatusAilmentText1
        # 	db   " SLP"

        # 	next " PSN"

        # 	next " PAR@"

        # 

        # LABEL: StatusAilmentText2
        # 	db   " BRN"

        # 	next " FRZ"

        # 	next " QUIT@"

        # 

        # 	db "@" ; unused

        # 

        # LABEL: ViridianBlackboardStatusPointers
        # 	dw ViridianBlackboardSleepText

        # 	dw ViridianBlackboardPoisonText

        # 	dw ViridianBlackboardPrlzText

        # 	dw ViridianBlackboardBurnText

        # 	dw ViridianBlackboardFrozenText

        # 

        # LABEL: ViridianBlackboardSleepText
        # 	text_far _ViridianBlackboardSleepText

        # 	text_end

        # 

        # LABEL: ViridianBlackboardPoisonText
        # 	text_far _ViridianBlackboardPoisonText

        # 	text_end

        # 

        # LABEL: ViridianBlackboardPrlzText
        # 	text_far _ViridianBlackboardPrlzText

        # 	text_end

        # 

        # LABEL: ViridianBlackboardBurnText
        # 	text_far _ViridianBlackboardBurnText

        # 	text_end

        # 

        # LABEL: ViridianBlackboardFrozenText
        # 	text_far _ViridianBlackboardFrozenText

        # 	text_end


