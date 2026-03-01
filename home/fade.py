class Z80_home_fade:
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
        # ; These routines manage gradual fading

        # ; (e.g., entering a doorway)

        # LABEL: LoadGBPal:
        self.A = [wMapPalOffset]  #  tells if wCurMap is dark (requires HM5_FLASH?)
        self.B = self.A
        self.HL = FadePal4
        self.A = self.L
        self.A = (self.A - self.B) & 0xFF
        self.L = self.A
        # Jump to nc, .ok
        self.H = (self.H - 1) & 0xFF
        # .ok

        self.A = [hli]
        # 	ldh [rBGP], a

        self.A = [hli]
        # 	ldh [rOBP0], a

        self.A = [hli]
        # 	ldh [rOBP1], a

        return
        # 

        # LABEL: GBFadeInFromBlack:
        self.HL = FadePal1
        self.B = 4
        # Jump to GBFadeIncCommon
        # 

        # LABEL: GBFadeOutToWhite:
        self.HL = FadePal6
        self.B = 3
        # 

        # LABEL: GBFadeIncCommon
        self.A = [hli]
        # 	ldh [rBGP], a

        self.A = [hli]
        # 	ldh [rOBP0], a

        self.A = [hli]
        # 	ldh [rOBP1], a

        self.C = 8
        # self.DelayFrames()
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, GBFadeIncCommon
        return
        # 

        # LABEL: GBFadeOutToBlack:
        self.HL = FadePal4 + 2
        self.B = 4
        # Jump to GBFadeDecCommon
        # 

        # LABEL: GBFadeInFromWhite:
        self.HL = FadePal7 + 2
        self.B = 3
        # 

        # LABEL: GBFadeDecCommon
        self.A = [hld]
        # 	ldh [rOBP1], a

        self.A = [hld]
        # 	ldh [rOBP0], a

        self.A = [hld]
        # 	ldh [rBGP], a

        self.C = 8
        # self.DelayFrames()
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, GBFadeDecCommon
        return
        # 

        # FadePal1:: dc 3,3,3,3, 3,3,3,3, 3,3,3,3

        # FadePal2:: dc 3,3,3,2, 3,3,3,2, 3,3,2,0

        # FadePal3:: dc 3,3,2,1, 3,2,1,0, 3,2,1,0

        # FadePal4:: dc 3,2,1,0, 3,1,0,0, 3,2,0,0

        # ;              rBGP     rOBP0    rOBP1

        # FadePal5:: dc 3,2,1,0, 3,1,0,0, 3,2,0,0

        # FadePal6:: dc 2,1,0,0, 2,0,0,0, 2,1,0,0

        # FadePal7:: dc 1,0,0,0, 1,0,0,0, 1,0,0,0

        # FadePal8:: dc 0,0,0,0, 0,0,0,0, 0,0,0,0


