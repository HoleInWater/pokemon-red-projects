class Z80_text_Route8:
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
        # LABEL: _Route8SuperNerd1BattleText:
        # 	text "You look good at"

        # 	line "#MON, but"

        # 	cont "how's your chem?"

        # 	done

        # 

        # LABEL: _Route8SuperNerd1EndBattleText:
        # 	text "Ow!"

        # 	line "Meltdown!"

        # 	prompt

        # 

        # LABEL: _Route8SuperNerd1AfterBattleText:
        # 	text "I am better at"

        # 	line "school than this!"

        # 	done

        # 

        # LABEL: _Route8Gambler1BattleText:
        # 	text "All right! Let's"

        # 	line "roll the dice!"

        # 	done

        # 

        # LABEL: _Route8Gambler1EndBattleText:
        # 	text "Drat!"

        # 	line "Came up short!"

        # 	prompt

        # 

        # LABEL: _Route8Gambler1AfterBattleText:
        # 	text "Lady Luck's not"

        # 	line "with me today!"

        # 	done

        # 

        # LABEL: _Route8SuperNerd2BattleText:
        # 	text "You need strategy"

        # 	line "to win at this!"

        # 	done

        # 

        # LABEL: _Route8SuperNerd2EndBattleText:
        # 	text "It's"

        # 	line "not logical!"

        # 	prompt

        # 

        # LABEL: _Route8SuperNerd2AfterBattleText:
        # 	text "Go with GRIMER"

        # 	line "first...and..."

        # 	cont "...and...then..."

        # 	done

        # 

        # LABEL: _Route8CooltrainerF1BattleText:
        # 	text "I like NIDORAN, so"

        # 	line "I collect them!"

        # 	done

        # 

        # LABEL: _Route8CooltrainerF1EndBattleText:
        # 	text "Why? Why??"

        # 	prompt

        # 

        # LABEL: _Route8CooltrainerF1AfterBattleText:
        # 	text "When #MON grow"

        # 	line "up they get ugly!"

        # 	cont "They shouldn't"

        # 	cont "evolve!"

        # 	done

        # 

        # LABEL: _Route8SuperNerd3BattleText:
        # 	text "School is fun, but"

        # 	line "so are #MON."

        # 	done

        # 

        # LABEL: _Route8SuperNerd3EndBattleText:
        # 	text "I'll"

        # 	line "stay with school."

        # 	prompt

        # 

        # LABEL: _Route8SuperNerd3AfterBattleText:
        # 	text "We're stuck here"

        # 	line "because of the"

        # 	cont "gates at SAFFRON."

        # 	done

        # 

        # LABEL: _Route8CooltrainerF2BattleText:
        # 	text "MEOWTH is so cute,"

        # 	line "meow, meow, meow!"

        # 	done

        # 

        # LABEL: _Route8CooltrainerF2EndBattleText:
        # 	text "Meow!"

        # 	prompt

        # 

        # LABEL: _Route8CooltrainerF2AfterBattleText:
        # 	text "I think PIDGEY"

        # 	line "and RATTATA"

        # 	cont "are cute too!"

        # 	done

        # 

        # LABEL: _Route8CooltrainerF3BattleText:
        # 	text "We must look"

        # 	line "silly standing"

        # 	cont "here like this!"

        # 	done

        # 

        # LABEL: _Route8CooltrainerF3EndBattleText:
        # 	text "Look what"

        # 	line "you did!"

        # 	prompt

        # 

        # LABEL: _Route8CooltrainerF3AfterBattleText:
        # 	text "SAFFRON's gate"

        # 	line "keeper won't let"

        # 	cont "us through."

        # 	cont "He's so mean!"

        # 	done

        # 

        # LABEL: _Route8Gambler2BattleText:
        # 	text "I'm a rambling,"

        # 	line "gambling dude!"

        # 	done

        # 

        # LABEL: _Route8Gambler2EndBattleText:
        # 	text "Missed"

        # 	line "the big score!"

        # 	prompt

        # 

        # LABEL: _Route8Gambler2AfterBattleText:
        # 	text "Gambling and"

        # 	line "#MON are like"

        # 	cont "eating peanuts!"

        # 	cont "Just can't stop!"

        # 	done

        # 

        # LABEL: _Route8CooltrainerF4BattleText:
        # 	text "What's a cute,"

        # 	line "round and fluffy"

        # 	cont "#MON?"

        # 	done

        # 

        # LABEL: _Route8CooltrainerF4EndBattleText:
        # 	text "Stop!"

        # 

        # 	para "Don't be so mean"

        # 	line "to my CLEFAIRY!"

        # 	prompt

        # 

        # LABEL: _Route8CooltrainerF4AfterBattleText:
        # 	text "I heard that"

        # 	line "CLEFAIRY evolves"

        # 	cont "when it's exposed"

        # 	cont "to a MOON STONE."

        # 	done

        # 

        # LABEL: _Route8UndergroundSignText:
        # 	text "UNDERGROUND PATH"

        # 	line "CELADON CITY -"

        # 	cont "LAVENDER TOWN"

        # 	done


