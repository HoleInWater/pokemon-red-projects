class Z80_text_AgathasRoom:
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
        # LABEL: _AgathaBeforeBattleText:
        # 	text "I am AGATHA of"

        # 	line "the ELITE FOUR!"

        # 

        # 	para "OAK's taken a lot"

        # 	line "of interest in"

        # 	cont "you, child!"

        # 

        # 	para "That old duff was"

        # 	line "once tough and"

        # 	cont "handsome! That"

        # 	cont "was decades ago!"

        # 

        # 	para "Now he just wants"

        # 	line "to fiddle with"

        # 	cont "his #DEX! He's"

        # 	cont "wrong! #MON"

        # 	cont "are for fighting!"

        # 

        # 	para "<PLAYER>! I'll show"

        # 	line "you how a real"

        # 	cont "trainer fights!"

        # 	done

        # 

        # LABEL: _AgathaEndBattleText:
        # 	text "Oh ho!"

        # 	line "You're something"

        # 	cont "special, child!"

        # 	prompt

        # 

        # LABEL: _AgathaAfterBattleText:
        # 	text "You win! I see"

        # 	line "what the old duff"

        # 	cont "sees in you now!"

        # 

        # 	para "I have nothing"

        # 	line "else to say! Run"

        # 	cont "along now, child!"

        # 	done

        # 

        # LABEL: _AgathasRoomAgathaDontRunAwayText:
        # 	text "Someone's voice:"

        # 	line "Don't run away!"

        # 	done


