class Z80_home_print_num:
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
        # LABEL: PrintNumber:
        # ; Print the c-digit, b-byte value at de.

        # ; Allows 2 to 7 digits. For 1-digit numbers, add

        # ; the value to char "0" instead of calling PrintNumber.

        # ; Flags LEADING_ZEROES and LEFT_ALIGN can be given

        # ; in bits 7 and 6 of b respectively.

        # Stack operation: push bc
        self.A = 0
        # 	ldh [hPastLeadingZeros], a

        # 	ldh [hNumToPrint], a

        # 	ldh [hNumToPrint + 1], a

        self.A = self.B
        self.A = self.A & $F
        # Compare A with 1
        # Jump to z, .byte
        # Compare A with 2
        # Jump to z, .word
        # .long

        self.A = [de]
        # 	ldh [hNumToPrint], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        # 	ldh [hNumToPrint + 1], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        # 	ldh [hNumToPrint + 2], a

        # Jump to .start
        # 

        # .word

        self.A = [de]
        # 	ldh [hNumToPrint + 1], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        # 	ldh [hNumToPrint + 2], a

        # Jump to .start
        # 

        # .byte

        self.A = [de]
        # 	ldh [hNumToPrint + 2], a

        # 

        # .start

        # Stack operation: push de
        # 

        self.D = self.B
        self.A = self.C
        self.B = self.A
        self.A = 0
        self.C = self.A
        self.A = self.B
        # 

        # Compare A with 2
        # Jump to z, .tens
        # Compare A with 3
        # Jump to z, .hundreds
        # Compare A with 4
        # Jump to z, .thousands
        # Compare A with 5
        # Jump to z, .ten_thousands
        # Compare A with 6
        # Jump to z, .hundred_thousands
        # 

        # MACRO print_digit

        # 

        # 	IF (\1) / $10000

        self.A = \1 / $10000 % $100
        # 	ELSE

        self.A = 0
        # 	ENDC

        # 	ldh [hPowerOf10 + 0], a

        # 

        # 	IF (\1) / $100

        self.A = \1 / $100   % $100
        # 	ELSE

        self.A = 0
        # 	ENDC

        # 	ldh [hPowerOf10 + 1], a

        # 

        self.A = \1 / $1     % $100
        # 	ldh [hPowerOf10 + 2], a

        # 

        # self..PrintDigit()
        # self..NextDigit()
        # ENDM

        # 

        # .millions          print_digit 1000000

        # .hundred_thousands print_digit 100000

        # .ten_thousands     print_digit 10000

        # .thousands         print_digit 1000

        # .hundreds          print_digit 100

        # 

        # .tens

        self.C = 0
        # 	ldh a, [hNumToPrint + 2]

        # .mod

        # Compare A with 10
        # Jump to c, .ok
        self.A = (self.A - 10) & 0xFF
        self.C = (self.C + 1) & 0xFF
        # Jump to .mod
        # .ok

        # 

        self.B = self.A
        # 	ldh a, [hPastLeadingZeros]

        self.A = self.A | self.C
        # 	ldh [hPastLeadingZeros], a

        # Jump to nz, .past
        # self..PrintLeadingZero()
        # Jump to .next
        # .past

        self.A = "0"
        # 	add c

        # 	ld [hl], a

        # .next

        # 

        # self..NextDigit()
        # .ones

        self.A = "0"
        # 	add b

        # 	ld [hli], a

        # Stack operation: pop de
        self.DE = (self.DE - 1) & 0xFF
        # Stack operation: pop bc
        return
        # 

        # LABEL: .PrintDigit
        # ; Divide by the current decimal place.

        # ; Print the quotient, and keep the modulus.

        self.C = 0
        # .loop

        # 	ldh a, [hPowerOf10]

        self.B = self.A
        # 	ldh a, [hNumToPrint]

        # 	ldh [hSavedNumToPrint], a

        # Compare A with b
        # Jump to c, .underflow0
        self.A = (self.A - self.B) & 0xFF
        # 	ldh [hNumToPrint], a

        # 	ldh a, [hPowerOf10 + 1]

        self.B = self.A
        # 	ldh a, [hNumToPrint + 1]

        # 	ldh [hSavedNumToPrint + 1], a

        # Compare A with b
        # Jump to nc, .noborrow1
        # 

        # 	ldh a, [hNumToPrint]

        self.A = self.A | 0
        # Jump to z, .underflow1
        self.A = (self.A - 1) & 0xFF
        # 	ldh [hNumToPrint], a

        # 	ldh a, [hNumToPrint + 1]

        # .noborrow1

        # 

        self.A = (self.A - self.B) & 0xFF
        # 	ldh [hNumToPrint + 1], a

        # 	ldh a, [hPowerOf10 + 2]

        self.B = self.A
        # 	ldh a, [hNumToPrint + 2]

        # 	ldh [hSavedNumToPrint + 2], a

        # Compare A with b
        # Jump to nc, .noborrow2
        # 

        # 	ldh a, [hNumToPrint + 1]

        self.A = self.A & self.A
        # Jump to nz, .borrowed
        # 

        # 	ldh a, [hNumToPrint]

        self.A = self.A & self.A
        # Jump to z, .underflow2
        self.A = (self.A - 1) & 0xFF
        # 	ldh [hNumToPrint], a

        self.A = 0
        # .borrowed

        # 

        self.A = (self.A - 1) & 0xFF
        # 	ldh [hNumToPrint + 1], a

        # 	ldh a, [hNumToPrint + 2]

        # .noborrow2

        self.A = (self.A - self.B) & 0xFF
        # 	ldh [hNumToPrint + 2], a

        self.C = (self.C + 1) & 0xFF
        # Jump to .loop
        # 

        # .underflow2

        # 	ldh a, [hSavedNumToPrint + 1]

        # 	ldh [hNumToPrint + 1], a

        # .underflow1

        # 	ldh a, [hSavedNumToPrint]

        # 	ldh [hNumToPrint], a

        # .underflow0

        # 	ldh a, [hPastLeadingZeros]

        self.A = self.A | self.C
        # Jump to z, .PrintLeadingZero
        # 

        self.A = "0"
        # 	add c

        # 	ld [hl], a

        # 	ldh [hPastLeadingZeros], a

        return
        # 

        # LABEL: .PrintLeadingZero
        # 	bit BIT_LEADING_ZEROES, d

        # 	ret z

        # 	ld [hl], "0"

        return
        # 

        # LABEL: .NextDigit
        # ; Increment unless the number is left-aligned,

        # ; leading zeroes are not printed, and no digits

        # ; have been printed yet.

        # 	bit BIT_LEADING_ZEROES, d

        # Jump to nz, .inc
        # 	bit BIT_LEFT_ALIGN, d

        # Jump to z, .inc
        # 	ldh a, [hPastLeadingZeros]

        self.A = self.A & self.A
        # 	ret z

        # .inc

        self.HL = (self.HL + 1) & 0xFF
        return

