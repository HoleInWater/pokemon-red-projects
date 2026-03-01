class Z80_home_predef:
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
        # LABEL: Predef:
        # ; Call predefined function a.

        # ; To preserve other registers, have the

        # ; destination call GetPredefRegisters.

        # 

        # 	; Save the predef id for GetPredefPointer.

        # 	ld [wPredefID], a

        # 

        # 	; A hack for LoadDestinationWarpPosition.

        # 	; See LoadTilesetHeader (predef $19).

        # 	ldh a, [hLoadedROMBank]

        # 	ld [wPredefParentBank], a

        # 

        # Stack operation: push af
        self.A = BANK(GetPredefPointer)
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # 

        # self.GetPredefPointer()
        # 

        self.A = [wPredefBank]
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # 

        self.DE = .done
        # Stack operation: push de
        # Jump to hl
        # .done

        # 

        # Stack operation: pop af
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        return
        # 

        # LABEL: GetPredefRegisters:
        # ; Restore the contents of register pairs

        # ; when GetPredefPointer was called.

        self.A = [wPredefHL]
        self.H = self.A
        self.A = [wPredefHL + 1]
        self.L = self.A
        self.A = [wPredefDE]
        self.D = self.A
        self.A = [wPredefDE + 1]
        self.E = self.A
        self.A = [wPredefBC]
        self.B = self.A
        self.A = [wPredefBC + 1]
        self.C = self.A
        return

