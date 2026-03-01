class Z80_engine_events_cinnabar_lab:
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
        # LABEL: GiveFossilToCinnabarLab:
        self.HL = wStatusFlags5
        # 	set BIT_NO_TEXT_DELAY, [hl]

        self.A = 0
        # 	ld [wCurrentMenuItem], a

        self.A = PAD_A | PAD_B
        # 	ld [wMenuWatchedKeys], a

        self.A = [wFilteredBagItemsCount]
        self.A = (self.A - 1) & 0xFF
        # 	ld [wMaxMenuItem], a

        self.A = 2
        # 	ld [wTopMenuItemY], a

        self.A = 1
        # 	ld [wTopMenuItemX], a

        self.A = [wFilteredBagItemsCount]
        self.A = (self.A - 1) & 0xFF
        self.BC = 2
        self.HL = 3
        # self.AddNTimes()
        self.L = (self.L - 1) & 0xFF
        self.B = self.L
        self.C = 0xd
        # 	hlcoord 0, 0

        # self.TextBoxBorder()
        # self.UpdateSprites()
        # self.PrintFossilsInBag()
        self.HL = wStatusFlags5
        # 	res BIT_NO_TEXT_DELAY, [hl]

        # self.HandleMenuInput()
        # 	bit B_PAD_B, a

        # Jump to nz, .cancelledGivingFossil
        self.HL = wFilteredBagItems
        self.A = [wCurrentMenuItem]
        self.D = 0
        self.E = self.A
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hl]
        # 	ldh [hItemToRemoveID], a

        # Compare A with DOME_FOSSIL
        # Jump to z, .choseDomeFossil
        # Compare A with HELIX_FOSSIL
        # Jump to z, .choseHelixFossil
        self.B = AERODACTYL
        # Jump to .fossilSelected
        # .choseHelixFossil

        self.B = OMANYTE
        # Jump to .fossilSelected
        # .choseDomeFossil

        self.B = KABUTO
        # .fossilSelected

        # 	ld [wFossilItem], a

        self.A = self.B
        # 	ld [wFossilMon], a

        # self.LoadFossilItemAndMonName()
        self.HL = .ScientistSeesFossilText
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .cancelledGivingFossil
        self.HL = .ScientistTakesFossilText
        # self.PrintText()
        self.A = [wFossilItem]
        # 	ldh [hItemToRemoveID], a

        # 	farcall RemoveItemByID

        self.HL = .GoForAWalkText
        # self.PrintText()
        # 	SetEvents EVENT_GAVE_FOSSIL_TO_LAB, EVENT_LAB_STILL_REVIVING_FOSSIL

        return
        # .cancelledGivingFossil

        self.HL = .ComeAgainText
        # self.PrintText()
        return
        # 

        # LABEL: .ScientistSeesFossilText
        # 	text_far _CinnabarLabFossilRoomScientist1SeesFossilText

        # 	text_end

        # 

        # LABEL: .ScientistTakesFossilText
        # 	text_far _CinnabarLabFossilRoomScientist1TakesFossilText

        # 	text_end

        # 

        # LABEL: .GoForAWalkText
        # 	text_far _CinnabarLabFossilRoomScientist1GoForAWalkText2

        # 	text_end

        # 

        # LABEL: .ComeAgainText
        # 	text_far _CinnabarLabFossilRoomScientist1ComeAgainText

        # 	text_end

        # 

        # LABEL: PrintFossilsInBag
        # ; Prints each fossil in the player's bag on a separate line in the menu.

        self.HL = wFilteredBagItems
        self.A = 0
        # 	ldh [hItemCounter], a

        # .loop

        self.A = [hli]
        # Compare A with $ff
        # 	ret z

        # Stack operation: push hl
        # 	ld [wNamedObjectIndex], a

        # self.GetItemName()
        # 	hlcoord 2, 2

        # 	ldh a, [hItemCounter]

        self.BC = SCREEN_WIDTH * 2
        # self.AddNTimes()
        self.DE = wNameBuffer
        # self.PlaceString()
        self.HL = hItemCounter
        # 	inc [hl]

        # Stack operation: pop hl
        # Jump to .loop
        # 

        # ; loads the names of the fossil item and the resulting mon

        # LABEL: LoadFossilItemAndMonName:
        self.A = [wFossilMon]
        # 	ld [wNamedObjectIndex], a

        # self.GetMonName()
        # self.CopyToStringBuffer()
        self.A = [wFossilItem]
        # 	ld [wNamedObjectIndex], a

        # self.GetItemName()
        return

