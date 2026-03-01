class Z80_text_Route9:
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
        # LABEL: _Route9CooltrainerF1BattleText:
        # 	text "You have #MON"

        # 	line "with you!"

        # 	cont "You're mine!"

        # 	done

        # 

        # LABEL: _Route9CooltrainerF1EndBattleText:
        # 	text "You"

        # 	line "deceived me!"

        # 	prompt

        # 

        # LABEL: _Route9CooltrainerF1AfterBattleText:
        # 	text "You need light to"

        # 	line "get through that"

        # 	cont "dark tunnel ahead."

        # 	done

        # 

        # LABEL: _Route9CooltrainerM1BattleText:
        # 	text "Who's that walking"

        # 	line "with those good"

        # 	cont "looking #MON?"

        # 	done

        # 

        # LABEL: _Route9CooltrainerM1EndBattleText:
        # 	text "Out"

        # 	line "like a light!"

        # 	prompt

        # 

        # LABEL: _Route9CooltrainerM1AfterBattleText:
        # 	text "Keep walking!"

        # 	done

        # 

        # LABEL: _Route9CooltrainerM2BattleText:
        # 	text "I'm taking ROCK"

        # 	line "TUNNEL to go to"

        # 	cont "LAVENDER..."

        # 	done

        # 

        # LABEL: _Route9CooltrainerM2EndBattleText:
        # 	text "Can't"

        # 	line "measure up!"

        # 	prompt

        # 

        # LABEL: _Route9CooltrainerM2AfterBattleText:
        # 	text "Are you off to"

        # 	line "ROCK TUNNEL too?"

        # 	done

        # 

        # LABEL: _Route9CooltrainerF2BattleText:
        # 	text "Don't you dare"

        # 	line "condescend me!"

        # 	done

        # 

        # LABEL: _Route9CooltrainerF2EndBattleText:
        # 	text "No!"

        # 	line "You're too much!"

        # 	prompt

        # 

        # LABEL: _Route9CooltrainerF2AfterBattleText:
        # 	text "You're obviously"

        # 	line "talented! Good"

        # 	cont "luck to you!"

        # 	done

        # 

        # LABEL: _Route9Hiker1BattleText:
        # 	text "Bwahaha!"

        # 	line "Great! I was"

        # 	cont "bored, eh!"

        # 	done

        # 

        # LABEL: _Route9Hiker1EndBattleText:
        # 	text "Keep it"

        # 	line "coming, eh!"

        # 

        # 	para "Oh wait. I'm out"

        # 	line "of #MON!"

        # 	prompt

        # 

        # LABEL: _Route9Hiker1AfterBattleText:
        # 	text "You sure had guts"

        # 	line "standing up to me"

        # 	cont "there, eh?"

        # 	done

        # 

        # LABEL: _Route9Hiker2BattleText:
        # 	text "Hahaha!"

        # 	line "Aren't you a"

        # 	cont "little toughie!"

        # 	done

        # 

        # LABEL: _Route9Hiker2EndBattleText:
        # 	text "What's"

        # 	line "that?"

        # 	prompt

        # 

        # LABEL: _Route9Hiker2AfterBattleText:
        # 	text "Hahaha! Kids"

        # 	line "should be tough!"

        # 	done

        # 

        # LABEL: _Route9Youngster1BattleText:
        # 	text "I got up early"

        # 	line "every day to"

        # 	cont "raise my #MON"

        # 	cont "from cocoons!"

        # 	done

        # 

        # LABEL: _Route9Youngster1EndBattleText:
        # 	text "WHAT?"

        # 

        # 	para "What a total"

        # 	line "waste of time!"

        # 	prompt

        # 

        # LABEL: _Route9Youngster1AfterBattleText:
        # 	text "I have to collect"

        # 	line "more than bugs to"

        # 	cont "get stronger..."

        # 	done

        # 

        # LABEL: _Route9Hiker3BattleText:
        # 	text "Hahahaha!"

        # 	line "Come on, dude!"

        # 	done

        # 

        # LABEL: _Route9Hiker3EndBattleText:
        # 	text "Hahahaha!"

        # 	line "You beat me fair!"

        # 	prompt

        # 

        # LABEL: _Route9Hiker3AfterBattleText:
        # 	text "Hahahaha!"

        # 	line "Us hearty guys"

        # 	cont "always laugh!"

        # 	done

        # 

        # LABEL: _Route9Youngster2BattleText:
        # 	text "Go, my super bug"

        # 	line "#MON!"

        # 	done

        # 

        # LABEL: _Route9Youngster2EndBattleText:
        # 	text "My"

        # 	line "bugs..."

        # 	prompt

        # 

        # LABEL: _Route9Youngster2AfterBattleText:
        # 	text "If you don't like"

        # 	line "bug #MON, you"

        # 	cont "bug me!"

        # 	done

        # 

        # LABEL: _Route9SignText:
        # 	text "ROUTE 9"

        # 	line "CERULEAN CITY-"

        # 	cont "ROCK TUNNEL"

        # 	done


