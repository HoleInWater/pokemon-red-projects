class Z80_home_oam:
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
        # ; INPUT:

        # ; a = oam block index (each block is 4 oam entries)

        # ; b = Y coordinate of upper left corner of sprite

        # ; c = X coordinate of upper left corner of sprite

        # ; de = base address of 4 tile number and attribute pairs

        # LABEL: WriteOAMBlock:
        self.H = HIGH(wShadowOAM)
        # 	swap a ; multiply by 16

        self.L = self.A
        # self..writeOneEntry()  #  upper left
        # Stack operation: push bc
        self.A = 8
        # 	add c

        self.C = self.A
        # self..writeOneEntry()  #  upper right
        # Stack operation: pop bc
        self.A = 8
        # 	add b

        self.B = self.A
        # self..writeOneEntry()  #  lower left
        self.A = 8
        # 	add c

        self.C = self.A
        # 	                      ; lower right

        # .writeOneEntry

        # 	ld [hl], b ; Y coordinate

        self.HL = (self.HL + 1) & 0xFF
        # 	ld [hl], c ; X coordinate

        self.HL = (self.HL + 1) & 0xFF
        self.A = [de]  #  tile number
        self.DE = (self.DE + 1) & 0xFF
        # 	ld [hli], a

        self.A = [de]  #  attribute
        self.DE = (self.DE + 1) & 0xFF
        # 	ld [hli], a

        return

