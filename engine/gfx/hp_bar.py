class Z80_engine_gfx_hp_bar:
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
        # LABEL: HPBarLength
        # self.GetPredefRegisters()
        # 

        # ; calculates bc * 48 / de, the number of pixels the HP bar has

        # ; the result is always at least 1

        # LABEL: GetHPBarLength
        # Stack operation: push hl
        self.A = 0
        self.HL = hMultiplicand
        # 	ld [hli], a

        self.A = self.B
        # 	ld [hli], a

        self.A = self.C
        # 	ld [hli], a

        # 	ld [hl], $30

        # self.Multiply()  #  48 * bc (hp bar is 48 pixels long)
        self.A = self.D
        self.A = self.A & self.A
        # Jump to z, .maxHPSmaller256
        # 	srl d              ; make HP in de fit into 1 byte by dividing by 4

        # 	rr e

        # 	srl d

        # 	rr e

        # 	ldh a, [hMultiplicand+1]

        self.B = self.A
        # 	ldh a, [hMultiplicand+2]

        # 	srl b              ; divide multiplication result as well

        # 	rr a

        # 	srl b

        # 	rr a

        # 	ldh [hMultiplicand+2], a

        self.A = self.B
        # 	ldh [hMultiplicand+1], a

        # .maxHPSmaller256

        self.A = self.E
        # 	ldh [hDivisor], a

        self.B = 0x4
        # self.Divide()
        # 	ldh a, [hMultiplicand+2]

        self.E = self.A  #  e = bc * 48 / de (num of pixels of HP bar)
        # Stack operation: pop hl
        self.A = self.A & self.A
        # 	ret nz

        self.E = 0x1  #  make result at least 1
        return
        # 

        # ; predef $48

        # LABEL: UpdateHPBar
        # LABEL: UpdateHPBar2
        # Stack operation: push hl
        self.HL = wHPBarOldHP
        self.A = [hli]
        self.C = self.A  #  old HP into bc
        self.A = [hli]
        self.B = self.A
        self.A = [hli]
        self.E = self.A  #  new HP into de
        self.D = [hl]
        # Stack operation: pop hl
        # Stack operation: push de
        # Stack operation: push bc
        # self.UpdateHPBar_CalcHPDifference()
        self.A = self.E
        # 	ld [wHPBarHPDifference+1], a

        self.A = self.D
        # 	ld [wHPBarHPDifference], a

        # Stack operation: pop bc
        # Stack operation: pop de
        # self.UpdateHPBar_CompareNewHPToOldHP()
        # 	ret z

        self.A = 0xff
        # Jump to c, .HPdecrease
        self.A = 0x1
        # .HPdecrease

        # 	ld [wHPBarDelta], a

        # self.GetPredefRegisters()
        self.A = [wHPBarNewHP]
        self.E = self.A
        self.A = [wHPBarNewHP+1]
        self.D = self.A
        # .animateHPBarLoop

        # Stack operation: push de
        self.A = [wHPBarOldHP]
        self.C = self.A
        self.A = [wHPBarOldHP+1]
        self.B = self.A
        # self.UpdateHPBar_CompareNewHPToOldHP()
        # Jump to z, .animateHPBarDone
        # Jump to nc, .HPIncrease
        # ; HP decrease

        self.BC = (self.BC - 1) & 0xFF  #  subtract 1 HP
        self.A = self.C
        # 	ld [wHPBarNewHP], a

        self.A = self.B
        # 	ld [wHPBarNewHP+1], a

        # self.UpdateHPBar_CalcOldNewHPBarPixels()
        self.A = self.E
        self.A = (self.A - self.D) & 0xFF  #  calc pixel difference
        # Jump to .ok
        # .HPIncrease

        self.BC = (self.BC + 1) & 0xFF  #  add 1 HP
        self.A = self.C
        # 	ld [wHPBarNewHP], a

        self.A = self.B
        # 	ld [wHPBarNewHP+1], a

        # self.UpdateHPBar_CalcOldNewHPBarPixels()
        self.A = self.D
        self.A = (self.A - self.E) & 0xFF  #  calc pixel difference
        # .ok

        # self.UpdateHPBar_PrintHPNumber()
        self.A = self.A & self.A
        # Jump to z, .noPixelDifference
        # self.UpdateHPBar_AnimateHPBar()
        # .noPixelDifference

        self.A = [wHPBarNewHP]
        # 	ld [wHPBarOldHP], a

        self.A = [wHPBarNewHP+1]
        # 	ld [wHPBarOldHP+1], a

        # Stack operation: pop de
        # Jump to .animateHPBarLoop
        # .animateHPBarDone

        # Stack operation: pop de
        self.A = self.E
        # 	ld [wHPBarOldHP], a

        self.A = self.D
        # 	ld [wHPBarOldHP+1], a

        self.A = self.A | self.E
        # Jump to z, .monFainted
        # self.UpdateHPBar_CalcOldNewHPBarPixels()
        self.D = self.E
        # .monFainted

        # self.UpdateHPBar_PrintHPNumber()
        self.A = 0x1
        # self.UpdateHPBar_AnimateHPBar()
        # Jump to Delay3
        # 

        # ; animates the HP bar going up or down for (a) ticks (two waiting frames each)

        # ; stops prematurely if bar is filled up

        # ; e: current health (in pixels) to start with

        # LABEL: UpdateHPBar_AnimateHPBar
        # Stack operation: push hl
        # .barAnimationLoop

        # Stack operation: push af
        # Stack operation: push de
        self.D = 0x6
        # self.DrawHPBar()
        self.C = 2
        # self.DelayFrames()
        # Stack operation: pop de
        self.A = [wHPBarDelta]  #  +1 or -1
        # 	add e

        # Compare A with $31
        # Jump to nc, .barFilledUp
        self.E = self.A
        # Stack operation: pop af
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .barAnimationLoop
        # Stack operation: pop hl
        return
        # .barFilledUp

        # Stack operation: pop af
        # Stack operation: pop hl
        return
        # 

        # ; compares old HP and new HP and sets c and z flags accordingly

        # LABEL: UpdateHPBar_CompareNewHPToOldHP
        self.A = self.D
        self.A = (self.A - self.B) & 0xFF
        # 	ret nz

        self.A = self.E
        self.A = (self.A - self.C) & 0xFF
        return
        # 

        # ; calcs HP difference between bc and de (into de)

        # LABEL: UpdateHPBar_CalcHPDifference
        self.A = self.D
        self.A = (self.A - self.B) & 0xFF
        # Jump to c, .oldHPGreater
        # Jump to z, .testLowerByte
        # .newHPGreater

        self.A = self.E
        self.A = (self.A - self.C) & 0xFF
        self.E = self.A
        self.A = self.D
        # 	sbc b

        self.D = self.A
        return
        # .oldHPGreater

        self.A = self.C
        self.A = (self.A - self.E) & 0xFF
        self.E = self.A
        self.A = self.B
        # 	sbc d

        self.D = self.A
        return
        # .testLowerByte

        self.A = self.E
        self.A = (self.A - self.C) & 0xFF
        # Jump to c, .oldHPGreater
        # Jump to nz, .newHPGreater
        self.DE = 0x0
        return
        # 

        # LABEL: UpdateHPBar_PrintHPNumber
        # Stack operation: push af
        # Stack operation: push de
        self.A = [wHPBarType]
        self.A = self.A & self.A
        # Jump to z, .done  #  don't print number in enemy HUD
        # ; convert from little-endian to big-endian for PrintNumber

        self.A = [wHPBarOldHP]
        # 	ld [wHPBarTempHP + 1], a

        self.A = [wHPBarOldHP + 1]
        # 	ld [wHPBarTempHP], a

        # Stack operation: push hl
        # 	ldh a, [hUILayoutFlags]

        # 	bit BIT_PARTY_MENU_HP_BAR, a

        # Jump to z, .hpBelowBar
        self.DE = 0x9
        # Jump to .next
        # .hpBelowBar

        self.DE = 0x15
        # .next

        self.HL = (self.HL + DE) & 0xFF
        # Stack operation: push hl
        self.A = " "
        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hli], a

        # Stack operation: pop hl
        self.DE = wHPBarTempHP
        # 	lb bc, 2, 3

        # self.PrintNumber()
        # self.DelayFrame()
        # Stack operation: pop hl
        # .done

        # Stack operation: pop de
        # Stack operation: pop af
        return
        # 

        # ; calcs number of HP bar pixels for old and new HP value

        # ; d: new pixels

        # ; e: old pixels

        # LABEL: UpdateHPBar_CalcOldNewHPBarPixels
        # Stack operation: push hl
        self.HL = wHPBarMaxHP
        self.A = [hli]  #  max HP into de
        self.E = self.A
        self.A = [hli]
        self.D = self.A
        self.A = [hli]  #  old HP into bc
        self.C = self.A
        self.A = [hli]
        self.B = self.A
        self.A = [hli]  #  new HP into hl
        self.H = [hl]
        self.L = self.A
        # Stack operation: push hl
        # Stack operation: push de
        # self.GetHPBarLength()  #  calc num pixels for old HP
        self.A = self.E
        # Stack operation: pop de
        # Stack operation: pop bc
        # Stack operation: push af
        # self.GetHPBarLength()  #  calc num pixels for new HP
        # Stack operation: pop af
        self.D = self.E
        self.E = self.A
        # Stack operation: pop hl
        return

