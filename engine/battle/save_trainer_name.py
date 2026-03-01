class Z80_engine_battle_save_trainer_name:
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
        # LABEL: SaveTrainerName:
        self.HL = TrainerNamePointers
        self.A = [wTrainerClass]
        self.A = (self.A - 1) & 0xFF
        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        self.DE = wNameBuffer
        # .CopyCharacter

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # Compare A with "@"
        # Jump to nz, .CopyCharacter
        return
        # 

        # INCLUDE "data/trainers/name_pointers.asm"


