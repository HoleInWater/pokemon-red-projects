class Z80_scripts_CinnabarLabFossilRoom:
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
        # LABEL: CinnabarLabFossilRoom_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: CinnabarLabFossilRoom_TextPointers
        # 	def_text_pointers

        # 	dw_const CinnabarLabFossilRoomScientist1Text, TEXT_CINNABARLABFOSSILROOM_SCIENTIST1

        # 	dw_const CinnabarLabFossilRoomScientist2Text, TEXT_CINNABARLABFOSSILROOM_SCIENTIST2

        # 

        # LABEL: Lab4Script_GetFossilsInBag
        # ; construct a list of all fossils in the player's bag

        self.A = 0
        # 	ld [wFilteredBagItemsCount], a

        self.DE = wFilteredBagItems
        self.HL = FossilsList
        # .loop

        self.A = [hli]
        self.A = self.A & self.A
        # Jump to z, .done
        # Stack operation: push hl
        # Stack operation: push de
        # 	ld [wTempByteValue], a

        self.B = self.A
        # 	predef GetQuantityOfItemInBag

        # Stack operation: pop de
        # Stack operation: pop hl
        self.A = self.B
        self.A = self.A & self.A
        # Jump to z, .loop
        # 	; A fossil is in the bag

        self.A = [wTempByteValue]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # Stack operation: push hl
        self.HL = wFilteredBagItemsCount
        # 	inc [hl]

        # Stack operation: pop hl
        # Jump to .loop
        # .done

        self.A = 0xff
        # 	ld [de], a

        return
        # 

        # LABEL: FossilsList
        # 	db DOME_FOSSIL

        # 	db HELIX_FOSSIL

        # 	db OLD_AMBER

        # 	db 0 ; end

        # 

        # LABEL: CinnabarLabFossilRoomScientist1Text
        # 	text_asm

        # 	CheckEvent EVENT_GAVE_FOSSIL_TO_LAB

        # Jump to nz, .check_done_reviving
        self.HL = .Text
        # self.PrintText()
        # self.Lab4Script_GetFossilsInBag()
        self.A = [wFilteredBagItemsCount]
        self.A = self.A & self.A
        # Jump to z, .no_fossils
        # 	farcall GiveFossilToCinnabarLab

        # Jump to .done
        # .no_fossils

        self.HL = .NoFossilsText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # .check_done_reviving

        # 	CheckEventAfterBranchReuseA EVENT_LAB_STILL_REVIVING_FOSSIL, EVENT_GAVE_FOSSIL_TO_LAB

        # Jump to z, .done_reviving
        self.HL = .GoForAWalkText
        # self.PrintText()
        # Jump to .done
        # .done_reviving

        # self.LoadFossilItemAndMonNameBank1D()
        self.HL = .FossilIsBackToLifeText
        # self.PrintText()
        # 	SetEvent EVENT_LAB_HANDING_OVER_FOSSIL_MON

        self.A = [wFossilMon]
        self.B = self.A
        self.C = 30
        # self.GivePokemon()
        # Jump to nc, .done
        # 	ResetEvents EVENT_GAVE_FOSSIL_TO_LAB, EVENT_LAB_STILL_REVIVING_FOSSIL, EVENT_LAB_HANDING_OVER_FOSSIL_MON

        # Jump to .done
        # 

        # LABEL: .Text
        # 	text_far _CinnabarLabFossilRoomScientist1Text

        # 	text_end

        # 

        # LABEL: .NoFossilsText
        # 	text_far _CinnabarLabFossilRoomScientist1NoFossilsText

        # 	text_end

        # 

        # LABEL: .GoForAWalkText
        # 	text_far _CinnabarLabFossilRoomScientist1GoForAWalkText

        # 	text_end

        # 

        # LABEL: .FossilIsBackToLifeText
        # 	text_far _CinnabarLabFossilRoomScientist1FossilIsBackToLifeText

        # 	text_end

        # 

        # LABEL: CinnabarLabFossilRoomScientist2Text
        # 	text_asm

        self.A = TRADE_FOR_SAILOR
        # 	ld [wWhichTrade], a

        # 	predef DoInGameTradeDialogue

        # Jump to TextScriptEnd
        # 

        # LABEL: LoadFossilItemAndMonNameBank1D
        # 	farjp LoadFossilItemAndMonName


