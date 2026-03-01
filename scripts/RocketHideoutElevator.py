class Z80_scripts_RocketHideoutElevator:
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
        # LABEL: RocketHideoutElevator_Script
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # Stack operation: push hl
        # self.nz, RocketHideoutElevatorStoreWarpEntriesScript()
        # Stack operation: pop hl
        # 	bit BIT_CUR_MAP_USED_ELEVATOR, [hl]

        # 	res BIT_CUR_MAP_USED_ELEVATOR, [hl]

        # self.nz, RocketHideoutElevatorShakeScript()
        self.A = 0
        # 	ld [wAutoTextBoxDrawingControl], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        return
        # 

        # LABEL: RocketHideoutElevatorStoreWarpEntriesScript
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

        # LABEL: RocketHideoutElevatorScript
        self.HL = RocketHideoutElevatorFloors
        # self.LoadItemList()
        self.HL = RocketHideoutElevatorWarpMaps
        self.DE = wElevatorWarpMaps
        self.BC = RocketHideoutElevatorWarpMaps.End - RocketHideoutElevatorWarpMaps
        # self.CopyData()
        return
        # 

        # LABEL: RocketHideoutElevatorFloors
        # 	db 3 ; #

        # 	db FLOOR_B1F

        # 	db FLOOR_B2F

        # 	db FLOOR_B4F

        # 	db -1 ; end

        # 

        # ; These specify where the player goes after getting out of the elevator.

        # LABEL: RocketHideoutElevatorWarpMaps
        # 	; warp number, map id

        # 	db 4, ROCKET_HIDEOUT_B1F

        # 	db 4, ROCKET_HIDEOUT_B2F

        # 	db 2, ROCKET_HIDEOUT_B4F

        # LABEL: .End
        # 

        # LABEL: RocketHideoutElevatorShakeScript
        # self.Delay3()
        # 	farcall ShakeElevator

        return
        # 

        # LABEL: RocketHideoutElevator_TextPointers
        # 	def_text_pointers

        # 	dw_const RocketHideoutElevatorText, TEXT_ROCKETHIDEOUTELEVATOR

        # 

        # LABEL: RocketHideoutElevatorText
        # 	text_asm

        self.B = LIFT_KEY
        # self.IsItemInBag()
        # Jump to z, .no_key
        # self.RocketHideoutElevatorScript()
        self.HL = RocketHideoutElevatorWarpMaps
        # 	predef DisplayElevatorFloorMenu

        # Jump to .text_script_end
        # .no_key

        self.HL = .AppearsToNeedKeyText
        # self.PrintText()
        # .text_script_end

        # Jump to TextScriptEnd
        # 

        # LABEL: .AppearsToNeedKeyText
        # 	text_far _RocketHideoutElevatorAppearsToNeedKeyText

        # 	text_waitbutton

        # 	text_end


