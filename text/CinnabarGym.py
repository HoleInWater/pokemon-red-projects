class Z80_text_CinnabarGym:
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
        # LABEL: _CinnabarGymBlainePreBattleText:
        # 	text "Hah!"

        # 

        # 	para "I am BLAINE! I"

        # 	line "am the LEADER of"

        # 	cont "CINNABAR GYM!"

        # 

        # 	para "My fiery #MON"

        # 	line "will incinerate"

        # 	cont "all challengers!"

        # 

        # 	para "Hah! You better"

        # 	line "have BURN HEAL!"

        # 	done

        # 

        # LABEL: _CinnabarGymBlaineReceivedVolcanoBadgeText:
        # 	text "I have"

        # 	line "burnt out!"

        # 

        # 	para "You have earned"

        # 	line "the VOLCANOBADGE!@"

        # 	text_end

        # 

        # LABEL: _CinnabarGymBlainePostBattleAdviceText:
        # 	text "FIRE BLAST is the"

        # 	line "ultimate fire"

        # 	cont "technique!"

        # 

        # 	para "Don't waste it on"

        # 	line "water #MON!"

        # 	done

        # 

        # LABEL: _CinnabarGymBlaineVolcanoBadgeInfoText:
        # 	text "Hah!"

        # 

        # 	para "The VOLCANOBADGE"

        # 	line "heightens the"

        # 	cont "SPECIAL abilities"

        # 	cont "of your #MON!"

        # 

        # 	para "Here, you can"

        # 	line "have this too!"

        # 	done

        # 

        # LABEL: _CinnabarGymBlaineReceivedTM38Text:
        # 	text "<PLAYER> received"

        # 	line "@"

        # 	text_ram wStringBuffer

        # 	text "!@"

        # 	text_end

        # 

        # LABEL: _CinnabarGymBlaineTM38ExplanationText:
        # 	text_start

        # 

        # 	para "TM38 contains"

        # 	line "FIRE BLAST!"

        # 

        # 	para "Teach it to fire-"

        # 	line "type #MON!"

        # 

        # 	para "CHARMELEON or"

        # 	line "PONYTA would be"

        # 	cont "good bets!"

        # 	done

        # 

        # LABEL: _CinnabarGymBlaineTM38NoRoomText:
        # 	text "Make room for my"

        # 	line "gift!"

        # 	done

        # 

        # LABEL: _CinnabarGymSuperNerd1BattleText:
        # 	text "Do you know how"

        # 	line "hot #MON fire"

        # 	cont "breath can get?"

        # 	done

        # 

        # LABEL: _CinnabarGymSuperNerd1EndBattleText:
        # 	text "Yow!"

        # 	line "Hot, hot, hot!"

        # 	prompt

        # 

        # LABEL: _CinnabarGymSuperNerd1AfterBattleText:
        # 	text "Fire, or to be"

        # 	line "more precise,"

        # 	cont "combustion..."

        # 

        # 	para "Blah, blah, blah,"

        # 	line "blah..."

        # 	done

        # 

        # LABEL: _CinnabarGymSuperNerd2BattleText:
        # 	text "I was a thief, but"

        # 	line "I became straight"

        # 	cont "as a trainer!"

        # 	done

        # 

        # LABEL: _CinnabarGymSuperNerd2EndBattleText:
        # 	text "I"

        # 	line "surrender!"

        # 	prompt

        # 

        # LABEL: _CinnabarGymSuperNerd2AfterBattleText:
        # 	text "I can't help"

        # 	line "stealing other"

        # 	cont "people's #MON!"

        # 	done

        # 

        # LABEL: _CinnabarGymSuperNerd3BattleText:
        # 	text "You can't win!"

        # 	line "I have studied"

        # 	cont "#MON totally!"

        # 	done

        # 

        # LABEL: _CinnabarGymSuperNerd3EndBattleText:
        # 	text "Waah!"

        # 	line "My studies!"

        # 	prompt

        # 

        # LABEL: _CinnabarGymSuperNerd3AfterBattleText:
        # 	text "My theories are"

        # 	line "too complicated"

        # 	cont "for you!"

        # 	done

        # 

        # LABEL: _CinnabarGymSuperNerd4BattleText:
        # 	text "I just like using"

        # 	line "fire #MON!"

        # 	done

        # 

        # LABEL: _CinnabarGymSuperNerd4EndBattleText:
        # 	text "Too hot"

        # 	line "to handle!"

        # 	prompt

        # 

        # LABEL: _CinnabarGymSuperNerd4AfterBattleText:
        # 	text "I wish there was"

        # 	line "a thief #MON!"

        # 	cont "I'd use that!"

        # 	done

        # 

        # LABEL: _CinnabarGymSuperNerd5BattleText:
        # 	text "I know why BLAINE"

        # 	line "became a trainer!"

        # 	done

        # 

        # LABEL: _CinnabarGymSuperNerd5EndBattleText:
        # 	text "Ow!"

        # 	prompt

        # 

        # LABEL: _CinnabarGymSuperNerd5AfterBattleText:
        # 	text "BLAINE was lost"

        # 	line "in the mountains"

        # 	cont "when a fiery bird"

        # 	cont "#MON appeared."

        # 

        # 	para "Its light enabled"

        # 	line "BLAINE to find"

        # 	cont "his way down!"

        # 	done

        # 

        # LABEL: _CinnabarGymSuperNerd6BattleText:
        # 	text "I've been to many"

        # 	line "GYMs, but this is"

        # 	cont "my favorite!"

        # 	done

        # 

        # LABEL: _CinnabarGymSuperNerd6EndBattleText:
        # 	text "Yowza!"

        # 	line "Too hot!"

        # 	prompt

        # 

        # LABEL: _CinnabarGymSuperNerd6AfterBattleText:
        # 	text "Us fire #MON"

        # 	line "fans like PONYTA"

        # 	cont "and NINETALES!"

        # 	done

        # 

        # LABEL: _CinnabarGymSuperNerd7BattleText:
        # 	text "Fire is weak"

        # 	line "against H2O!"

        # 	done

        # 

        # LABEL: _CinnabarGymSuperNerd7EndBattleText:
        # 	text "Oh!"

        # 	line "Snuffed out!"

        # 	prompt

        # 

        # LABEL: _CinnabarGymSuperNerd7AfterBattleText:
        # 	text "Water beats fire!"

        # 	line "But, fire melts"

        # 	cont "ice #MON!"

        # 	done

        # 

        # LABEL: _CinnabarGymGymGuideChampInMakingText:
        # 	text "Yo! Champ in"

        # 	line "making!"

        # 

        # 	para "The hot-headed"

        # 	line "BLAINE is a fire"

        # 	cont "#MON pro!"

        # 

        # 	para "Douse his spirits"

        # 	line "with water!"

        # 

        # 	para "You better take"

        # 	line "some BURN HEALs!"

        # 	done

        # 

        # LABEL: _CinnabarGymGymGuideBeatBlaineText:
        # 	text "<PLAYER>! You beat"

        # 	line "that fire brand!"

        # 	done


