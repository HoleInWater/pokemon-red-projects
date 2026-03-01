class Z80_engine_overworld_pathfinding:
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
        # LABEL: FindPathToPlayer
        self.A = 0
        self.HL = hFindPathNumSteps
        # 	ld [hli], a ; hFindPathNumSteps

        # 	ld [hli], a ; hFindPathFlags

        # 	ld [hli], a ; hFindPathYProgress

        # 	ld [hl], a  ; hFindPathXProgress

        self.HL = wNPCMovementDirections2
        self.DE = 0x0
        # .loop

        # 	ldh a, [hFindPathYProgress]

        self.B = self.A
        # 	ldh a, [hNPCPlayerYDistance] ; Y distance in steps

        # self.CalcDifference()
        self.D = self.A
        self.A = self.A & self.A
        # Jump to nz, .stillHasYProgress
        # 	ldh a, [hFindPathFlags]

        # 	set BIT_PATH_FOUND_Y, a

        # 	ldh [hFindPathFlags], a

        # .stillHasYProgress

        # 	ldh a, [hFindPathXProgress]

        self.B = self.A
        # 	ldh a, [hNPCPlayerXDistance] ; X distance in steps

        # self.CalcDifference()
        self.E = self.A
        self.A = self.A & self.A
        # Jump to nz, .stillHasXProgress
        # 	ldh a, [hFindPathFlags]

        # 	set BIT_PATH_FOUND_X, a

        # 	ldh [hFindPathFlags], a

        # .stillHasXProgress

        # 	ldh a, [hFindPathFlags]

        # Compare A with (1 << BIT_PATH_FOUND_X) | (1 << BIT_PATH_FOUND_Y)
        # Jump to z, .done
        # ; Compare whether the X distance between the player and the current of the path

        # ; is greater or if the Y distance is. Then, try to reduce whichever is greater.

        self.A = self.E
        # Compare A with d
        # Jump to c, .yDistanceGreater
        # ; x distance is greater

        # 	ldh a, [hNPCPlayerRelativePosFlags]

        # 	bit BIT_PLAYER_LOWER_X, a

        # Jump to nz, .playerIsLeftOfNPC
        self.D = NPC_MOVEMENT_RIGHT
        # Jump to .next1
        # .playerIsLeftOfNPC

        self.D = NPC_MOVEMENT_LEFT
        # .next1

        # 	ldh a, [hFindPathXProgress]

        # 	add 1

        # 	ldh [hFindPathXProgress], a

        # Jump to .storeDirection
        # .yDistanceGreater

        # 	ldh a, [hNPCPlayerRelativePosFlags]

        # 	bit BIT_PLAYER_LOWER_Y, a

        # Jump to nz, .playerIsAboveNPC
        self.D = NPC_MOVEMENT_DOWN
        # Jump to .next2
        # .playerIsAboveNPC

        self.D = NPC_MOVEMENT_UP
        # .next2

        # 	ldh a, [hFindPathYProgress]

        # 	add 1

        # 	ldh [hFindPathYProgress], a

        # .storeDirection

        self.A = self.D
        # 	ld [hli], a

        # 	ldh a, [hFindPathNumSteps]

        self.A = (self.A + 1) & 0xFF
        # 	ldh [hFindPathNumSteps], a

        # Jump to .loop
        # .done

        # 	ld [hl], $ff

        return
        # 

        # LABEL: CalcPositionOfPlayerRelativeToNPC
        self.A = 0
        # 	ldh [hNPCPlayerRelativePosFlags], a

        self.A = [wSpritePlayerStateData1YPixels]
        self.D = self.A
        self.A = [wSpritePlayerStateData1XPixels]
        self.E = self.A
        self.HL = wSpriteStateData1
        # 	ldh a, [hNPCSpriteOffset]

        # 	add l

        # 	add SPRITESTATEDATA1_YPIXELS

        self.L = self.A
        # Jump to nc, .noCarry
        self.H = (self.H + 1) & 0xFF
        # .noCarry

        self.A = self.D
        self.B = self.A
        self.A = [hli]  #  NPC sprite screen Y position in pixels
        # self.CalcDifference()
        # Jump to nc, .NPCSouthOfOrAlignedWithPlayer
        # .NPCNorthOfPlayer

        # Stack operation: push hl
        self.HL = hNPCPlayerRelativePosFlags
        # 	bit BIT_PLAYER_LOWER_Y, [hl]

        # 	set BIT_PLAYER_LOWER_Y, [hl]

        # Stack operation: pop hl
        # Jump to .divideYDistance
        # .NPCSouthOfOrAlignedWithPlayer

        # Stack operation: push hl
        self.HL = hNPCPlayerRelativePosFlags
        # 	bit BIT_PLAYER_LOWER_Y, [hl]

        # 	res BIT_PLAYER_LOWER_Y, [hl]

        # Stack operation: pop hl
        # .divideYDistance

        # Stack operation: push hl
        self.HL = hDividend2
        # 	ld [hli], a

        self.A = 16
        # 	ld [hli], a

        # self.DivideBytes()  #  divide Y absolute distance by 16
        self.A = [hl]  #  quotient
        # 	ldh [hNPCPlayerYDistance], a

        # Stack operation: pop hl
        self.HL = (self.HL + 1) & 0xFF
        self.B = self.E
        self.A = [hl]  #  NPC sprite screen X position in pixels
        # self.CalcDifference()
        # Jump to nc, .NPCEastOfOrAlignedWithPlayer
        # .NPCWestOfPlayer

        # Stack operation: push hl
        self.HL = hNPCPlayerRelativePosFlags
        # 	bit BIT_PLAYER_LOWER_X, [hl]

        # 	set BIT_PLAYER_LOWER_X, [hl]

        # Stack operation: pop hl
        # Jump to .divideXDistance
        # .NPCEastOfOrAlignedWithPlayer

        # Stack operation: push hl
        self.HL = hNPCPlayerRelativePosFlags
        # 	bit BIT_PLAYER_LOWER_X, [hl]

        # 	res BIT_PLAYER_LOWER_X, [hl]

        # Stack operation: pop hl
        # .divideXDistance

        # 	ldh [hDividend2], a

        self.A = 16
        # 	ldh [hDivisor2], a

        # self.DivideBytes()  #  divide X absolute distance by 16
        # 	ldh a, [hQuotient2]

        # 	ldh [hNPCPlayerXDistance], a

        # 	ldh a, [hNPCPlayerRelativePosPerspective]

        self.A = self.A & self.A
        # 	ret z

        # 	ldh a, [hNPCPlayerRelativePosFlags]

        # 	cpl

        self.A = self.A & $3
        # 	ldh [hNPCPlayerRelativePosFlags], a

        return
        # 

        # LABEL: ConvertNPCMovementDirectionsToJoypadMasks
        # 	ldh a, [hNPCMovementDirections2Index]

        # 	ld [wNPCMovementDirections2Index], a

        self.A = (self.A - 1) & 0xFF
        self.DE = wSimulatedJoypadStatesEnd
        self.HL = wNPCMovementDirections2
        # 	add l

        self.L = self.A
        # Jump to nc, .loop
        self.H = (self.H + 1) & 0xFF
        # .loop

        self.A = [hld]
        # self.ConvertNPCMovementDirectionToJoypadMask()
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # 	ldh a, [hNPCMovementDirections2Index]

        self.A = (self.A - 1) & 0xFF
        # 	ldh [hNPCMovementDirections2Index], a

        # Jump to nz, .loop
        return
        # 

        # LABEL: ConvertNPCMovementDirectionToJoypadMask
        # Stack operation: push hl
        self.B = self.A
        self.HL = NPCMovementDirectionsToJoypadMasksTable
        # .loop

        self.A = [hli]
        # Compare A with $ff
        # Jump to z, .done
        # Compare A with b
        # Jump to z, .loadJoypadMask
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .loop
        # .loadJoypadMask

        self.A = [hl]
        # .done

        # Stack operation: pop hl
        return
        # 

        # LABEL: NPCMovementDirectionsToJoypadMasksTable
        # 	db NPC_MOVEMENT_UP, PAD_UP

        # 	db NPC_MOVEMENT_DOWN, PAD_DOWN

        # 	db NPC_MOVEMENT_LEFT, PAD_LEFT

        # 	db NPC_MOVEMENT_RIGHT, PAD_RIGHT

        # 	db $ff

        # 

        # ; unreferenced

        return

