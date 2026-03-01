class Z80_engine_flag_action:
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
        # LABEL: FlagActionPredef
        # self.GetPredefRegisters()
        # 

        # LABEL: FlagAction
        # ; Perform action b on bit c

        # ; in the bitfield at hl.

        # ;  0: reset

        # ;  1: set

        # ;  2: read

        # ; Return the result in c.

        # 

        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        # 

        # 	; bit

        self.A = self.C
        self.D = self.A
        self.A = self.A & 7
        self.E = self.A
        # 

        # 	; byte

        self.A = self.D
        # 	srl a

        # 	srl a

        # 	srl a

        # 	add l

        self.L = self.A
        # Jump to nc, .ok
        self.H = (self.H + 1) & 0xFF
        # .ok

        # 

        # 	; d = 1 << e (bitmask)

        self.E = (self.E + 1) & 0xFF
        self.D = 1
        # .shift

        self.E = (self.E - 1) & 0xFF
        # Jump to z, .shifted
        # 	sla d

        # Jump to .shift
        # .shifted

        # 

        self.A = self.B
        self.A = self.A & self.A
        # Jump to z, .reset
        # Compare A with 2
        # Jump to z, .read
        # 

        # .set

        self.B = [hl]
        self.A = self.D
        self.A = self.A | self.B
        # 	ld [hl], a

        # Jump to .done
        # 

        # .reset

        self.B = [hl]
        self.A = self.D
        # 	xor $ff

        self.A = self.A & self.B
        # 	ld [hl], a

        # Jump to .done
        # 

        # .read

        self.B = [hl]
        self.A = self.D
        self.A = self.A & self.B
        # .done

        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        self.C = self.A
        return

