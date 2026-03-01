class Z80_text_HallOfFame:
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
        # LABEL: _HallOfFameOakText:
        # 	text "OAK: Er-hem!"

        # 	line "Congratulations"

        # 	cont "<PLAYER>!"

        # 

        # 	para "This floor is the"

        # 	line "#MON HALL OF"

        # 	cont "FAME!"

        # 

        # 	para "#MON LEAGUE"

        # 	line "champions are"

        # 	cont "honored for their"

        # 	cont "exploits here!"

        # 

        # 	para "Their #MON are"

        # 	line "also recorded in"

        # 	cont "the HALL OF FAME!"

        # 

        # 	para "<PLAYER>! You have"

        # 	line "endeavored hard"

        # 	cont "to become the new"

        # 	cont "LEAGUE champion!"

        # 

        # 	para "Congratulations,"

        # 	line "<PLAYER>, you and"

        # 	cont "your #MON are"

        # 	cont "HALL OF FAMERs!"

        # 	done


