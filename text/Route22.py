class Z80_text_Route22:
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
        # LABEL: _Route22RivalBeforeBattleText1:
        # 	text "<RIVAL>: Hey!"

        # 	line "<PLAYER>!"

        # 

        # 	para "You're going to"

        # 	line "#MON LEAGUE?"

        # 

        # 	para "Forget it! You"

        # 	line "probably don't"

        # 	cont "have any BADGEs!"

        # 

        # 	para "The guard won't"

        # 	line "let you through!"

        # 

        # 	para "By the way, did"

        # 	line "your #MON"

        # 	cont "get any stronger?"

        # 	done

        # 

        # LABEL: _Route22RivalAfterBattleText1:
        # 	text "I heard #MON"

        # 	line "LEAGUE has many"

        # 	cont "tough trainers!"

        # 

        # 	para "I have to figure"

        # 	line "out how to get"

        # 	cont "past them!"

        # 

        # 	para "You should quit"

        # 	line "dawdling and get"

        # 	cont "a move on!"

        # 	done

        # 

        # LABEL: _Route22Rival1DefeatedText:
        # 	text "Awww!"

        # 	line "You just lucked"

        # 	cont "out!"

        # 	prompt

        # 

        # LABEL: _Route22Rival1VictoryText:
        # 	text "<RIVAL>: What?"

        # 	line "Why do I have 2"

        # 	cont "#MON?"

        # 

        # 	para "You should catch"

        # 	cont "some more too!"

        # 	prompt

        # 

        # LABEL: _Route22RivalBeforeBattleText2:
        # 	text "<RIVAL>: What?"

        # 	line "<PLAYER>! What a"

        # 	cont "surprise to see"

        # 	cont "you here!"

        # 

        # 	para "So you're going to"

        # 	line "#MON LEAGUE?"

        # 

        # 	para "You collected all"

        # 	line "the BADGEs too?"

        # 	cont "That's cool!"

        # 

        # 	para "Then I'll whip you"

        # 	line "<PLAYER> as a"

        # 	cont "warm up for"

        # 	cont "#MON LEAGUE!"

        # 

        # 	para "Come on!"

        # 	done

        # 

        # LABEL: _Route22RivalAfterBattleText2:
        # 	text "That loosened me"

        # 	line "up! I'm ready for"

        # 	cont "#MON LEAGUE!"

        # 

        # 	para "<PLAYER>, you need"

        # 	line "more practice!"

        # 

        # 	para "But hey, you know"

        # 	line "that! I'm out of"

        # 	cont "here. Smell ya!"

        # 	done

        # 

        # LABEL: _Route22Rival2DefeatedText:
        # 	text "What!?"

        # 

        # 	para "I was just"

        # 	line "careless!"

        # 	prompt

        # 

        # LABEL: _Route22Rival2VictoryText:
        # 	text "<RIVAL>: Hahaha!"

        # 	line "<PLAYER>! That's"

        # 	cont "your best? You're"

        # 	cont "nowhere near as"

        # 	cont "good as me, pal!"

        # 

        # 	para "Go train some"

        # 	line "more! You loser!"

        # 	prompt

        # 

        # LABEL: _Route22PokemonLeagueSignText:
        # 	text "#MON LEAGUE"

        # 	line "Front Gate"

        # 	done


