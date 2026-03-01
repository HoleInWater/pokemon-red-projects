class Z80_home_joypad:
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
        # LABEL: ReadJoypad:
        # ; Poll joypad input.

        # ; Unlike the hardware register, button

        # ; presses are indicated by a set bit.

        # 

        self.A = 1 << 5  #  select direction keys
        self.C = 0
        # 

        # 	ldh [rJOYP], a

        # REPT 6

        # 	ldh a, [rJOYP]

        # ENDR

        # 	cpl

        self.A = self.A & %1111
        # 	swap a

        self.B = self.A
        # 

        self.A = 1 << 4  #  select button keys
        # 	ldh [rJOYP], a

        # REPT 10

        # 	ldh a, [rJOYP]

        # ENDR

        # 	cpl

        self.A = self.A & %1111
        self.A = self.A | self.B
        # 

        # 	ldh [hJoyInput], a

        # 

        self.A = 1 << 4 + 1 << 5  #  deselect keys
        # 	ldh [rJOYP], a

        return
        # 

        # LABEL: Joypad:
        # ; Update the joypad state variables:

        # ; [hJoyReleased]  keys released since last time

        # ; [hJoyPressed]   keys pressed since last time

        # ; [hJoyHeld] currently pressed keys

        # 	homecall _Joypad

        return

