class Z80_text_GameCorner:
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
        # LABEL: _GameCornerBeauty1Text:
        # 	text "Welcome!"

        # 

        # 	para "You can exchange"

        # 	line "your coins for"

        # 	cont "fabulous prizes"

        # 	cont "next door."

        # 	done

        # 

        # LABEL: _GameCornerClerk1DoYouNeedSomeGameCoinsText:
        # 	text "Welcome to ROCKET"

        # 	line "GAME CORNER!"

        # 

        # 	para "Do you need some"

        # 	line "game coins?"

        # 

        # 	para "It's ¥1000 for 50"

        # 	line "coins. Would you"

        # 	cont "like some?"

        # 	done

        # 

        # LABEL: _GameCornerClerk1ThanksHereAre50CoinsText:
        # 	text "Thanks! Here are"

        # 	line "your 50 coins!"

        # 	done

        # 

        # LABEL: _GameCornerClerk1PleaseComePlaySometimeText:
        # 	text "No? Please come"

        # 	line "play sometime!"

        # 	done

        # 

        # LABEL: _GameCornerClerk1CantAffordTheCoinsText:
        # 	text "You can't afford"

        # 	line "the coins!"

        # 	done

        # 

        # LABEL: _GameCornerClerk1CoinCaseIsFullText:
        # 	text "Oops! Your COIN"

        # 	line "CASE is full."

        # 	done

        # 

        # LABEL: _GameCornerClerk1DontHaveCoinCaseText:
        # 	text "You don't have a"

        # 	line "COIN CASE!"

        # 	done

        # 

        # LABEL: _GameCornerMiddleAgedMan1Text:
        # 	text "Keep this quiet."

        # 

        # 	para "It's rumored that"

        # 	line "this place is run"

        # 	cont "by TEAM ROCKET."

        # 	done

        # 

        # LABEL: _GameCornerBeauty2Text:
        # 	text "I think these"

        # 	line "machines have"

        # 	cont "different odds."

        # 	done

        # 

        # LABEL: _GameCornerFishingGuruWantToPlayText:
        # 	text "Kid, do you want"

        # 	line "to play?"

        # 	prompt

        # 

        # LABEL: _GameCornerFishingGuruReceived10CoinsText:
        # 	text "<PLAYER> received"

        # 	line "10 coins!@"

        # 	text_end

        # 

        # LABEL: _GameCornerFishingGuruDontNeedMyCoinsText:
        # 	text "You don't need my"

        # 	line "coins!"

        # 	done

        # 

        # LABEL: _GameCornerFishingGuruWinsComeAndGoText:
        # 	text "Wins seem to come"

        # 	line "and go."

        # 	done

        # 

        # LABEL: _GameCornerMiddleAgedWomanText:
        # 	text "I'm having a"

        # 	line "wonderful time!"

        # 	done

        # 

        # LABEL: _GameCornerGymGuideChampInMakingText:
        # 	text "Hey!"

        # 

        # 	para "You have better"

        # 	line "things to do,"

        # 	cont "champ in making!"

        # 

        # 	para "CELADON GYM's"

        # 	line "LEADER is ERIKA!"

        # 	cont "She uses grass-"

        # 	cont "type #MON!"

        # 

        # 	para "She might appear"

        # 	line "docile, but don't"

        # 	cont "be fooled!"

        # 	done

        # 

        # LABEL: _GameCornerGymGuideTheyOfferRarePokemonText:
        # 	text "They offer rare"

        # 	line "#MON that can"

        # 	cont "be exchanged for"

        # 	cont "your coins."

        # 

        # 	para "But, I just can't"

        # 	line "seem to win!"

        # 	done

        # 

        # LABEL: _GameCornerGamblerText:
        # 	text "Games are scary!"

        # 	line "It's so easy to"

        # 	cont "get hooked!"

        # 	done

        # 

        # LABEL: _GameCornerClerk2WantSomeCoinsText:
        # 	text "What's up? Want"

        # 	line "some coins?"

        # 	prompt

        # 

        # LABEL: _GameCornerClerk2Received20CoinsText:
        # 	text "<PLAYER> received"

        # 	line "20 coins!@"

        # 	text_end

        # 

        # LABEL: _GameCornerClerk2YouHaveLotsOfCoinsText:
        # 	text "You have lots of"

        # 	line "coins!"

        # 	done

        # 

        # LABEL: _GameCornerClerk2INeedMoreCoinsText:
        # 	text "Darn! I need more"

        # 	line "coins for the"

        # 	cont "#MON I want!"

        # 	done

        # 

        # LABEL: _GameCornerGentlemanThrowingMeOffText:
        # 	text "Hey, what? You're"

        # 	line "throwing me off!"

        # 	cont "Here are some"

        # 	cont "coins, shoo!"

        # 	prompt

        # 

        # LABEL: _GameCornerGentlemanReceived20CoinsText:
        # 	text "<PLAYER> received"

        # 	line "20 coins!@"

        # 	text_end

        # 

        # LABEL: _GameCornerGentlemanYouGotYourOwnCoinsText:
        # 	text "You've got your"

        # 	line "own coins!"

        # 	done

        # 

        # LABEL: _GameCornerGentlemanCloselyWatchTheReelsText:
        # 	text "The trick is to"

        # 	line "watch the reels"

        # 	cont "closely!"

        # 	done

        # 

        # LABEL: _GameCornerRocketImGuardingThisPosterText:
        # 	text "I'm guarding this"

        # 	line "poster!"

        # 	cont "Go away, or else!"

        # 	done

        # 

        # LABEL: _GameCornerRocketBattleEndText:
        # 	text "Dang!"

        # 	prompt

        # 

        # LABEL: _GameCornerRocketAfterBattleText:
        # 	text "Our hideout might"

        # 	line "be discovered! I"

        # 	cont "better tell BOSS!"

        # 	done

        # 

        # LABEL: _GameCornerPosterSwitchBehindPosterText:
        # 	text "Hey!"

        # 

        # 	para "A switch behind"

        # 	line "the poster!?"

        # 	cont "Let's push it!@"

        # 	text_end

        # 

        # LABEL: _GameCornerOopsForgotCoinCaseText:
        # 	text "Oops! Forgot the"

        # 	line "COIN CASE!"

        # 	done


