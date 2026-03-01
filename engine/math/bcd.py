class Z80_engine_math_bcd:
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
        # ; divide hMoney by hDivideBCDDivisor

        # ; return output in hDivideBCDQuotient (same as hDivideBCDDivisor)

        # ; used only to halve player money upon losing a fight

        # LABEL: DivideBCDPredef:
        # LABEL: DivideBCDPredef2:
        # LABEL: DivideBCDPredef3:
        # LABEL: DivideBCDPredef4:
        # self.GetPredefRegisters()
        # 

        # LABEL: DivideBCD:
        self.A = 0
        # 	ldh [hDivideBCDBuffer], a

        # 	ldh [hDivideBCDBuffer+1], a

        # 	ldh [hDivideBCDBuffer+2], a

        self.D = 0x1
        # .mulBy10Loop

        # ; multiply the divisor by 10 until the leading digit is nonzero

        # ; to set up the standard long division algorithm

        # 	ldh a, [hDivideBCDDivisor]

        self.A = self.A & $F0
        # Jump to nz, .next
        self.D = (self.D + 1) & 0xFF
        # 	ldh a, [hDivideBCDDivisor]

        # 	swap a

        self.A = self.A & $F0
        self.B = self.A
        # 	ldh a, [hDivideBCDDivisor+1]

        # 	swap a

        # 	ldh [hDivideBCDDivisor+1], a

        self.A = self.A & $F
        self.A = self.A | self.B
        # 	ldh [hDivideBCDDivisor], a

        # 	ldh a, [hDivideBCDDivisor+1]

        self.A = self.A & $F0
        self.B = self.A
        # 	ldh a, [hDivideBCDDivisor+2]

        # 	swap a

        # 	ldh [hDivideBCDDivisor+2], a

        self.A = self.A & $F
        self.A = self.A | self.B
        # 	ldh [hDivideBCDDivisor+1], a

        # 	ldh a, [hDivideBCDDivisor+2]

        self.A = self.A & $F0
        # 	ldh [hDivideBCDDivisor+2], a

        # Jump to .mulBy10Loop
        # 

        # .next

        # Stack operation: push de
        # Stack operation: push de
        # self.DivideBCD_getNextDigit()
        # Stack operation: pop de
        self.A = self.B
        # 	swap a

        self.A = self.A & $F0
        # 	ldh [hDivideBCDBuffer], a

        self.D = (self.D - 1) & 0xFF
        # Jump to z, .next2
        # Stack operation: push de
        # self.DivideBCD_divDivisorBy10()
        # self.DivideBCD_getNextDigit()
        # Stack operation: pop de
        # 	ldh a, [hDivideBCDBuffer]

        self.A = self.A | self.B
        # 	ldh [hDivideBCDBuffer], a

        self.D = (self.D - 1) & 0xFF
        # Jump to z, .next2
        # Stack operation: push de
        # self.DivideBCD_divDivisorBy10()
        # self.DivideBCD_getNextDigit()
        # Stack operation: pop de
        self.A = self.B
        # 	swap a

        self.A = self.A & $F0
        # 	ldh [hDivideBCDBuffer+1], a

        self.D = (self.D - 1) & 0xFF
        # Jump to z, .next2
        # Stack operation: push de
        # self.DivideBCD_divDivisorBy10()
        # self.DivideBCD_getNextDigit()
        # Stack operation: pop de
        # 	ldh a, [hDivideBCDBuffer+1]

        self.A = self.A | self.B
        # 	ldh [hDivideBCDBuffer+1], a

        self.D = (self.D - 1) & 0xFF
        # Jump to z, .next2
        # Stack operation: push de
        # self.DivideBCD_divDivisorBy10()
        # self.DivideBCD_getNextDigit()
        # Stack operation: pop de
        self.A = self.B
        # 	swap a

        self.A = self.A & $F0
        # 	ldh [hDivideBCDBuffer+2], a

        self.D = (self.D - 1) & 0xFF
        # Jump to z, .next2
        # Stack operation: push de
        # self.DivideBCD_divDivisorBy10()
        # self.DivideBCD_getNextDigit()
        # Stack operation: pop de
        # 	ldh a, [hDivideBCDBuffer+2]

        self.A = self.A | self.B
        # 	ldh [hDivideBCDBuffer+2], a

        # .next2

        # 	ldh a, [hDivideBCDBuffer]

        # 	ldh [hDivideBCDQuotient], a ; the same memory location as hDivideBCDDivisor

        # 	ldh a, [hDivideBCDBuffer+1]

        # 	ldh [hDivideBCDQuotient+1], a

        # 	ldh a, [hDivideBCDBuffer+2]

        # 	ldh [hDivideBCDQuotient+2], a

        # Stack operation: pop de
        self.A = 0x6
        self.A = (self.A - self.D) & 0xFF
        self.A = self.A & self.A
        # 	ret z

        # .divResultBy10loop

        # Stack operation: push af
        # self.DivideBCD_divDivisorBy10()
        # Stack operation: pop af
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .divResultBy10loop
        return
        # 

        # LABEL: DivideBCD_divDivisorBy10
        # 	ldh a, [hDivideBCDDivisor+2]

        # 	swap a

        self.A = self.A & $F
        self.B = self.A
        # 	ldh a, [hDivideBCDDivisor+1]

        # 	swap a

        # 	ldh [hDivideBCDDivisor+1], a

        self.A = self.A & $F0
        self.A = self.A | self.B
        # 	ldh [hDivideBCDDivisor+2], a

        # 	ldh a, [hDivideBCDDivisor+1]

        self.A = self.A & $F
        self.B = self.A
        # 	ldh a, [hDivideBCDDivisor]

        # 	swap a

        # 	ldh [hDivideBCDDivisor], a

        self.A = self.A & $F0
        self.A = self.A | self.B
        # 	ldh [hDivideBCDDivisor+1], a

        # 	ldh a, [hDivideBCDDivisor]

        self.A = self.A & $F
        # 	ldh [hDivideBCDDivisor], a

        return
        # 

        # LABEL: DivideBCD_getNextDigit
        self.BC = 0x3
        # .loop

        self.DE = hMoney  #  the dividend
        self.HL = hDivideBCDDivisor
        # Stack operation: push bc
        # self.StringCmp()
        # Stack operation: pop bc
        # 	ret c

        self.B = (self.B + 1) & 0xFF
        self.DE = hMoney + 2  #  since SubBCD works starting from the least significant digit
        self.HL = hDivideBCDDivisor + 2
        # Stack operation: push bc
        # self.SubBCD()
        # Stack operation: pop bc
        # Jump to .loop
        # 

        # 

        # LABEL: AddBCDPredef:
        # self.GetPredefRegisters()
        # 

        # LABEL: AddBCD:
        self.A = self.A & self.A
        self.B = self.C
        # .add

        self.A = [de]
        # 	adc [hl]

        # 	daa

        # 	ld [de], a

        self.DE = (self.DE - 1) & 0xFF
        self.HL = (self.HL - 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .add
        # Jump to nc, .done
        self.A = 0x99
        self.DE = (self.DE + 1) & 0xFF
        # .fill

        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .fill
        # .done

        return
        # 

        # 

        # LABEL: SubBCDPredef:
        # self.GetPredefRegisters()
        # 

        # LABEL: SubBCD:
        self.A = self.A & self.A
        self.B = self.C
        # .sub

        self.A = [de]
        # 	sbc [hl]

        # 	daa

        # 	ld [de], a

        self.DE = (self.DE - 1) & 0xFF
        self.HL = (self.HL - 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .sub
        # Jump to nc, .done
        self.A = 0x00
        self.DE = (self.DE + 1) & 0xFF
        # .fill

        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .fill
        # 	scf

        # .done

        return

