class Z80_scripts_CeruleanCity_2:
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
        # LABEL: CeruleanHideRocket
        # ; code similar to this appears in a lot of banks; this particular

        # ; one is called after you beat the Rocket that gives you TM28 DIG.

        # ; the screen then fades out, he disappears, and fades back in

        # self.GBFadeOutToBlack()
        self.A = HS_CERULEAN_GUARD_1
        # 	ld [wMissableObjectIndex], a

        # 	predef ShowObject

        self.A = HS_CERULEAN_GUARD_2
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.A = HS_CERULEAN_ROCKET
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        # self.GBFadeInFromBlack()
        return

