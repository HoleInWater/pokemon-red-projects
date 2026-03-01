class Z80_text_FuchsiaGym_2:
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
        # LABEL: _FuchsiaGymKogaPostBattleAdviceText:
        # 	text "When afflicted by"

        # 	line "TOXIC, #MON"

        # 	cont "suffer more and"

        # 	cont "more as battle"

        # 	cont "progresses!"

        # 

        # 	para "It will surely"

        # 	line "terrorize foes!"

        # 	done

        # 

        # LABEL: _FuchsiaGymKogaSoulBadgeInfoText:
        # 	text "Now that you have"

        # 	line "the SOULBADGE,"

        # 	cont "the DEFENSE of"

        # 	cont "your #MON"

        # 	cont "increases!"

        # 

        # 	para "It also lets you"

        # 	line "SURF outside of"

        # 	cont "battle!"

        # 

        # 	para "Ah! Take this"

        # 	line "too!"

        # 	done

        # 

        # LABEL: _FuchsiaGymKogaReceivedTM06Text:
        # 	text "<PLAYER> received"

        # 	line "@"

        # 	text_ram wStringBuffer

        # 	text "!@"

        # 	text_end

        # 

        # LABEL: _FuchsiaGymKogaTM06ExplanationText:
        # 	text_start

        # 	para "TM06 contains"

        # 	line "TOXIC!"

        # 

        # 	para "It is a secret"

        # 	line "technique over"

        # 	cont "400 years old!"

        # 	done

        # 

        # LABEL: _FuchsiaGymKogaTM06NoRoomText:
        # 	text "Make space for"

        # 	line "this, child!"

        # 	done

        # 

        # LABEL: _FuchsiaGymRocker1BattleText:
        # 	text "Strength isn't"

        # 	line "the key for"

        # 	cont "#MON!"

        # 

        # 	para "It's strategy!"

        # 

        # 	para "I'll show you how"

        # 	line "strategy can beat"

        # 	cont "brute strength!"

        # 	done

        # 

        # LABEL: _FuchsiaGymRocker1EndBattleText:
        # 	text "What?"

        # 	line "Extraordinary!"

        # 	prompt

        # 

        # LABEL: _FuchsiaGymRocker1AfterBattleText:
        # 	text "So, you mix brawn"

        # 	line "with brains?"

        # 	cont "Good strategy!"

        # 	done

        # 

        # LABEL: _FuchsiaGymRocker2BattleText:
        # 	text "I wanted to become"

        # 	line "a ninja, so I"

        # 	cont "joined this GYM!"

        # 	done

        # 

        # LABEL: _FuchsiaGymRocker2EndBattleText:
        # 	text "I'm done"

        # 	line "for!"

        # 	prompt

        # 

        # LABEL: _FuchsiaGymRocker2AfterBattleText:
        # 	text "I will keep on"

        # 	line "training under"

        # 	cont "KOGA, my ninja"

        # 	cont "master!"

        # 	done

        # 

        # LABEL: _FuchsiaGymRocker3BattleText:
        # 	text "Let's see you"

        # 	line "beat my special"

        # 	cont "techniques!"

        # 	done

        # 

        # LABEL: _FuchsiaGymRocker3EndBattleText:
        # 	text "You"

        # 	line "had me fooled!"

        # 	prompt

        # 

        # LABEL: _FuchsiaGymRocker3AfterBattleText:
        # 	text "I like poison and"

        # 	line "sleep techniques,"

        # 	cont "as they linger"

        # 	cont "after battle!"

        # 	done

        # 

        # LABEL: _FuchsiaGymRocker4BattleText:
        # 	text "Stop right there!"

        # 

        # 	para "Our invisible"

        # 	line "walls have you"

        # 	cont "frustrated?"

        # 	done

        # 

        # LABEL: _FuchsiaGymRocker4EndBattleText:
        # 	text "Whoa!"

        # 	line "He's got it!"

        # 	prompt

        # 

        # LABEL: _FuchsiaGymRocker4AfterBattleText:
        # 	text "You impressed me!"

        # 	line "Here's a hint!"

        # 

        # 	para "Look very closely"

        # 	line "for gaps in the"

        # 	cont "invisible walls!"

        # 	done

        # 

        # LABEL: _FuchsiaGymRocker5BattleText:
        # 	text "I also study the"

        # 	line "way of the ninja"

        # 	cont "with master KOGA!"

        # 

        # 	para "Ninja have a long"

        # 	line "history of using"

        # 	cont "animals!"

        # 	done

        # 

        # LABEL: _FuchsiaGymRocker5EndBattleText:
        # 	text "Awoo!"

        # 	prompt

        # 

        # LABEL: _FuchsiaGymRocker5AfterBattleText:
        # 	text "I still have much"

        # 	line "to learn!"

        # 	done

        # 

        # LABEL: _FuchsiaGymRocker6BattleText:
        # 	text "Master KOGA comes"

        # 	line "from a long line"

        # 	cont "of ninjas!"

        # 

        # 	para "What did you"

        # 	line "descend from?"

        # 	done

        # 

        # LABEL: _FuchsiaGymRocker6EndBattleText:
        # 	text "Dropped"

        # 	line "my balls!"

        # 	prompt

        # 

        # LABEL: _FuchsiaGymRocker6AfterBattleText:
        # 	text "Where there is"

        # 	line "light, there is"

        # 	cont "shadow!"

        # 

        # 	para "Light and shadow!"

        # 	line "Which do you"

        # 	cont "choose?"

        # 	done

        # 

        # LABEL: _FuchsiaGymGymGuideChampInMakingText:
        # 	text "Yo! Champ in"

        # 	line "making!"

        # 

        # 	para "FUCHSIA GYM is"

        # 	line "riddled with"

        # 	cont "invisible walls!"

        # 

        # 	para "KOGA might appear"

        # 	line "close, but he's"

        # 	cont "blocked off!"

        # 

        # 	para "You have to find"

        # 	line "gaps in the walls"

        # 	cont "to reach him!"

        # 	done

        # 

        # LABEL: _FuchsiaGymGymGuideBeatKogaText:
        # 	text "It's amazing how"

        # 	line "ninja can terrify"

        # 	cont "even now!"

        # 	done


