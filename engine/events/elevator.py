class Z80_engine_events_elevator:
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
        # LABEL: DisplayElevatorFloorMenu
        self.HL = WhichFloorText
        # self.PrintText()
        self.HL = wItemList
        self.A = self.L
        # 	ld [wListPointer], a

        self.A = self.H
        # 	ld [wListPointer + 1], a

        self.A = [wListScrollOffset]
        # Stack operation: push af
        self.A = 0
        # 	ld [wCurrentMenuItem], a

        # 	ld [wListScrollOffset], a

        # 	ld [wPrintItemPrices], a

        self.A = SPECIALLISTMENU
        # 	ld [wListMenuID], a

        # self.DisplayListMenuID()
        # Stack operation: pop bc
        self.A = self.B
        # 	ld [wListScrollOffset], a

        # 	ret c

        self.HL = wCurrentMapScriptFlags
        # 	set BIT_CUR_MAP_USED_ELEVATOR, [hl]

        self.HL = wElevatorWarpMaps
        self.A = [wWhichPokemon]
        # 	add a

        self.D = 0
        self.E = self.A
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]
        self.B = self.A
        self.A = [hl]
        self.C = self.A
        self.HL = wWarpEntries
        # self..UpdateWarp()
        # 

        # .UpdateWarp

        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.A = self.B
        # 	ld [hli], a ; destination warp ID

        self.A = self.C
        # 	ld [hli], a ; destination map ID

        return
        # 

        # LABEL: WhichFloorText
        # 	text_far _WhichFloorText

        # 	text_end


