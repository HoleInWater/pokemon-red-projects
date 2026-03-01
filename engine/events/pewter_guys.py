class Z80_engine_events_pewter_guys:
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
        # LABEL: PewterGuys
        self.HL = wSimulatedJoypadStatesEnd
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = (self.A - 1) & 0xFF  #  this decrement causes it to overwrite the last byte before $FF in the list
        # 	ld [wSimulatedJoypadStatesIndex], a

        self.D = 0
        self.E = self.A
        self.HL = (self.HL + DE) & 0xFF
        self.D = self.H
        self.E = self.L
        self.HL = PewterGuysCoordsTable
        self.A = [wWhichPewterGuy]
        # 	add a

        self.B = 0
        self.C = self.A
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        self.A = [wYCoord]
        self.B = self.A
        self.A = [wXCoord]
        self.C = self.A
        # .findMatchingCoordsLoop

        self.A = [hli]
        # Compare A with b
        # Jump to nz, .nextEntry1
        self.A = [hli]
        # Compare A with c
        # Jump to nz, .nextEntry2
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # .copyMovementDataLoop

        self.A = [hli]
        # Compare A with $ff
        # 	ret z

        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = (self.A + 1) & 0xFF
        # 	ld [wSimulatedJoypadStatesIndex], a

        # Jump to .copyMovementDataLoop
        # .nextEntry1

        self.HL = (self.HL + 1) & 0xFF
        # .nextEntry2

        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .findMatchingCoordsLoop
        # 

        # LABEL: PewterGuysCoordsTable
        # 	dw PewterMuseumGuyCoords

        # 	dw PewterGymGuyCoords

        # 

        # ; these are the four coordinates of the spaces below, above, to the left and

        # ; to the right of the museum guy, and pointers to different movements for

        # ; the player to make to get positioned before the main movement.

        # LABEL: PewterMuseumGuyCoords
        # 	db 18, 27

        # 	dw .down

        # 	db 16, 27

        # 	dw .up

        # 	db 17, 26

        # 	dw .left

        # 	db 17, 28

        # 	dw .right

        # 

        # .down

        # 	db PAD_UP, PAD_UP, $ff

        # .up

        # 	db PAD_RIGHT, PAD_LEFT, $ff

        # .left

        # 	db PAD_UP, PAD_RIGHT, $ff

        # .right

        # 	db PAD_UP, PAD_LEFT, $ff

        # 

        # ; these are the five coordinates which trigger the gym guy and pointers to

        # ; different movements for the player to make to get positioned before the

        # ; main movement

        # ; $00 is a pause

        # LABEL: PewterGymGuyCoords
        # 	db 16, 34

        # 	dw .one

        # 	db 17, 35

        # 	dw .two

        # 	db 18, 37

        # 	dw .three

        # 	db 19, 37

        # 	dw .four

        # 	db 17, 36

        # 	dw .five

        # 

        # .one

        # 	db PAD_LEFT, PAD_DOWN, PAD_DOWN, PAD_RIGHT, $ff

        # .two

        # 	db PAD_LEFT, PAD_DOWN, PAD_RIGHT, PAD_LEFT, $ff

        # .three

        # 	db PAD_LEFT, PAD_LEFT, PAD_LEFT, $00, $00, $00, $00, $00, $00, $00, $00, $ff

        # .four

        # 	db PAD_LEFT, PAD_LEFT, PAD_UP, PAD_LEFT, $ff

        # .five

        # 	db PAD_LEFT, PAD_DOWN, PAD_LEFT, $00, $00, $00, $00, $00, $00, $00, $00, $ff


