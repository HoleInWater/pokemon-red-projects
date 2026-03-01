class Z80_engine_math_multiply_divide:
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
        # LABEL: _Multiply:
        self.A = 0x8
        self.B = self.A
        self.A = 0
        # 	ldh [hProduct], a

        # 	ldh [hMultiplyBuffer], a

        # 	ldh [hMultiplyBuffer+1], a

        # 	ldh [hMultiplyBuffer+2], a

        # 	ldh [hMultiplyBuffer+3], a

        # .loop

        # 	ldh a, [hMultiplier]

        # 	srl a

        # 	ldh [hMultiplier], a ; (aliases: hDivisor, hMultiplier, hPowerOf10)

        # Jump to nc, .smallMultiplier
        # 	ldh a, [hMultiplyBuffer+3]

        self.C = self.A
        # 	ldh a, [hMultiplicand+2]

        # 	add c

        # 	ldh [hMultiplyBuffer+3], a

        # 	ldh a, [hMultiplyBuffer+2]

        self.C = self.A
        # 	ldh a, [hMultiplicand+1]

        # 	adc c

        # 	ldh [hMultiplyBuffer+2], a

        # 	ldh a, [hMultiplyBuffer+1]

        self.C = self.A
        # 	ldh a, [hMultiplicand] ; (aliases: hMultiplicand)

        # 	adc c

        # 	ldh [hMultiplyBuffer+1], a

        # 	ldh a, [hMultiplyBuffer]

        self.C = self.A
        # 	ldh a, [hProduct] ; (aliases: hProduct, hPastLeadingZeros, hQuotient)

        # 	adc c

        # 	ldh [hMultiplyBuffer], a

        # .smallMultiplier

        self.B = (self.B - 1) & 0xFF
        # Jump to z, .done
        # 	ldh a, [hMultiplicand+2]

        # 	sla a

        # 	ldh [hMultiplicand+2], a

        # 	ldh a, [hMultiplicand+1]

        # 	rl a

        # 	ldh [hMultiplicand+1], a

        # 	ldh a, [hMultiplicand]

        # 	rl a

        # 	ldh [hMultiplicand], a

        # 	ldh a, [hProduct]

        # 	rl a

        # 	ldh [hProduct], a

        # Jump to .loop
        # .done

        # 	ldh a, [hMultiplyBuffer+3]

        # 	ldh [hProduct+3], a

        # 	ldh a, [hMultiplyBuffer+2]

        # 	ldh [hProduct+2], a

        # 	ldh a, [hMultiplyBuffer+1]

        # 	ldh [hProduct+1], a

        # 	ldh a, [hMultiplyBuffer]

        # 	ldh [hProduct], a

        return
        # 

        # LABEL: _Divide:
        self.A = 0
        # 	ldh [hDivideBuffer], a

        # 	ldh [hDivideBuffer+1], a

        # 	ldh [hDivideBuffer+2], a

        # 	ldh [hDivideBuffer+3], a

        # 	ldh [hDivideBuffer+4], a

        self.A = 0x9
        self.E = self.A
        # .loop

        # 	ldh a, [hDivideBuffer]

        self.C = self.A
        # 	ldh a, [hDividend+1] ; (aliases: hMultiplicand)

        self.A = (self.A - self.C) & 0xFF
        self.D = self.A
        # 	ldh a, [hDivisor] ; (aliases: hDivisor, hMultiplier, hPowerOf10)

        self.C = self.A
        # 	ldh a, [hDividend] ; (aliases: hProduct, hPastLeadingZeros, hQuotient)

        # 	sbc c

        # Jump to c, .next
        # 	ldh [hDividend], a ; (aliases: hProduct, hPastLeadingZeros, hQuotient)

        self.A = self.D
        # 	ldh [hDividend+1], a ; (aliases: hMultiplicand)

        # 	ldh a, [hDivideBuffer+4]

        self.A = (self.A + 1) & 0xFF
        # 	ldh [hDivideBuffer+4], a

        # Jump to .loop
        # .next

        self.A = self.B
        # Compare A with $1
        # Jump to z, .done
        # 	ldh a, [hDivideBuffer+4]

        # 	sla a

        # 	ldh [hDivideBuffer+4], a

        # 	ldh a, [hDivideBuffer+3]

        # 	rl a

        # 	ldh [hDivideBuffer+3], a

        # 	ldh a, [hDivideBuffer+2]

        # 	rl a

        # 	ldh [hDivideBuffer+2], a

        # 	ldh a, [hDivideBuffer+1]

        # 	rl a

        # 	ldh [hDivideBuffer+1], a

        self.E = (self.E - 1) & 0xFF
        # Jump to nz, .next2
        self.A = 0x8
        self.E = self.A
        # 	ldh a, [hDivideBuffer]

        # 	ldh [hDivisor], a ; (aliases: hDivisor, hMultiplier, hPowerOf10)

        self.A = 0
        # 	ldh [hDivideBuffer], a

        # 	ldh a, [hDividend+1] ; (aliases: hMultiplicand)

        # 	ldh [hDividend], a ; (aliases: hProduct, hPastLeadingZeros, hQuotient)

        # 	ldh a, [hDividend+2]

        # 	ldh [hDividend+1], a ; (aliases: hMultiplicand)

        # 	ldh a, [hDividend+3]

        # 	ldh [hDividend+2], a

        # .next2

        self.A = self.E
        # Compare A with $1
        # Jump to nz, .okay
        self.B = (self.B - 1) & 0xFF
        # .okay

        # 	ldh a, [hDivisor] ; (aliases: hDivisor, hMultiplier, hPowerOf10)

        # 	srl a

        # 	ldh [hDivisor], a ; (aliases: hDivisor, hMultiplier, hPowerOf10)

        # 	ldh a, [hDivideBuffer]

        # 	rr a

        # 	ldh [hDivideBuffer], a

        # Jump to .loop
        # .done

        # 	ldh a, [hDividend+1] ; (aliases: hMultiplicand)

        # 	ldh [hRemainder], a ; (aliases: hDivisor, hMultiplier, hPowerOf10)

        # 	ldh a, [hDivideBuffer+4]

        # 	ldh [hQuotient+3], a

        # 	ldh a, [hDivideBuffer+3]

        # 	ldh [hQuotient+2], a

        # 	ldh a, [hDivideBuffer+2]

        # 	ldh [hQuotient+1], a ; (aliases: hMultiplicand)

        # 	ldh a, [hDivideBuffer+1]

        # 	ldh [hDividend], a ; (aliases: hProduct, hPastLeadingZeros, hQuotient)

        return

