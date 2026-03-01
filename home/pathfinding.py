class Z80_home_pathfinding:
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
        # ; calculates the difference |a-b|, setting carry flag if a<b

        # LABEL: CalcDifference:
        self.A = (self.A - self.B) & 0xFF
        # 	ret nc

        # 	cpl

        # 	add $1

        # 	scf

        return
        # 

        # LABEL: MoveSprite:
        # ; move the sprite [hSpriteIndex] with the movement pointed to by de

        # ; actually only copies the movement data to wNPCMovementDirections for later

        # self.SetSpriteMovementBytesToFF()
        # LABEL: MoveSprite_:
        # Stack operation: push hl
        # Stack operation: push bc
        # self.GetSpriteMovementByte1Pointer()
        self.A = 0
        # 	ld [hl], a

        self.HL = wNPCMovementDirections
        self.C = 0
        # 

        # .loop

        self.A = [de]
        # 	ld [hli], a

        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C + 1) & 0xFF
        # Compare A with -1  #  have we reached the end of the movement data?
        # Jump to nz, .loop
        # 

        self.A = self.C
        # 	ld [wNPCNumScriptedSteps], a ; number of steps taken

        # 

        # Stack operation: pop bc
        self.HL = wStatusFlags5
        # 	set BIT_SCRIPTED_NPC_MOVEMENT, [hl]

        # Stack operation: pop hl
        self.A = 0
        # 	ld [wOverrideSimulatedJoypadStatesMask], a

        # 	ld [wSimulatedJoypadStatesEnd], a

        self.A = (self.A - 1) & 0xFF
        # 	ld [wJoyIgnore], a

        # 	ld [wUnusedOverrideSimulatedJoypadStatesIndex], a

        return
        # 

        # ; divides [hDividend2] by [hDivisor2] and stores the quotient in [hQuotient2]

        # LABEL: DivideBytes:
        # Stack operation: push hl
        self.HL = hQuotient2
        self.A = 0
        # 	ld [hld], a

        self.A = [hld]
        self.A = self.A & self.A
        # Jump to z, .done
        self.A = [hli]
        # .loop

        self.A = (self.A - [HL]) & 0xFF
        # Jump to c, .done
        self.HL = (self.HL + 1) & 0xFF
        # 	inc [hl]

        self.HL = (self.HL - 1) & 0xFF
        # Jump to .loop
        # .done

        # Stack operation: pop hl
        return

