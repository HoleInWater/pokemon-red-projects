class Z80_text_Route17:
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
        # LABEL: _Route17Biker1BattleText:
        # 	text "There's no money"

        # 	line "in fighting kids!"

        # 	done

        # 

        # LABEL: _Route17Biker1EndBattleText:
        # 	text "Burned"

        # 	line "out!"

        # 	prompt

        # 

        # LABEL: _Route17Biker1AfterBattleText:
        # 	text "Good stuff is"

        # 	line "lying around on"

        # 	cont "CYCLING ROAD!"

        # 	done

        # 

        # LABEL: _Route17Biker2BattleText:
        # 	text "What do you want,"

        # 	line "kiddo?"

        # 	done

        # 

        # LABEL: _Route17Biker2EndBattleText:
        # 	text "Whoo!"

        # 	prompt

        # 

        # LABEL: _Route17Biker2AfterBattleText:
        # 	text "I could belly-"

        # 	line "bump you outta"

        # 	cont "here!"

        # 	done

        # 

        # LABEL: _Route17Biker3BattleText:
        # 	text "You heading to"

        # 	line "FUCHSIA?"

        # 	done

        # 

        # LABEL: _Route17Biker3EndBattleText:
        # 	text "Crash and"

        # 	line "burn!"

        # 	prompt

        # 

        # LABEL: _Route17Biker3AfterBattleText:
        # 	text "I love racing"

        # 	line "downhill!"

        # 	done

        # 

        # LABEL: _Route17Biker4BattleText:
        # 	text "We're BIKERs!"

        # 	line "Highway stars!"

        # 	done

        # 

        # LABEL: _Route17Biker4EndBattleText:
        # 	text "Smoked!"

        # 	prompt

        # 

        # LABEL: _Route17Biker4AfterBattleText:
        # 	text "Are you looking"

        # 	line "for adventure?"

        # 	done

        # 

        # LABEL: _Route17Biker5BattleText:
        # 	text "Let VOLTORB"

        # 	line "electrify you!"

        # 	done

        # 

        # LABEL: _Route17Biker5EndBattleText:
        # 	text "Grounded"

        # 	line "out!"

        # 	prompt

        # 

        # LABEL: _Route17Biker5AfterBattleText:
        # 	text "I got my VOLTORB"

        # 	line "at the abandoned"

        # 	cont "POWER PLANT."

        # 	done

        # 

        # LABEL: _Route17Biker6BattleText:
        # 	text "My #MON won't"

        # 	line "evolve! Why?"

        # 	done

        # 

        # LABEL: _Route17Biker6EndBattleText:
        # 	text "Why,"

        # 	line "you!"

        # 	prompt

        # 

        # LABEL: _Route17Biker6AfterBattleText:
        # 	text "Maybe some #MON"

        # 	line "need element"

        # 	cont "STONEs to evolve."

        # 	done

        # 

        # LABEL: _Route17Biker7BattleText:
        # 	text "I need a little"

        # 	line "exercise!"

        # 	done

        # 

        # LABEL: _Route17Biker7EndBattleText:
        # 	text "Whew!"

        # 	line "Good workout!"

        # 	prompt

        # 

        # LABEL: _Route17Biker7AfterBattleText:
        # 	text "I'm sure I lost"

        # 	line "weight there!"

        # 	done

        # 

        # LABEL: _Route17Biker8BattleText:
        # 	text "Be a rebel!"

        # 	done

        # 

        # LABEL: _Route17Biker8EndBattleText:
        # 	text "Aaaargh!"

        # 	prompt

        # 

        # LABEL: _Route17Biker8AfterBattleText:
        # 	text "Be ready to fight"

        # 	line "for your beliefs!"

        # 	done

        # 

        # LABEL: _Route17Biker9BattleText:
        # 	text "Nice BIKE!"

        # 	line "How's it handle?"

        # 	done

        # 

        # LABEL: _Route17Biker9EndBattleText:
        # 	text "Shoot!"

        # 	prompt

        # 

        # LABEL: _Route17Biker9AfterBattleText:
        # 	text "The slope makes"

        # 	line "it hard to steer!"

        # 	done

        # 

        # LABEL: _Route17Biker10BattleText:
        # 	text "Get lost kid!"

        # 	line "I'm bushed!"

        # 	done

        # 

        # LABEL: _Route17Biker10EndBattleText:
        # 	text "Are you"

        # 	line "satisfied?"

        # 	prompt

        # 

        # LABEL: _Route17Biker10AfterBattleText:
        # 	text "I need to catch"

        # 	line "a few Zs!"

        # 	done

        # 

        # LABEL: _Route17NoticeSign1Text:
        # 	text "It's a notice!"

        # 

        # 	para "Watch out for"

        # 	line "discarded items!"

        # 	done

        # 

        # LABEL: _Route17TrainerTips1Text:
        # 	text "TRAINER TIPS"

        # 

        # 	para "All #MON are"

        # 	line "unique."

        # 

        # 	para "Even #MON of"

        # 	line "the same type and"

        # 	cont "level grow at"

        # 	cont "different rates."

        # 	done

        # 

        # LABEL: _Route17TrainerTips2Text:
        # 	text "TRAINER TIPS"

        # 

        # 	para "Press the A or B"

        # 	line "Button to stay in"

        # 	cont "place while on a"

        # 	cont "slope."

        # 	done

        # 

        # LABEL: _Route17SignText:
        # 	text "ROUTE 17"

        # 	line "CELADON CITY -"

        # 	cont "FUCHSIA CITY"

        # 	done

        # 

        # LABEL: _Route17NoticeSign2Text:
        # 	text "It's a notice!"

        # 

        # 	para "Don't throw the"

        # 	line "game, throw #"

        # 	cont "BALLs instead!"

        # 	done

        # 

        # LABEL: _Route17CyclingRoadEndsSignText:
        # 	text "CYCLING ROAD"

        # 	line "Slope ends here!"

        # 	done


