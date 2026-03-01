class Z80_home_hidden_objects:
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
        # LABEL: UpdateCinnabarGymGateTileBlocks:
        # 	farjp UpdateCinnabarGymGateTileBlocks_

        # 

        # LABEL: CheckForHiddenObjectOrBookshelfOrCardKeyDoor:
        # 	ldh a, [hLoadedROMBank]

        # Stack operation: push af
        # 	ldh a, [hJoyHeld]

        # 	bit B_PAD_A, a

        # Jump to z, .nothingFound
        # ; A button is pressed

        self.A = BANK(CheckForHiddenObject)
        # 	ld [rROMB], a

        # 	ldh [hLoadedROMBank], a

        # self.CheckForHiddenObject()
        # 	ldh a, [hDidntFindAnyHiddenObject]

        self.A = self.A & self.A
        # Jump to nz, .hiddenObjectNotFound
        self.A = [wHiddenObjectFunctionRomBank]
        # 	ld [rROMB], a

        # 	ldh [hLoadedROMBank], a

        self.DE = .returnAddress
        # Stack operation: push de
        # Jump to hl
        # .returnAddress

        self.A = 0
        # Jump to .done
        # .hiddenObjectNotFound

        # 	farcall PrintBookshelfText

        # 	ldh a, [hInteractedWithBookshelf]

        self.A = self.A & self.A
        # Jump to z, .done
        # .nothingFound

        self.A = 0xff
        # .done

        # 	ldh [hItemAlreadyFound], a

        # Stack operation: pop af
        # 	ld [rROMB], a

        # 	ldh [hLoadedROMBank], a

        return

