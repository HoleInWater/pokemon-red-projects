class Z80_engine_joypad:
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
        # LABEL: _Joypad:
        # ; hJoyReleased: (hJoyLast ^ hJoyInput) & hJoyLast

        # ; hJoyPressed:  (hJoyLast ^ hJoyInput) & hJoyInput

        # 

        # 	ldh a, [hJoyInput]

        # Compare A with PAD_BUTTONS  #  soft reset
        # Jump to z, TrySoftReset
        # 

        self.B = self.A
        # 	ldh a, [hJoyLast]

        self.E = self.A
        # 	xor b

        self.D = self.A
        self.A = self.A & self.E
        # 	ldh [hJoyReleased], a

        self.A = self.D
        self.A = self.A & self.B
        # 	ldh [hJoyPressed], a

        self.A = self.B
        # 	ldh [hJoyLast], a

        # 

        self.A = [wStatusFlags5]
        # 	bit BIT_DISABLE_JOYPAD, a

        # Jump to nz, DiscardButtonPresses
        # 

        # 	ldh a, [hJoyLast]

        # 	ldh [hJoyHeld], a

        # 

        self.A = [wJoyIgnore]
        self.A = self.A & self.A
        # 	ret z

        # 

        # 	cpl

        self.B = self.A
        # 	ldh a, [hJoyHeld]

        self.A = self.A & self.B
        # 	ldh [hJoyHeld], a

        # 	ldh a, [hJoyPressed]

        self.A = self.A & self.B
        # 	ldh [hJoyPressed], a

        return
        # 

        # LABEL: DiscardButtonPresses
        self.A = 0
        # 	ldh [hJoyHeld], a

        # 	ldh [hJoyPressed], a

        # 	ldh [hJoyReleased], a

        return
        # 

        # LABEL: TrySoftReset
        # self.DelayFrame()
        # 

        # 	; deselect (redundant)

        self.A = 0x30
        # 	ldh [rJOYP], a

        # 

        self.HL = hSoftReset
        # 	dec [hl]

        # Jump to z, SoftReset
        # 

        # Jump to Joypad

