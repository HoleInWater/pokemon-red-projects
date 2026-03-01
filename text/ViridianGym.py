class Z80_text_ViridianGym:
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
        # LABEL: _ViridianGymGiovanniPreBattleText:
        # 	text "Fwahahaha! This is"

        # 	line "my hideout!"

        # 

        # 	para "I planned to"

        # 	line "resurrect TEAM"

        # 	cont "ROCKET here!"

        # 

        # 	para "But, you have"

        # 	line "caught me again!"

        # 	cont "So be it! This"

        # 	cont "time, I'm not"

        # 	cont "holding back!"

        # 

        # 	para "Once more, you"

        # 	line "shall face"

        # 	cont "GIOVANNI, the"

        # 	cont "greatest trainer!"

        # 	done

        # 

        # LABEL: _ViridianGymGiovanniReceivedEarthBadgeText:
        # 	text "Ha!"

        # 	line "That was a truly"

        # 	cont "intense fight!"

        # 	cont "You have won!"

        # 	cont "As proof, here is"

        # 	cont "the EARTHBADGE!@"

        # 	text_end

        # 

        # LABEL: _ViridianGymGiovanniPostBattleAdviceText:
        # 	text "Having lost, I"

        # 	line "cannot face my"

        # 	cont "underlings!"

        # 	cont "TEAM ROCKET is"

        # 	cont "finished forever!"

        # 

        # 	para "I will dedicate my"

        # 	line "life to the study"

        # 	cont "of #MON!"

        # 

        # 	para "Let us meet again"

        # 	line "some day!"

        # 	cont "Farewell!@"

        # 	text_end

        # 

        # LABEL: _ViridianGymGiovanniEarthBadgeInfoText:
        # 	text "The EARTHBADGE"

        # 	line "makes #MON of"

        # 	cont "any level obey!"

        # 

        # 	para "It is evidence of"

        # 	line "your mastery as a"

        # 	cont "#MON trainer!"

        # 

        # 	para "With it, you can"

        # 	line "enter the #MON"

        # 	cont "LEAGUE!"

        # 

        # 	para "It is my gift for"

        # 	line "your #MON"

        # 	cont "LEAGUE challenge!"

        # 	done

        # 

        # LABEL: _ViridianGymGiovanniReceivedTM27Text:
        # 	text "<PLAYER> received"

        # 	line "TM27!@"

        # 	text_end

        # 

        # LABEL: _ViridianGymGiovanniTM27ExplanationText:
        # 	text_start

        # 

        # 	para "TM27 is FISSURE!"

        # 	line "It will take out"

        # 	cont "#MON with just"

        # 	cont "one hit!"

        # 

        # 	para "I made it when I"

        # 	line "ran the GYM here,"

        # 	cont "too long ago..."

        # 	done

        # 

        # LABEL: _ViridianGymGiovanniTM27NoRoomText:
        # 	text "You do not have"

        # 	line "space for this!"

        # 	done

        # 

        # LABEL: _ViridianGymCooltrainerM1BattleText:
        # 	text "Heh! You must be"

        # 	line "running out of"

        # 	cont "steam by now!"

        # 	done

        # 

        # LABEL: _ViridianGymCooltrainerM1EndBattleText:
        # 	text "I"

        # 	line "ran out of gas!"

        # 	prompt

        # 

        # LABEL: _ViridianGymCooltrainerM1AfterBattleText:
        # 	text "You need power to"

        # 	line "keep up with our"

        # 	cont "GYM LEADER!"

        # 	done

        # 

        # LABEL: _ViridianGymHiker1BattleText:
        # 	text "Rrrroar! I'm"

        # 	line "working myself"

        # 	cont "into a rage!"

        # 	done

        # 

        # LABEL: _ViridianGymHiker1EndBattleText:
        # 	text "Wargh!"

        # 	prompt

        # 

        # LABEL: _ViridianGymHiker1AfterBattleText:
        # 	text "I'm still not"

        # 	line "worthy!"

        # 	done

        # 

        # LABEL: _ViridianGymRocker1BattleText:
        # 	text "#MON and I, we"

        # 	line "make wonderful"

        # 	cont "music together!"

        # 	done

        # 

        # LABEL: _ViridianGymRocker1EndBattleText:
        # 	text "You are in"

        # 	line "perfect harmony!"

        # 	prompt

        # 

        # LABEL: _ViridianGymRocker1AfterBattleText:
        # 	text "Do you know the"

        # 	line "identity of our"

        # 	cont "GYM LEADER?"

        # 	done

        # 

        # LABEL: _ViridianGymHiker2BattleText:
        # 	text "Karate is the"

        # 	line "ultimate form of"

        # 	cont "martial arts!"

        # 	done

        # 

        # LABEL: _ViridianGymHiker2EndBattleText:
        # 	text "Atcho!"

        # 	prompt

        # 

        # LABEL: _ViridianGymHiker2AfterBattleText:
        # 	text "If my #MON"

        # 	line "were as good at"

        # 	cont "Karate as I..."

        # 	done

        # 

        # LABEL: _ViridianGymCooltrainerM2BattleText:
        # 	text "The truly talented"

        # 	line "win with style!"

        # 	done

        # 

        # LABEL: _ViridianGymCooltrainerM2EndBattleText:
        # 	text "I"

        # 	line "lost my grip!"

        # 	prompt

        # 

        # LABEL: _ViridianGymCooltrainerM2AfterBattleText:
        # 	text "The LEADER will"

        # 	line "scold me!"

        # 	done

        # 

        # LABEL: _ViridianGymHiker3BattleText:
        # 	text "I'm the KARATE"

        # 	line "KING! Your fate"

        # 	cont "rests with me!"

        # 	done

        # 

        # LABEL: _ViridianGymHiker3EndBattleText:
        # 	text "Ayah!"

        # 	prompt

        # 

        # LABEL: _ViridianGymHiker3AfterBattleText:
        # 	text "#MON LEAGUE?"

        # 	line "You? Don't get"

        # 	cont "cocky!"

        # 	done

        # 

        # LABEL: _ViridianGymRocker2BattleText:
        # 	text "Your #MON will"

        # 	line "cower at the"

        # 	cont "crack of my whip!"

        # 	done

        # 

        # LABEL: _ViridianGymRocker2EndBattleText:
        # 	text "Yowch!"

        # 	line "Whiplash!"

        # 	prompt

        # 

        # LABEL: _ViridianGymRocker2AfterBattleText:
        # 	text "Wait! I was just"

        # 	line "careless!"

        # 	done

        # 

        # LABEL: _ViridianGymCooltrainerM3BattleText:
        # 	text "VIRIDIAN GYM was"

        # 	line "closed for a long"

        # 	cont "time, but now our"

        # 	cont "LEADER is back!"

        # 	done

        # 

        # LABEL: _ViridianGymCooltrainerM3EndBattleText:
        # 	text "I"

        # 	line "was beaten?"

        # 	prompt

        # 

        # LABEL: _ViridianGymCooltrainerM3AfterBattleText:
        # 	text "You can go onto"

        # 	line "#MON LEAGUE"

        # 	cont "only by defeating"

        # 	cont "our GYM LEADER!"

        # 	done

        # 

        # LABEL: _ViridianGymGuidePreBattleText:
        # 	text "Yo! Champ in"

        # 	line "making!"

        # 

        # 	para "Even I don't know"

        # 	line "VIRIDIAN LEADER's"

        # 	cont "identity!"

        # 

        # 	para "This will be the"

        # 	line "toughest of all"

        # 	cont "the GYM LEADERs!"

        # 

        # 	para "I heard that the"

        # 	line "trainers here"

        # 	cont "like ground-type"

        # 	cont "#MON!"

        # 	done

        # 

        # LABEL: _ViridianGymGuidePostBattleText:
        # 	text "Blow me away!"

        # 	line "GIOVANNI was the"

        # 	cont "GYM LEADER here?"

        # 	done


