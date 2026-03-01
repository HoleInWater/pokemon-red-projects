class Z80_engine_events_hidden_objects_museum_fossils:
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
        # LABEL: AerodactylFossil
        self.A = FOSSIL_AERODACTYL
        # 	ld [wCurPartySpecies], a

        # self.DisplayMonFrontSpriteInBox()
        # self.EnableAutoTextBoxDrawing()
        # 	tx_pre AerodactylFossilText

        return
        # 

        # LABEL: AerodactylFossilText:
        # 	text_far _AerodactylFossilText

        # 	text_end

        # 

        # LABEL: KabutopsFossil
        self.A = FOSSIL_KABUTOPS
        # 	ld [wCurPartySpecies], a

        # self.DisplayMonFrontSpriteInBox()
        # self.EnableAutoTextBoxDrawing()
        # 	tx_pre KabutopsFossilText

        return
        # 

        # LABEL: KabutopsFossilText:
        # 	text_far _KabutopsFossilText

        # 	text_end

        # 

        # LABEL: DisplayMonFrontSpriteInBox
        # ; Displays a pokemon's front sprite in a pop-up window.

        self.A = 1
        # 	ldh [hAutoBGTransferEnabled], a

        # self.Delay3()
        self.A = 0
        # 	ldh [hWY], a

        # self.SaveScreenTilesToBuffer1()
        self.A = MON_SPRITE_POPUP
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        # self.UpdateSprites()
        self.A = [wCurPartySpecies]
        # 	ld [wCurSpecies], a

        # self.GetMonHeader()
        self.DE = vChars1 tile $31
        # self.LoadMonFrontSprite()
        self.A = 0x80
        # 	ldh [hStartTileID], a

        # 	hlcoord 10, 11

        # 	predef AnimateSendingOutMon

        # self.WaitForTextScrollButtonPress()
        # self.LoadScreenTilesFromBuffer1()
        # self.Delay3()
        self.A = 0x90
        # 	ldh [hWY], a

        return

