class Z80_engine_battle_print_type:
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
        # ; [wCurSpecies] = pokemon ID

        # ; hl = dest addr

        # LABEL: PrintMonType
        # self.GetPredefRegisters()
        # Stack operation: push hl
        # self.GetMonHeader()
        # Stack operation: pop hl
        # Stack operation: push hl
        self.A = [wMonHType1]
        # self.PrintType()
        self.A = [wMonHType1]
        self.B = self.A
        self.A = [wMonHType2]
        # Compare A with b
        # Stack operation: pop hl
        # Jump to z, EraseType2Text
        self.BC = SCREEN_WIDTH * 2
        self.HL = (self.HL + BC) & 0xFF
        # 

        # ; a = type

        # ; hl = dest addr

        # LABEL: PrintType
        # Stack operation: push hl
        # Jump to PrintType_
        # 

        # ; erase "TYPE2/" if the mon only has 1 type

        # LABEL: EraseType2Text
        self.A = " "
        self.BC = 0x13
        self.HL = (self.HL + BC) & 0xFF
        self.BC = 0x6
        # Jump to FillMemory
        # 

        # LABEL: PrintMoveType
        # self.GetPredefRegisters()
        # Stack operation: push hl
        self.A = [wPlayerMoveType]
        # ; fall through

        # 

        # LABEL: PrintType_
        # 	add a

        self.HL = TypeNames
        self.E = self.A
        self.D = 0x0
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]
        self.E = self.A
        self.D = [hl]
        # Stack operation: pop hl
        # Jump to PlaceString
        # 

        # INCLUDE "data/types/names.asm"


