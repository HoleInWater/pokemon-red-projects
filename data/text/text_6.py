class Z80_data_text_text_6:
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
        # LABEL: _ItemUseBallText00:
        # 	text "It dodged the"

        # 	line "thrown BALL!"

        # 

        # 	para "This #MON"

        # 	line "can't be caught!"

        # 	prompt

        # 

        # LABEL: _ItemUseBallText01:
        # 	text "You missed the"

        # 	line "#MON!"

        # 	prompt

        # 

        # LABEL: _ItemUseBallText02:
        # 	text "Darn! The #MON"

        # 	line "broke free!"

        # 	prompt

        # 

        # LABEL: _ItemUseBallText03:
        # 	text "Aww! It appeared"

        # 	line "to be caught! "

        # 	prompt

        # 

        # LABEL: _ItemUseBallText04:
        # 	text "Shoot! It was so"

        # 	line "close too!"

        # 	prompt

        # 

        # LABEL: _ItemUseBallText05:
        # 	text "All right!"

        # 	line "@"

        # 	text_ram wEnemyMonNick

        # 	text " was"

        # 	cont "caught!@"

        # 	text_end

        # 

        # LABEL: _ItemUseBallText07:
        # 	text_ram wBoxMonNicks

        # 	text " was"

        # 	line "transferred to"

        # 	cont "BILL's PC!"

        # 	prompt

        # 

        # LABEL: _ItemUseBallText08:
        # 	text_ram wBoxMonNicks

        # 	text " was"

        # 	line "transferred to"

        # 	cont "someone's PC!"

        # 	prompt

        # 

        # LABEL: _ItemUseBallText06:
        # 	text "New #DEX data"

        # 	line "will be added for"

        # 	cont "@"

        # 	text_ram wEnemyMonNick

        # 	text "!@"

        # 	text_end

        # 

        # LABEL: _SurfingGotOnText:
        # 	text "<PLAYER> got on"

        # 	line "@"

        # 	text_ram wNameBuffer

        # 	text "!"

        # 	prompt

        # 

        # LABEL: _SurfingNoPlaceToGetOffText:
        # 	text "There's no place"

        # 	line "to get off!"

        # 	prompt

        # 

        # LABEL: _VitaminStatRoseText:
        # 	text_ram wNameBuffer

        # 	text "'s"

        # 	line "@"

        # 	text_ram wStringBuffer

        # 	text " rose."

        # 	prompt

        # 

        # LABEL: _VitaminNoEffectText:
        # 	text "It won't have any"

        # 	line "effect."

        # 	prompt

        # 

        # LABEL: _ThrewBaitText:
        # 	text "<PLAYER> threw"

        # 	line "some BAIT."

        # 	done

        # 

        # LABEL: _ThrewRockText:
        # 	text "<PLAYER> threw a"

        # 	line "ROCK."

        # 	done

        # 

        # LABEL: _PlayedFluteNoEffectText:
        # 	text "Played the #"

        # 	line "FLUTE."

        # 

        # 	para "Now, that's a"

        # 	line "catchy tune!"

        # 	prompt

        # 

        # LABEL: _FluteWokeUpText:
        # 	text "All sleeping"

        # 	line "#MON woke up."

        # 	prompt

        # 

        # LABEL: _PlayedFluteHadEffectText:
        # 	text "<PLAYER> played the"

        # 	line "# FLUTE.@"

        # 	text_end

        # 

        # LABEL: _CoinCaseNumCoinsText:
        # 	text "Coins"

        # 	line "@"

        # 	text_bcd wPlayerCoins, 2 | LEADING_ZEROES | LEFT_ALIGN

        # 	text " "

        # 	prompt

        # 

        # LABEL: _ItemfinderFoundItemText:
        # 	text "Yes! ITEMFINDER"

        # 	line "indicates there's"

        # 	cont "an item nearby."

        # 	prompt

        # 

        # LABEL: _ItemfinderFoundNothingText:
        # 	text "Nope! ITEMFINDER"

        # 	line "isn't responding."

        # 	prompt

        # 

        # LABEL: _RaisePPWhichTechniqueText:
        # 	text "Raise PP of which"

        # 	line "technique?"

        # 	done

        # 

        # LABEL: _RestorePPWhichTechniqueText:
        # 	text "Restore PP of"

        # 	line "which technique?"

        # 	done

        # 

        # LABEL: _PPMaxedOutText:
        # 	text_ram wStringBuffer

        # 	text "'s PP"

        # 	line "is maxed out."

        # 	prompt

        # 

        # LABEL: _PPIncreasedText:
        # 	text_ram wStringBuffer

        # 	text "'s PP"

        # 	line "increased."

        # 	prompt

        # 

        # LABEL: _PPRestoredText:
        # 	text "PP was restored."

        # 	prompt

        # 

        # LABEL: _BootedUpTMText:
        # 	text "Booted up a TM!"

        # 	prompt

        # 

        # LABEL: _BootedUpHMText:
        # 	text "Booted up an HM!"

        # 	prompt

        # 

        # LABEL: _TeachMachineMoveText:
        # 	text "It contained"

        # 	line "@"

        # 	text_ram wStringBuffer

        # 	text "!"

        # 

        # 	para "Teach @"

        # 	text_ram wStringBuffer

        # 	text_start

        # 	line "to a #MON?"

        # 	done

        # 

        # LABEL: _MonCannotLearnMachineMoveText:
        # 	text_ram wNameBuffer

        # 	text " is not"

        # 	line "compatible with"

        # 	cont "@"

        # 	text_ram wStringBuffer

        # 	text "."

        # 

        # 	para "It can't learn"

        # 	line "@"

        # 	text_ram wStringBuffer

        # 	text "."

        # 	prompt

        # 

        # LABEL: _ItemUseNotTimeText:
        # 	text "OAK: <PLAYER>!"

        # 	line "This isn't the"

        # 	cont "time to use that! "

        # 	prompt

        # 

        # LABEL: _ItemUseNotYoursToUseText:
        # 	text "This isn't yours"

        # 	line "to use!"

        # 	prompt

        # 

        # LABEL: _ItemUseNoEffectText:
        # 	text "It won't have any"

        # 	line "effect."

        # 	prompt

        # 

        # LABEL: _ThrowBallAtTrainerMonText1:
        # 	text "The trainer"

        # 	line "blocked the BALL!"

        # 	prompt

        # 

        # LABEL: _ThrowBallAtTrainerMonText2:
        # 	text "Don't be a thief!"

        # 	prompt

        # 

        # LABEL: _NoCyclingAllowedHereText:
        # 	text "No cycling"

        # 	next "allowed here."

        # 	prompt

        # 

        # LABEL: _NoSurfingHereText:
        # 	text "No SURFing on"

        # 	line "@"

        # 	text_ram wNameBuffer

        # 	text " here!"

        # 	prompt

        # 

        # LABEL: _BoxFullCannotThrowBallText:
        # 	text "The #MON BOX"

        # 	line "is full! Can't"

        # 	cont "use that item!"

        # 	prompt


