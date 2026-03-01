class Z80_home_print_bcd:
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
        # ; function to print a BCD (Binary-coded decimal) number

        # ; de = address of BCD number

        # ; hl = destination address

        # ; c = flags and length

        # ; bit 7: if set, do not print leading zeroes

        # ;        if unset, print leading zeroes

        # ; bit 6: if set, left-align the string (do not pad empty digits with spaces)

        # ;        if unset, right-align the string

        # ; bit 5: if set, print currency symbol at the beginning of the string

        # ;        if unset, do not print the currency symbol

        # ; bits 0-4: length of BCD number in bytes

        # ; Note that bits 5 and 7 are modified during execution. The above reflects

        # ; their meaning at the beginning of the functions's execution.

        # LABEL: PrintBCDNumber:
        self.B = self.C  #  save flags in b
        # 	res BIT_LEADING_ZEROES, c

        # 	res BIT_LEFT_ALIGN, c

        # 	res BIT_MONEY_SIGN, c ; c now holds the length

        # 	bit BIT_MONEY_SIGN, b

        # Jump to z, .loop
        # 	bit BIT_LEADING_ZEROES, b

        # Jump to nz, .loop
        # 	ld [hl], "¥"

        self.HL = (self.HL + 1) & 0xFF
        # .loop

        self.A = [de]
        # 	swap a

        # self.PrintBCDDigit()  #  print upper digit
        self.A = [de]
        # self.PrintBCDDigit()  #  print lower digit
        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        # 	bit BIT_LEADING_ZEROES, b

        # Jump to z, .done  #  if so, we are done
        # .numberEqualsZero ; if every digit of the BCD number is zero

        # 	bit BIT_LEFT_ALIGN, b

        # Jump to nz, .skipRightAlignmentAdjustment
        self.HL = (self.HL - 1) & 0xFF  #  if the string is right-aligned, it needs to be moved back one space
        # .skipRightAlignmentAdjustment

        # 	bit BIT_MONEY_SIGN, b

        # Jump to z, .skipCurrencySymbol
        # 	ld [hl], "¥"

        self.HL = (self.HL + 1) & 0xFF
        # .skipCurrencySymbol

        # 	ld [hl], "0"

        # self.PrintLetterDelay()
        self.HL = (self.HL + 1) & 0xFF
        # .done

        return
        # 

        # LABEL: PrintBCDDigit:
        self.A = self.A & $F
        self.A = self.A & self.A
        # Jump to z, .zeroDigit
        # .nonzeroDigit

        # 	bit BIT_LEADING_ZEROES, b

        # Jump to z, .outputDigit
        # ; if bit 7 is set, then no numbers have been printed yet

        # 	bit BIT_MONEY_SIGN, b

        # Jump to z, .skipCurrencySymbol
        # 	ld [hl], "¥"

        self.HL = (self.HL + 1) & 0xFF
        # 	res BIT_MONEY_SIGN, b

        # .skipCurrencySymbol

        # 	res BIT_LEADING_ZEROES, b

        # .outputDigit

        # 	add "0"

        # 	ld [hli], a

        # Jump to PrintLetterDelay
        # .zeroDigit

        # 	bit BIT_LEADING_ZEROES, b

        # Jump to z, .outputDigit  #  if so, print a zero digit
        # 	bit BIT_LEFT_ALIGN, b

        # 	ret nz

        self.HL = (self.HL + 1) & 0xFF  #  if right-aligned, "print" a space by advancing the pointer
        return

