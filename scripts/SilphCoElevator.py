class Z80_scripts_SilphCoElevator:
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
        # LABEL: SilphCoElevator_Script
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # Stack operation: push hl
        # self.nz, SilphCoElevatorStoreWarpEntriesScript()
        # Stack operation: pop hl
        # 	bit BIT_CUR_MAP_USED_ELEVATOR, [hl]

        # 	res BIT_CUR_MAP_USED_ELEVATOR, [hl]

        # self.nz, SilphCoElevatorShakeScript()
        self.A = 0
        # 	ld [wAutoTextBoxDrawingControl], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        return
        # 

        # LABEL: SilphCoElevatorStoreWarpEntriesScript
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

        # LABEL: SilphCoElevatorCopyWarpMapsScript
        self.HL = SilphCoElevatorFloors
        # self.LoadItemList()
        self.HL = SilphCoElevatorWarpMaps
        self.DE = wElevatorWarpMaps
        self.BC = SilphCoElevatorWarpMaps.End - SilphCoElevatorWarpMaps
        # self.CopyData()
        return
        # 

        # LABEL: SilphCoElevatorFloors
        # 	db 11 ; #

        # 	db FLOOR_1F

        # 	db FLOOR_2F

        # 	db FLOOR_3F

        # 	db FLOOR_4F

        # 	db FLOOR_5F

        # 	db FLOOR_6F

        # 	db FLOOR_7F

        # 	db FLOOR_8F

        # 	db FLOOR_9F

        # 	db FLOOR_10F

        # 	db FLOOR_11F

        # 	db -1 ; end

        # 

        # ; These specify where the player goes after getting out of the elevator.

        # LABEL: SilphCoElevatorWarpMaps
        # 	; warp number, map id

        # 	db 3, SILPH_CO_1F

        # 	db 2, SILPH_CO_2F

        # 	db 2, SILPH_CO_3F

        # 	db 2, SILPH_CO_4F

        # 	db 2, SILPH_CO_5F

        # 	db 2, SILPH_CO_6F

        # 	db 2, SILPH_CO_7F

        # 	db 2, SILPH_CO_8F

        # 	db 2, SILPH_CO_9F

        # 	db 2, SILPH_CO_10F

        # 	db 1, SILPH_CO_11F

        # LABEL: .End
        # 

        # LABEL: SilphCoElevatorShakeScript
        # self.Delay3()
        # 	farcall ShakeElevator

        return
        # 

        # LABEL: SilphCoElevator_TextPointers
        # 	def_text_pointers

        # 	dw_const SilphCoElevatorElevatorText, TEXT_SILPHCOELEVATOR_ELEVATOR

        # 

        # LABEL: SilphCoElevatorElevatorText
        # 	text_asm

        # self.SilphCoElevatorCopyWarpMapsScript()
        self.HL = SilphCoElevatorWarpMaps
        # 	predef DisplayElevatorFloorMenu

        # Jump to TextScriptEnd

