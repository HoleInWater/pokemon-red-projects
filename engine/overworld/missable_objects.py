class Z80_engine_overworld_missable_objects:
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
        # LABEL: MarkTownVisitedAndLoadMissableObjects:
        self.A = [wCurMap]
        # Compare A with FIRST_ROUTE_MAP
        # Jump to nc, .notInTown
        self.C = self.A
        self.B = FLAG_SET
        self.HL = wTownVisitedFlag  #  mark town as visited (for flying)
        # 	predef FlagActionPredef

        # .notInTown

        self.HL = MapHSPointers
        self.A = [wCurMap]
        self.B = 0x0
        self.C = self.A
        self.HL = (self.HL + BC) & 0xFF
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]  #  load missable objects pointer in hl
        self.H = [hl]
        self.L = self.A
        # Stack operation: push hl
        self.DE = MissableObjects  #  calculate difference between out pointer and the base pointer
        self.A = self.L
        self.A = (self.A - self.E) & 0xFF
        # Jump to nc, .noCarry
        self.H = (self.H - 1) & 0xFF
        # .noCarry

        self.L = self.A
        self.A = self.H
        self.A = (self.A - self.D) & 0xFF
        self.H = self.A
        self.A = self.H
        # 	ldh [hDividend], a

        self.A = self.L
        # 	ldh [hDividend+1], a

        self.A = 0
        # 	ldh [hDividend+2], a

        # 	ldh [hDividend+3], a

        self.A = 0x3
        # 	ldh [hDivisor], a

        self.B = 0x2
        # self.Divide()  #  divide difference by 3, resulting in the global offset (number of missable items before ours)
        self.A = [wCurMap]
        self.B = self.A
        # 	ldh a, [hDividend+3]

        self.C = self.A  #  store global offset in c
        self.DE = wMissableObjectList
        # Stack operation: pop hl
        # .writeMissableObjectsListLoop

        self.A = [hli]
        # Compare A with -1
        # Jump to z, .done  #  end of list
        # Compare A with b
        # Jump to nz, .done  #  not for current map anymore
        self.A = [hli]
        self.HL = (self.HL + 1) & 0xFF
        # 	ld [de], a                 ; write (map-local) sprite ID

        self.DE = (self.DE + 1) & 0xFF
        self.A = self.C
        self.C = (self.C + 1) & 0xFF
        # 	ld [de], a                 ; write (global) missable object index

        self.DE = (self.DE + 1) & 0xFF
        # Jump to .writeMissableObjectsListLoop
        # .done

        self.A = -1
        # 	ld [de], a                 ; write sentinel

        return
        # 

        # LABEL: InitializeMissableObjectsFlags
        self.HL = wMissableObjectFlags
        self.BC = wMissableObjectFlagsEnd - wMissableObjectFlags
        self.A = 0
        # self.FillMemory()  #  clear missable objects flags
        self.HL = MissableObjects
        self.A = 0
        # 	ld [wMissableObjectCounter], a

        # .missableObjectsLoop

        self.A = [hli]
        # Compare A with -1  #  end of list
        # 	ret z

        # Stack operation: push hl
        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]
        # Compare A with HIDE
        # Jump to nz, .skip
        self.HL = wMissableObjectFlags
        self.A = [wMissableObjectCounter]
        self.C = self.A
        self.B = FLAG_SET
        # self.MissableObjectFlagAction()  #  set flag if Item is hidden
        # .skip

        self.HL = wMissableObjectCounter
        # 	inc [hl]

        # Stack operation: pop hl
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .missableObjectsLoop
        # 

        # ; tests if current sprite is a missable object that is hidden/has been removed

        # LABEL: IsObjectHidden
        # 	ldh a, [hCurrentSpriteOffset]

        # 	swap a

        self.B = self.A
        self.HL = wMissableObjectList
        # .loop

        self.A = [hli]
        # Compare A with -1
        # Jump to z, .notHidden  #  not missable -> not hidden
        # Compare A with b
        self.A = [hli]
        # Jump to nz, .loop
        self.C = self.A
        self.B = FLAG_TEST
        self.HL = wMissableObjectFlags
        # self.MissableObjectFlagAction()
        self.A = self.C
        self.A = self.A & self.A
        # Jump to nz, .hidden
        # .notHidden

        self.A = 0
        # .hidden

        # 	ldh [hIsHiddenMissableObject], a

        return
        # 

        # ; adds missable object (items, leg. pokemon, etc.) to the map

        # ; [wMissableObjectIndex]: index of the missable object to be added (global index)

        # LABEL: ShowObject
        # LABEL: ShowObject2
        self.HL = wMissableObjectFlags
        self.A = [wMissableObjectIndex]
        self.C = self.A
        self.B = FLAG_RESET
        # self.MissableObjectFlagAction()  #  reset "removed" flag
        # Jump to UpdateSprites
        # 

        # ; removes missable object (items, leg. pokemon, etc.) from the map

        # ; [wMissableObjectIndex]: index of the missable object to be removed (global index)

        # LABEL: HideObject
        self.HL = wMissableObjectFlags
        self.A = [wMissableObjectIndex]
        self.C = self.A
        self.B = FLAG_SET
        # self.MissableObjectFlagAction()  #  set "removed" flag
        # Jump to UpdateSprites
        # 

        # LABEL: MissableObjectFlagAction
        # ; identical to FlagAction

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

        self.A = [hl]
        self.B = self.A
        self.A = self.D
        self.A = self.A | self.B
        # 	ld [hl], a

        # Jump to .done
        # 

        # .reset

        self.A = [hl]
        self.B = self.A
        self.A = self.D
        # 	xor $ff

        self.A = self.A & self.B
        # 	ld [hl], a

        # Jump to .done
        # 

        # .read

        self.A = [hl]
        self.B = self.A
        self.A = self.D
        self.A = self.A & self.B
        # 

        # .done

        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        self.C = self.A
        return

