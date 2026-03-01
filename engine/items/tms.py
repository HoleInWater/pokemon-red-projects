class Z80_engine_items_tms:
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
        # ; tests if mon [wCurPartySpecies] can learn move [wMoveNum]

        # LABEL: CanLearnTM
        self.A = [wCurPartySpecies]
        # 	ld [wCurSpecies], a

        # self.GetMonHeader()
        self.HL = wMonHLearnset
        # Stack operation: push hl
        self.A = [wMoveNum]
        self.B = self.A
        self.C = 0x0
        self.HL = TechnicalMachines
        # .findTMloop

        self.A = [hli]
        # Compare A with b
        # Jump to z, .TMfoundLoop
        self.C = (self.C + 1) & 0xFF
        # Jump to .findTMloop
        # .TMfoundLoop

        # Stack operation: pop hl
        self.B = FLAG_TEST
        # 	predef_jump FlagActionPredef

        # 

        # ; converts TM/HM number in [wTempTMHM] into move number

        # ; HMs start at 51

        # LABEL: TMToMove
        self.A = [wTempTMHM]
        self.A = (self.A - 1) & 0xFF
        self.HL = TechnicalMachines
        self.B = 0x0
        self.C = self.A
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # 	ld [wTempTMHM], a

        return
        # 

        # INCLUDE "data/moves/tmhm_moves.asm"


