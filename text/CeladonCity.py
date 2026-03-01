class Z80_text_CeladonCity:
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
        # LABEL: _CeladonCityLittleGirlText:
        # 	text "I got my KOFFING"

        # 	line "in CINNABAR!"

        # 

        # 	para "It's nice, but it"

        # 	line "breathes poison"

        # 	cont "when it's angry!"

        # 	done

        # 

        # LABEL: _CeladonCityGramps1Text:
        # 	text "Heheh! This GYM"

        # 	line "is great! It's"

        # 	cont "full of women!"

        # 	done

        # 

        # LABEL: _CeladonCityGirlText:
        # 	text "The GAME CORNER"

        # 	line "is bad for our"

        # 	cont "city's image!"

        # 	done

        # 

        # LABEL: _CeladonCityGramps2Text:
        # 	text "Moan! I blew it"

        # 	line "all at the slots!"

        # 

        # 	para "I knew I should"

        # 	line "have cashed in my"

        # 	cont "coins for prizes!"

        # 	done

        # 

        # LABEL: _CeladonCityGramps3Text:
        # 	text "Hello, there!"

        # 

        # 	para "I've seen you,"

        # 	line "but I never had a"

        # 	cont "chance to talk!"

        # 

        # 	para "Here's a gift for"

        # 	line "dropping by!"

        # 	prompt

        # 

        # LABEL: _CeladonCityGramps3ReceivedTM41Text:
        # 	text "<PLAYER> received"

        # 	line "@"

        # 	text_ram wStringBuffer

        # 	text "!@"

        # 	text_end

        # 

        # LABEL: _CeladonCityGramps3TM41ExplanationText:
        # 	text "TM41 teaches"

        # 	line "SOFTBOILED!"

        # 

        # 	para "Only one #MON"

        # 	line "can use it!"

        # 

        # 	para "That #MON is"

        # 	line "CHANSEY!"

        # 	done

        # 

        # LABEL: _CeladonCityGramps3TM41NoRoomText:
        # 	text "Oh, your pack is"

        # 	line "full of items!"

        # 	done

        # 

        # LABEL: _CeladonCityFisherText:
        # 	text "This is my trusted"

        # 	line "pal, POLIWRATH!"

        # 

        # 	para "It evolved from"

        # 	line "POLIWHIRL when I"

        # 	cont "used WATER STONE!"

        # 	done

        # 

        # LABEL: _CeladonCityPoliwrathText:
        # 	text "POLIWRATH: Ribi"

        # 	line "ribit!@"

        # 	text_end

        # 

        # LABEL: _CeladonCityRocket1Text:
        # 	text "What are you"

        # 	line "staring at?"

        # 	done

        # 

        # LABEL: _CeladonCityRocket2Text:
        # 	text "Keep out of TEAM"

        # 	line "ROCKET's way!"

        # 	done

        # 

        # LABEL: _CeladonCityTrainerTips1Text:
        # 	text "TRAINER TIPS"

        # 

        # 	para "X ACCURACY boosts"

        # 	line "the accuracy of"

        # 	cont "techniques!"

        # 

        # 	para "DIRE HIT jacks up"

        # 	line "the likelihood of"

        # 	cont "critical hits!"

        # 

        # 	para "Get your items at"

        # 	line "CELADON DEPT."

        # 	cont "STORE!"

        # 	done

        # 

        # LABEL: _CeladonCitySignText:
        # 	text "CELADON CITY"

        # 	line "The City of"

        # 	cont "Rainbow Dreams"

        # 	done

        # 

        # LABEL: _CeladonCityGymSignText:
        # 	text "CELADON CITY"

        # 	line "#MON GYM"

        # 	cont "LEADER: ERIKA"

        # 

        # 	para "The Nature Loving"

        # 	line "Princess!"

        # 	done

        # 

        # LABEL: _CeladonCityMansionSignText:
        # 	text "CELADON MANSION"

        # 	done

        # 

        # LABEL: _CeladonCityDeptStoreSignText:
        # 	text "Find what you"

        # 	line "need at CELADON"

        # 	cont "DEPT. STORE!"

        # 	done

        # 

        # LABEL: _CeladonCityTrainerTips2Text:
        # 	text "TRAINER TIPS"

        # 

        # 	para "GUARD SPEC."

        # 	line "protects #MON"

        # 	cont "against SPECIAL"

        # 	cont "attacks such as"

        # 	cont "fire and water!"

        # 

        # 	para "Get your items at"

        # 	line "CELADON DEPT."

        # 	cont "STORE!"

        # 	done

        # 

        # LABEL: _CeladonCityPrizeExchangeSignText:
        # 	text "Coins exchanged"

        # 	line "for prizes!"

        # 	cont "PRIZE EXCHANGE"

        # 	done

        # 

        # LABEL: _CeladonCityGameCornerSignText:
        # 	text "ROCKET GAME CORNER"

        # 	line "The playground"

        # 	cont "for grown-ups!"

        # 	done


