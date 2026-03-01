class Z80_scripts_BillsHouse:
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
        # LABEL: BillsHouse_Script
        # self.EnableAutoTextBoxDrawing()
        self.A = [wBillsHouseCurScript]
        self.HL = BillsHouse_ScriptPointers
        # Jump to CallFunctionInTable
        # 

        # LABEL: BillsHouse_ScriptPointers
        # 	def_script_pointers

        # 	dw_const BillsHouseDefaultScript,              SCRIPT_BILLSHOUSE_DEFAULT

        # 	dw_const BillsHousePokemonWalkToMachineScript, SCRIPT_BILLSHOUSE_POKEMON_WALK_TO_MACHINE

        # 	dw_const BillsHousePokemonEntersMachineScript, SCRIPT_BILLSHOUSE_POKEMON_ENTERS_MACHINE

        # 	dw_const BillsHouseBillExitsMachineScript,     SCRIPT_BILLSHOUSE_BILL_EXITS_MACHINE

        # 	dw_const BillsHouseCleanupScript,              SCRIPT_BILLSHOUSE_CLEANUP

        # 	dw_const BillsHousePCScript,                   SCRIPT_BILLSHOUSE_PC

        # 

        # LABEL: BillsHouseDefaultScript
        return
        # 

        # LABEL: BillsHousePokemonWalkToMachineScript
        self.A = [wSpritePlayerStateData1FacingDirection]
        self.A = self.A & self.A  #  cp SPRITE_FACING_DOWN
        self.DE = .PokemonWalkToMachineMovement
        # Jump to nz, .notDown
        self.DE = .PokemonWalkAroundPlayerMovement
        # .notDown

        self.A = BILLSHOUSE_BILL_POKEMON
        # 	ldh [hSpriteIndex], a

        # self.MoveSprite()
        self.A = SCRIPT_BILLSHOUSE_POKEMON_ENTERS_MACHINE
        # 	ld [wBillsHouseCurScript], a

        return
        # 

        # LABEL: .PokemonWalkToMachineMovement
        # 	db NPC_MOVEMENT_UP

        # 	db NPC_MOVEMENT_UP

        # 	db NPC_MOVEMENT_UP

        # 	db -1 ; end

        # 

        # ; make Bill walk around the player

        # LABEL: .PokemonWalkAroundPlayerMovement
        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_UP

        # 	db NPC_MOVEMENT_UP

        # 	db NPC_MOVEMENT_LEFT

        # 	db NPC_MOVEMENT_UP

        # 	db -1 ; end

        # 

        # LABEL: BillsHousePokemonEntersMachineScript
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        self.A = HS_BILL_POKEMON
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        # 	SetEvent EVENT_BILL_SAID_USE_CELL_SEPARATOR

        self.A = 0
        # 	ld [wJoyIgnore], a

        self.A = SCRIPT_BILLSHOUSE_BILL_EXITS_MACHINE
        # 	ld [wBillsHouseCurScript], a

        return
        # 

        # LABEL: BillsHouseBillExitsMachineScript
        # 	CheckEvent EVENT_USED_CELL_SEPARATOR_ON_BILL

        # 	ret z

        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = BILLSHOUSE_BILL1
        # 	ld [wSpriteIndex], a

        self.A = 0xc
        # 	ldh [hSpriteScreenYCoord], a

        self.A = 0x40
        # 	ldh [hSpriteScreenXCoord], a

        self.A = 6
        # 	ldh [hSpriteMapYCoord], a

        self.A = 5
        # 	ldh [hSpriteMapXCoord], a

        # self.SetSpritePosition1()
        self.A = HS_BILL_1
        # 	ld [wMissableObjectIndex], a

        # 	predef ShowObject

        self.C = 8
        # self.DelayFrames()
        self.A = BILLSHOUSE_BILL1
        # 	ldh [hSpriteIndex], a

        self.DE = BillExitMachineMovement
        # self.MoveSprite()
        self.A = SCRIPT_BILLSHOUSE_CLEANUP
        # 	ld [wBillsHouseCurScript], a

        return
        # 

        # LABEL: BillExitMachineMovement
        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_DOWN

        # 	db -1 ; end

        # 

        # LABEL: BillsHouseCleanupScript
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        self.A = 0
        # 	ld [wJoyIgnore], a

        # 	SetEvent EVENT_MET_BILL_2 ; this event seems redundant

        # 	SetEvent EVENT_MET_BILL

        self.A = SCRIPT_BILLSHOUSE_DEFAULT
        # 	ld [wBillsHouseCurScript], a

        return
        # 

        # LABEL: BillsHousePCScript
        self.A = TEXT_BILLSHOUSE_ACTIVATE_PC
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = SCRIPT_BILLSHOUSE_DEFAULT
        # 	ld [wBillsHouseCurScript], a

        return
        # 

        # LABEL: BillsHouse_TextPointers
        # 	def_text_pointers

        # 	dw_const BillsHouseBillPokemonText,               TEXT_BILLSHOUSE_BILL_POKEMON

        # 	dw_const BillsHouseBillSSTicketText,              TEXT_BILLSHOUSE_BILL_SS_TICKET

        # 	dw_const BillsHouseBillCheckOutMyRarePokemonText, TEXT_BILLSHOUSE_BILL_CHECK_OUT_MY_RARE_POKEMON

        # 	dw_const BillsHouseActivatePCScript,              TEXT_BILLSHOUSE_ACTIVATE_PC

        # 

        # LABEL: BillsHouseActivatePCScript
        # 	script_bills_pc

        # 

        # LABEL: BillsHouseBillPokemonText
        # 	text_asm

        self.HL = .ImNotAPokemonText
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .answered_no
        # .use_machine

        self.HL = .UseSeparationSystemText
        # self.PrintText()
        self.A = SCRIPT_BILLSHOUSE_POKEMON_WALK_TO_MACHINE
        # 	ld [wBillsHouseCurScript], a

        # Jump to .text_script_end
        # .answered_no

        self.HL = .NoYouGottaHelpText
        # self.PrintText()
        # Jump to .use_machine
        # .text_script_end

        # Jump to TextScriptEnd
        # 

        # LABEL: .ImNotAPokemonText
        # 	text_far _BillsHouseBillImNotAPokemonText

        # 	text_end

        # 

        # LABEL: .UseSeparationSystemText
        # 	text_far _BillsHouseBillUseSeparationSystemText

        # 	text_end

        # 

        # LABEL: .NoYouGottaHelpText
        # 	text_far _BillsHouseBillNoYouGottaHelpText

        # 	text_end

        # 

        # LABEL: BillsHouseBillSSTicketText
        # 	text_asm

        # 	CheckEvent EVENT_GOT_SS_TICKET

        # Jump to nz, .got_ss_ticket
        self.HL = .ThankYouText
        # self.PrintText()
        # 	lb bc, S_S_TICKET, 1

        # self.GiveItem()
        # Jump to nc, .bag_full
        self.HL = .SSTicketReceivedText
        # self.PrintText()
        # 	SetEvent EVENT_GOT_SS_TICKET

        self.A = HS_CERULEAN_GUARD_1
        # 	ld [wMissableObjectIndex], a

        # 	predef ShowObject

        self.A = HS_CERULEAN_GUARD_2
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        # .got_ss_ticket

        self.HL = .WhyDontYouGoInsteadOfMeText
        # self.PrintText()
        # Jump to .text_script_end
        # .bag_full

        self.HL = .SSTicketNoRoomText
        # self.PrintText()
        # .text_script_end

        # Jump to TextScriptEnd
        # 

        # LABEL: .ThankYouText
        # 	text_far _BillsHouseBillThankYouText

        # 	text_end

        # 

        # LABEL: .SSTicketReceivedText
        # 	text_far _SSTicketReceivedText

        # 	sound_get_key_item

        # 	text_promptbutton

        # 	text_end

        # 

        # LABEL: .SSTicketNoRoomText
        # 	text_far _SSTicketNoRoomText

        # 	text_end

        # 

        # LABEL: .WhyDontYouGoInsteadOfMeText
        # 	text_far _BillsHouseBillWhyDontYouGoInsteadOfMeText

        # 	text_end

        # 

        # LABEL: BillsHouseBillCheckOutMyRarePokemonText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _BillsHouseBillCheckOutMyRarePokemonText

        # 	text_end


