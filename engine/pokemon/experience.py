class Z80_engine_pokemon_experience:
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
        # ; calculates the level a mon should be based on its current exp

        # LABEL: CalcLevelFromExperience:
        self.A = [wLoadedMonSpecies]
        # 	ld [wCurSpecies], a

        # self.GetMonHeader()
        self.D = 0x1  #  init level to 1
        # .loop

        self.D = (self.D + 1) & 0xFF  #  increment level
        # self.CalcExperience()
        # Stack operation: push hl
        self.HL = wLoadedMonExp + 2  #  current exp
        # ; compare exp needed for level d with current exp

        # 	ldh a, [hExperience + 2]

        self.C = self.A
        self.A = [hld]
        self.A = (self.A - self.C) & 0xFF
        # 	ldh a, [hExperience + 1]

        self.C = self.A
        self.A = [hld]
        # 	sbc c

        # 	ldh a, [hExperience]

        self.C = self.A
        self.A = [hl]
        # 	sbc c

        # Stack operation: pop hl
        # Jump to nc, .loop  #  if exp needed for level d is not greater than exp, try the next level
        self.D = (self.D - 1) & 0xFF  #  since the exp was too high on the last loop iteration, go back to the previous value and return
        return
        # 

        # ; calculates the amount of experience needed for level d

        # LABEL: CalcExperience:
        self.A = [wMonHGrowthRate]
        # 	add a

        # 	add a

        self.C = self.A
        self.B = 0
        self.HL = GrowthRateTable
        self.HL = (self.HL + BC) & 0xFF
        # self.CalcDSquared()
        self.A = self.D
        # 	ldh [hMultiplier], a

        # self.Multiply()
        self.A = [hl]
        self.A = self.A & $F0
        # 	swap a

        # 	ldh [hMultiplier], a

        # self.Multiply()
        self.A = [hli]
        self.A = self.A & $F
        # 	ldh [hDivisor], a

        self.B = 0x4
        # self.Divide()
        # 	ldh a, [hQuotient + 1]

        # Stack operation: push af
        # 	ldh a, [hQuotient + 2]

        # Stack operation: push af
        # 	ldh a, [hQuotient + 3]

        # Stack operation: push af
        # self.CalcDSquared()
        self.A = [hl]
        self.A = self.A & $7F
        # 	ldh [hMultiplier], a

        # self.Multiply()
        # 	ldh a, [hProduct + 1]

        # Stack operation: push af
        # 	ldh a, [hProduct + 2]

        # Stack operation: push af
        # 	ldh a, [hProduct + 3]

        # Stack operation: push af
        self.A = [hli]
        # Stack operation: push af
        self.A = 0
        # 	ldh [hMultiplicand], a

        # 	ldh [hMultiplicand + 1], a

        self.A = self.D
        # 	ldh [hMultiplicand + 2], a

        self.A = [hli]
        # 	ldh [hMultiplier], a

        # self.Multiply()
        self.B = [hl]
        # 	ldh a, [hProduct + 3]

        self.A = (self.A - self.B) & 0xFF
        # 	ldh [hProduct + 3], a

        self.B = 0x0
        # 	ldh a, [hProduct + 2]

        # 	sbc b

        # 	ldh [hProduct + 2], a

        # 	ldh a, [hProduct + 1]

        # 	sbc b

        # 	ldh [hProduct + 1], a

        # ; The difference of the linear term and the constant term consists of 3 bytes

        # ; starting at hProduct + 1. Below, hExperience (an alias of that address) will

        # ; be used instead for the further work of adding or subtracting the squared

        # ; term and adding the cubed term.

        # Stack operation: pop af
        self.A = self.A & $80
        # Jump to nz, .subtractSquaredTerm  #  check sign
        # Stack operation: pop bc
        # 	ldh a, [hExperience + 2]

        # 	add b

        # 	ldh [hExperience + 2], a

        # Stack operation: pop bc
        # 	ldh a, [hExperience + 1]

        # 	adc b

        # 	ldh [hExperience + 1], a

        # Stack operation: pop bc
        # 	ldh a, [hExperience]

        # 	adc b

        # 	ldh [hExperience], a

        # Jump to .addCubedTerm
        # .subtractSquaredTerm

        # Stack operation: pop bc
        # 	ldh a, [hExperience + 2]

        self.A = (self.A - self.B) & 0xFF
        # 	ldh [hExperience + 2], a

        # Stack operation: pop bc
        # 	ldh a, [hExperience + 1]

        # 	sbc b

        # 	ldh [hExperience + 1], a

        # Stack operation: pop bc
        # 	ldh a, [hExperience]

        # 	sbc b

        # 	ldh [hExperience], a

        # .addCubedTerm

        # Stack operation: pop bc
        # 	ldh a, [hExperience + 2]

        # 	add b

        # 	ldh [hExperience + 2], a

        # Stack operation: pop bc
        # 	ldh a, [hExperience + 1]

        # 	adc b

        # 	ldh [hExperience + 1], a

        # Stack operation: pop bc
        # 	ldh a, [hExperience]

        # 	adc b

        # 	ldh [hExperience], a

        return
        # 

        # ; calculates d*d

        # LABEL: CalcDSquared
        self.A = 0
        # 	ldh [hMultiplicand], a

        # 	ldh [hMultiplicand + 1], a

        self.A = self.D
        # 	ldh [hMultiplicand + 2], a

        # 	ldh [hMultiplier], a

        # Jump to Multiply
        # 

        # INCLUDE "data/growth_rates.asm"


