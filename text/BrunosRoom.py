class Z80_text_BrunosRoom:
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
        # LABEL: _BrunoBeforeBattleText:
        # 	text "I am BRUNO of"

        # 	line "the ELITE FOUR!"

        # 

        # 	para "Through rigorous"

        # 	line "training, people"

        # 	cont "and #MON can"

        # 	cont "become stronger!"

        # 

        # 	para "I've weight"

        # 	line "trained with"

        # 	cont "my #MON!"

        # 

        # 	para "<PLAYER>!"

        # 

        # 	para "We will grind you"

        # 	line "down with our"

        # 	cont "superior power!"

        # 

        # 	para "Hoo hah!"

        # 	done

        # 

        # LABEL: _BrunoEndBattleText:
        # 	text "Why?"

        # 	line "How could I lose?"

        # 	prompt

        # 

        # LABEL: _BrunoAfterBattleText:
        # 	text "My job is done!"

        # 	line "Go face your next"

        # 	cont "challenge!"

        # 	done

        # 

        # LABEL: _BrunosRoomBrunoDontRunAwayText:
        # 	text "Someone's voice:"

        # 	line "Don't run away!"

        # 	done


