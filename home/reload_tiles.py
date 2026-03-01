class Z80_home_reload_tiles:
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
        # ; reloads text box tile patterns, current map view, and tileset tile patterns

        # LABEL: ReloadMapData:
        # 	ldh a, [hLoadedROMBank]

        # Stack operation: push af
        self.A = [wCurMap]
        # self.SwitchToMapRomBank()
        # self.DisableLCD()
        # self.LoadTextBoxTilePatterns()
        # self.LoadCurrentMapView()
        # self.LoadTilesetTilePatternData()
        # self.EnableLCD()
        # Stack operation: pop af
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        return
        # 

        # ; reloads tileset tile patterns

        # LABEL: ReloadTilesetTilePatterns:
        # 	ldh a, [hLoadedROMBank]

        # Stack operation: push af
        self.A = [wCurMap]
        # self.SwitchToMapRomBank()
        # self.DisableLCD()
        # self.LoadTilesetTilePatternData()
        # self.EnableLCD()
        # Stack operation: pop af
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        return
        # 

        # ; shows the town map and lets the player choose a destination to fly to

        # LABEL: ChooseFlyDestination:
        self.HL = wStatusFlags4
        # 	res BIT_NO_BATTLES, [hl]

        # 	farjp LoadTownMap_Fly

        # 

        # ; causes the text box to close without waiting for a button press after displaying text

        # LABEL: DisableWaitingAfterTextDisplay:
        self.A = 0x01
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        return

