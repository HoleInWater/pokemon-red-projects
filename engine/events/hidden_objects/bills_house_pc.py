class Z80_engine_events_hidden_objects_bills_house_pc:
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
        # LABEL: BillsHousePC
        # self.EnableAutoTextBoxDrawing()
        self.A = [wSpritePlayerStateData1FacingDirection]
        # Compare A with SPRITE_FACING_UP
        # 	ret nz

        # 	CheckEvent EVENT_LEFT_BILLS_HOUSE_AFTER_HELPING

        # Jump to nz, .displayBillsHousePokemonList
        # 	CheckEventReuseA EVENT_USED_CELL_SEPARATOR_ON_BILL

        # Jump to nz, .displayBillsHouseMonitorText
        # 	CheckEventReuseA EVENT_BILL_SAID_USE_CELL_SEPARATOR

        # Jump to nz, .doCellSeparator
        # .displayBillsHouseMonitorText

        # 	tx_pre_jump BillsHouseMonitorText

        # .doCellSeparator

        self.A = 0x1
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        # 	tx_pre BillsHouseInitiatedText

        self.C = 32
        # self.DelayFrames()
        self.A = SFX_TINK
        # self.PlaySound()
        # self.WaitForSoundToFinish()
        self.C = 80
        # self.DelayFrames()
        self.A = SFX_SHRINK
        # self.PlaySound()
        # self.WaitForSoundToFinish()
        self.C = 48
        # self.DelayFrames()
        self.A = SFX_TINK
        # self.PlaySound()
        # self.WaitForSoundToFinish()
        self.C = 32
        # self.DelayFrames()
        self.A = SFX_GET_ITEM_1
        # self.PlaySound()
        # self.WaitForSoundToFinish()
        # self.PlayDefaultMusic()
        # 	SetEvent EVENT_USED_CELL_SEPARATOR_ON_BILL

        return
        # .displayBillsHousePokemonList

        self.A = 0x1
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        # 	tx_pre BillsHousePokemonList

        return
        # 

        # LABEL: BillsHouseMonitorText:
        # 	text_far _BillsHouseMonitorText

        # 	text_end

        # 

        # LABEL: BillsHouseInitiatedText:
        # 	text_far _BillsHouseInitiatedText

        # 	text_promptbutton

        # 	text_asm

        self.A = SFX_STOP_ALL_MUSIC
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        self.C = 16
        # self.DelayFrames()
        self.A = 0xSFX_SWITC
        # self.PlaySound()
        # self.WaitForSoundToFinish()
        self.C = 60
        # self.DelayFrames()
        # Jump to TextScriptEnd
        # 

        # LABEL: BillsHousePokemonList:
        # 	text_asm

        # self.SaveScreenTilesToBuffer1()
        self.HL = BillsHousePokemonListText1
        # self.PrintText()
        self.A = 0
        # 	ld [wMenuItemOffset], a ; not used

        # 	ld [wCurrentMenuItem], a

        # 	ld [wLastMenuItem], a

        self.A = PAD_A | PAD_B
        # 	ld [wMenuWatchedKeys], a

        self.A = 4
        # 	ld [wMaxMenuItem], a

        self.A = 2
        # 	ld [wTopMenuItemY], a

        self.A = 1
        # 	ld [wTopMenuItemX], a

        # .billsPokemonLoop

        self.HL = wStatusFlags5
        # 	set BIT_NO_TEXT_DELAY, [hl]

        # 	hlcoord 0, 0

        self.B = 10
        self.C = 9
        # self.TextBoxBorder()
        # 	hlcoord 2, 2

        self.DE = BillsMonListText
        # self.PlaceString()
        self.HL = BillsHousePokemonListText2
        # self.PrintText()
        # self.SaveScreenTilesToBuffer2()
        # self.HandleMenuInput()
        # 	bit B_PAD_B, a

        # Jump to nz, .cancel
        self.A = [wCurrentMenuItem]
        # 	add EEVEE

        # Compare A with EEVEE
        # Jump to z, .displayPokedex
        # Compare A with FLAREON
        # Jump to z, .displayPokedex
        # Compare A with JOLTEON
        # Jump to z, .displayPokedex
        # Compare A with VAPOREON
        # Jump to z, .displayPokedex
        # Jump to .cancel
        # .displayPokedex

        # self.DisplayPokedex()
        # self.LoadScreenTilesFromBuffer2()
        # Jump to .billsPokemonLoop
        # .cancel

        self.HL = wStatusFlags5
        # 	res BIT_NO_TEXT_DELAY, [hl]

        # self.LoadScreenTilesFromBuffer2()
        # Jump to TextScriptEnd
        # 

        # LABEL: BillsHousePokemonListText1
        # 	text_far _BillsHousePokemonListText1

        # 	text_end

        # 

        # LABEL: BillsMonListText
        # 	db   "EEVEE"

        # 	next "FLAREON"

        # 	next "JOLTEON"

        # 	next "VAPOREON"

        # 	next "CANCEL@"

        # 

        # LABEL: BillsHousePokemonListText2
        # 	text_far _BillsHousePokemonListText2

        # 	text_end


