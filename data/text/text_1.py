class Z80_data_text_text_1:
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
        # LABEL: _CardKeySuccessText1:
        # 	text "Bingo!@"

        # 	text_end

        # 

        # LABEL: _CardKeySuccessText2:
        # 	text_start

        # 	line "The CARD KEY"

        # 	cont "opened the door!"

        # 	done

        # 

        # LABEL: _CardKeyFailText:
        # 	text "Darn! It needs a"

        # 	line "CARD KEY!"

        # 	done

        # 

        # LABEL: _TrainerNameText:
        # 	text_ram wNameBuffer

        # 	text ": @"

        # 	text_end

        # 

        # LABEL: _NoNibbleText:
        # 	text "Not even a nibble!"

        # 	prompt

        # 

        # LABEL: _NothingHereText:
        # 	text "Looks like there's"

        # 	line "nothing here."

        # 	prompt

        # 

        # LABEL: _ItsABiteText:
        # 	text "Oh!"

        # 	line "It's a bite!"

        # 	prompt

        # 

        # LABEL: _ExclamationText:
        # 	text "!"

        # 	done

        # 

        # LABEL: _GroundRoseText:
        # 	text "Ground rose up"

        # 	line "somewhere!"

        # 	done

        # 

        # LABEL: _BoulderText:
        # 	text "This requires"

        # 	line "STRENGTH to move!"

        # 	done

        # 

        # LABEL: _MartSignText:
        # 	text "All your item"

        # 	line "needs fulfilled!"

        # 	cont "#MON MART"

        # 	done

        # 

        # LABEL: _PokeCenterSignText:
        # 	text "Heal Your #MON!"

        # 	line "#MON CENTER"

        # 	done

        # 

        # LABEL: _FoundItemText:
        # 	text "<PLAYER> found"

        # 	line "@"

        # 	text_ram wStringBuffer

        # 	text "!@"

        # 	text_end

        # 

        # LABEL: _NoMoreRoomForItemText:
        # 	text "No more room for"

        # 	line "items!"

        # 	done

        # 

        # LABEL: _OaksAideHiText:
        # 	text "Hi! Remember me?"

        # 	line "I'm PROF.OAK's"

        # 	cont "AIDE!"

        # 

        # 	para "If you caught @"

        # 	text_decimal hOaksAideRequirement, 1, 3

        # 	text_start

        # 	line "kinds of #MON,"

        # 	cont "I'm supposed to"

        # 	cont "give you an"

        # 	cont "@"

        # 	text_ram wOaksAideRewardItemName

        # 	text "!"

        # 

        # 	para "So, <PLAYER>! Have"

        # 	line "you caught at"

        # 	cont "least @"

        # 	text_decimal hOaksAideRequirement, 1, 3

        # 	text " kinds of"

        # 	cont "#MON?"

        # 	done

        # 

        # LABEL: _OaksAideUhOhText:
        # 	text "Let's see..."

        # 	line "Uh-oh! You have"

        # 	cont "caught only @"

        # 	text_decimal hOaksAideNumMonsOwned, 1, 3

        # 	text_start

        # 	cont "kinds of #MON!"

        # 

        # 	para "You need @"

        # 	text_decimal hOaksAideRequirement, 1, 3

        # 	text " kinds"

        # 	line "if you want the"

        # 	cont "@"

        # 	text_ram wOaksAideRewardItemName

        # 	text "."

        # 	done

        # 

        # LABEL: _OaksAideComeBackText:
        # 	text "Oh. I see."

        # 

        # 	para "When you get @"

        # 	text_decimal hOaksAideRequirement, 1, 3

        # 	text_start

        # 	line "kinds, come back"

        # 	cont "for @"

        # 	text_ram wOaksAideRewardItemName

        # 	text "."

        # 	done

        # 

        # LABEL: _OaksAideHereYouGoText:
        # 	text "Great! You have"

        # 	line "caught @"

        # 	text_decimal hOaksAideNumMonsOwned, 1, 3

        # 	text " kinds "

        # 	cont "of #MON!"

        # 	cont "Congratulations!"

        # 

        # 	para "Here you go!"

        # 	prompt

        # 

        # LABEL: _OaksAideGotItemText:
        # 	text "<PLAYER> got the"

        # 	line "@"

        # 	text_ram wOaksAideRewardItemName

        # 	text "!@"

        # 	text_end

        # 

        # LABEL: _OaksAideNoRoomText:
        # 	text "Oh! I see you"

        # 	line "don't have any"

        # 	cont "room for the"

        # 	cont "@"

        # 	text_ram wOaksAideRewardItemName

        # 	text "."

        # 	done


