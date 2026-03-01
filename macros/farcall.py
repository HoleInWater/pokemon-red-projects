class Z80_macros_farcall:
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
        # MACRO farcall

        self.B = BANK(\1)
        self.HL = \1
        # self.Bankswitch()
        # ENDM

        # 

        # MACRO callfar

        self.HL = \1
        self.B = BANK(\1)
        # self.Bankswitch()
        # ENDM

        # 

        # MACRO farjp

        self.B = BANK(\1)
        self.HL = \1
        # Jump to Bankswitch
        # ENDM

        # 

        # MACRO jpfar

        self.HL = \1
        self.B = BANK(\1)
        # Jump to Bankswitch
        # ENDM

        # 

        # MACRO homecall

        # 	ldh a, [hLoadedROMBank]

        # Stack operation: push af
        self.A = BANK(\1)
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # self.\1()
        # Stack operation: pop af
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # ENDM

        # 

        # MACRO homecall_sf ; homecall but save flags by popping into bc instead of af

        # 	ldh a, [hLoadedROMBank]

        # Stack operation: push af
        self.A = BANK(\1)
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # self.\1()
        # Stack operation: pop bc
        self.A = self.B
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # ENDM


