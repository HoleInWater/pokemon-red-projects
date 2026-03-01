class Z80_home_npc_movement:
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
        # ; not zero if an NPC movement script is running, the player character is

        # ; automatically stepping down from a door, or joypad states are being simulated

        # LABEL: IsPlayerCharacterBeingControlledByGame:
        self.A = [wNPCMovementScriptPointerTableNum]
        self.A = self.A & self.A
        # 	ret nz

        self.A = [wMovementFlags]
        # 	bit BIT_EXITING_DOOR, a

        # 	ret nz

        self.A = [wStatusFlags5]
        self.A = self.A & 1 << BIT_SCRIPTED_MOVEMENT_STATE
        return
        # 

        # LABEL: RunNPCMovementScript:
        self.HL = wMovementFlags
        # 	bit BIT_STANDING_ON_DOOR, [hl]

        # 	res BIT_STANDING_ON_DOOR, [hl]

        # Jump to nz, .playerStepOutFromDoor
        self.A = [wNPCMovementScriptPointerTableNum]
        self.A = self.A & self.A
        # 	ret z

        self.A = (self.A - 1) & 0xFF
        # 	add a

        self.D = 0
        self.E = self.A
        self.HL = .NPCMovementScriptPointerTables
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # 	ldh a, [hLoadedROMBank]

        # Stack operation: push af
        self.A = [wNPCMovementScriptBank]
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        self.A = [wNPCMovementScriptFunctionNum]
        # self.CallFunctionInTable()
        # Stack operation: pop af
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        return
        # 

        # .NPCMovementScriptPointerTables

        # 	dw PalletMovementScriptPointerTable

        # 	dw PewterMuseumGuyMovementScriptPointerTable

        # 	dw PewterGymGuyMovementScriptPointerTable

        # .playerStepOutFromDoor

        # 	farjp PlayerStepOutFromDoor

        # 

        # LABEL: EndNPCMovementScript:
        # 	farjp _EndNPCMovementScript

        # 

        # LABEL: DebugPressedOrHeldB:
        # ; This is used to skip Trainer battles, the

        # ; Safari Game step counter, and some NPC scripts.

        # IF DEF(_DEBUG)

        self.A = [wStatusFlags6]
        # 	bit BIT_DEBUG_MODE, a

        # 	ret z

        # 	ldh a, [hJoyHeld]

        # 	bit B_PAD_B, a

        # 	ret nz

        # 	ldh a, [hJoyPressed]

        # 	bit B_PAD_B, a

        # ENDC

        return

