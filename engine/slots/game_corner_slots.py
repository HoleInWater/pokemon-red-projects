class Z80_engine_slots_game_corner_slots:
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
        # LABEL: StartSlotMachine
        self.A = [wHiddenObjectFunctionArgument]
        # Compare A with SLOTS_OUTOFORDER
        # Jump to z, .printOutOfOrder
        # Compare A with SLOTS_OUTTOLUNCH
        # Jump to z, .printOutToLunch
        # Compare A with SLOTS_SOMEONESKEYS
        # Jump to z, .printSomeonesKeys
        # 	farcall AbleToPlaySlotsCheck

        self.A = [wCanPlaySlots]
        self.A = self.A & self.A
        # 	ret z

        self.A = [wLuckySlotHiddenObjectIndex]
        self.B = self.A
        self.A = [wHiddenObjectIndex]
        self.A = (self.A + 1) & 0xFF
        # Compare A with b
        # Jump to z, .match
        self.A = 253
        # Jump to .next
        # .match

        self.A = 250
        # .next

        # 	ld [wSlotMachineSevenAndBarModeChance], a

        # 	ldh a, [hLoadedROMBank]

        # 	ld [wSlotMachineSavedROMBank], a

        # self.PromptUserToPlaySlots()
        return
        # .printOutOfOrder

        # 	tx_pre_id GameCornerOutOfOrderText

        # Jump to .printText
        # .printOutToLunch

        # 	tx_pre_id GameCornerOutToLunchText

        # Jump to .printText
        # .printSomeonesKeys

        # 	tx_pre_id GameCornerSomeonesKeysText

        # .printText

        # Stack operation: push af
        # self.EnableAutoTextBoxDrawing()
        # Stack operation: pop af
        # self.PrintPredefTextID()
        return
        # 

        # LABEL: GameCornerOutOfOrderText:
        # 	text_far _GameCornerOutOfOrderText

        # 	text_end

        # 

        # LABEL: GameCornerOutToLunchText:
        # 	text_far _GameCornerOutToLunchText

        # 	text_end

        # 

        # LABEL: GameCornerSomeonesKeysText:
        # 	text_far _GameCornerSomeonesKeysText

        # 	text_end


