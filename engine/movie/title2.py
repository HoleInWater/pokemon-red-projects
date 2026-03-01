class Z80_engine_movie_title2:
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
        # LABEL: TitleScroll_WaitBall
        # ; Wait around for the TitleBall animation to play out.

        # ; hi: speed

        # ; lo: duration

        # 	db $05, $05, 0

        # 

        # LABEL: TitleScroll_In
        # ; Scroll a TitleMon in from the right.

        # ; hi: speed

        # ; lo: duration

        # 	db $a2, $94, $84, $63, $52, $31, $11, 0

        # 

        # LABEL: TitleScroll_Out
        # ; Scroll a TitleMon out to the left.

        # ; hi: speed

        # ; lo: duration

        # 	db $12, $22, $32, $42, $52, $62, $83, $93, 0

        # 

        # LABEL: TitleScroll
        self.A = self.D
        # 

        self.BC = TitleScroll_In
        self.D = 0x88
        self.E = 0  #  don't animate titleball
        # 

        self.A = self.A & self.A
        # Jump to nz, .ok
        # 

        self.BC = TitleScroll_Out
        self.D = 0x00
        self.E = 0  #  don't animate titleball
        # .ok

        # 

        # LABEL: _TitleScroll
        self.A = [bc]
        self.A = self.A & self.A
        # 	ret z

        # 

        self.BC = (self.BC + 1) & 0xFF
        # Stack operation: push bc
        # 

        self.B = self.A
        self.A = self.A & $F
        self.C = self.A
        self.A = self.B
        self.A = self.A & $F0
        # 	swap a

        self.B = self.A
        # 

        # .loop

        self.H = self.D
        self.L = 0x48
        # self..ScrollBetween()
        # 

        self.H = 0x00
        self.L = 0x88
        # self..ScrollBetween()
        # 

        self.A = self.D
        # 	add b

        self.D = self.A
        # 

        # self.GetTitleBallY()
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        # 

        # Stack operation: pop bc
        # Jump to _TitleScroll
        # 

        # LABEL: .ScrollBetween
        # .wait

        # 	ldh a, [rLY] ; rLY

        # Compare A with l
        # Jump to nz, .wait
        # 

        self.A = self.H
        # 	ldh [rSCX], a

        # 

        # .wait2

        # 	ldh a, [rLY] ; rLY

        # Compare A with h
        # Jump to z, .wait2
        return
        # 

        # LABEL: TitleBallYTable
        # ; OBJ y-positions for the Poke Ball held by Red in the title screen.

        # ; This is really two 0-terminated lists. Initiated with an index of 1.

        # 	db 0, $71, $6f, $6e, $6d, $6c, $6d, $6e, $6f, $71, $74, 0

        # 

        # LABEL: TitleScreenAnimateBallIfStarterOut
        # ; Animate the TitleBall if a starter just got scrolled out.

        self.A = [wTitleMonSpecies]
        # Compare A with STARTER1
        # Jump to z, .ok
        # Compare A with STARTER2
        # Jump to z, .ok
        # Compare A with STARTER3
        # 	ret nz

        # .ok

        self.E = 1  #  animate titleball
        self.BC = TitleScroll_WaitBall
        self.D = 0
        # Jump to _TitleScroll
        # 

        # LABEL: GetTitleBallY
        # ; Get position e from TitleBallYTable

        # Stack operation: push de
        # Stack operation: push hl
        self.A = 0
        self.D = self.A
        self.HL = TitleBallYTable
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hl]
        # Stack operation: pop hl
        # Stack operation: pop de
        self.A = self.A & self.A
        # 	ret z

        # 	ld [wShadowOAMSprite10YCoord], a

        self.E = (self.E + 1) & 0xFF
        return

