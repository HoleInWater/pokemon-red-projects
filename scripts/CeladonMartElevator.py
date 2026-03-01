class Z80_scripts_CeladonMartElevator:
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
        # LABEL: CeladonMartElevator_Script
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # Stack operation: push hl
        # self.nz, CeladonMartElevatorStoreWarpEntriesScript()
        # Stack operation: pop hl
        # 	bit BIT_CUR_MAP_USED_ELEVATOR, [hl]

        # 	res BIT_CUR_MAP_USED_ELEVATOR, [hl]

        # self.nz, CeladonMartElevatorShakeScript()
        self.A = 0
        # 	ld [wAutoTextBoxDrawingControl], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        return
        # 

        # LABEL: CeladonMartElevatorStoreWarpEntriesScript
        self.HL = wWarpEntries
        self.A = [wWarpedFromWhichWarp]
        self.B = self.A
        self.A = [wWarpedFromWhichMap]
        self.C = self.A
        # self..StoreWarpEntry()
        # 	; fallthrough

        # LABEL: .StoreWarpEntry
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.A = self.B
        # 	ld [hli], a

        self.A = self.C
        # 	ld [hli], a

        return
        # 

        # LABEL: CeladonMartElevatorCopyWarpMapsScript
        self.HL = CeladonMartElevatorFloors
        # self.LoadItemList()
        self.HL = CeladonMartElevatorWarpMaps
        self.DE = wElevatorWarpMaps
        self.BC = CeladonMartElevatorWarpMaps.End - CeladonMartElevatorWarpMaps
        # Jump to CopyData
        # 

        # LABEL: CeladonMartElevatorFloors
        # 	db 5 ; #

        # 	db FLOOR_1F

        # 	db FLOOR_2F

        # 	db FLOOR_3F

        # 	db FLOOR_4F

        # 	db FLOOR_5F

        # 	db -1 ; end

        # 

        # ; These specify where the player goes after getting out of the elevator.

        # LABEL: CeladonMartElevatorWarpMaps
        # 	; warp number, map id

        # 	db 5, CELADON_MART_1F

        # 	db 2, CELADON_MART_2F

        # 	db 2, CELADON_MART_3F

        # 	db 2, CELADON_MART_4F

        # 	db 2, CELADON_MART_5F

        # LABEL: .End
        # 

        # LABEL: CeladonMartElevatorShakeScript
        # 	farjp ShakeElevator

        # 

        # LABEL: CeladonMartElevator_TextPointers
        # 	def_text_pointers

        # 	dw_const CeladonMartElevatorText, TEXT_CELADONMARTELEVATOR

        # 

        # LABEL: CeladonMartElevatorText
        # 	text_asm

        # self.CeladonMartElevatorCopyWarpMapsScript()
        self.HL = CeladonMartElevatorWarpMaps
        # 	predef DisplayElevatorFloorMenu

        # Jump to TextScriptEnd

