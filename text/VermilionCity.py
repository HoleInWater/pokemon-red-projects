class Z80_text_VermilionCity:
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
        # LABEL: _VermilionCityBeautyText:
        # 	text "We're careful"

        # 	line "about pollution!"

        # 

        # 	para "We've heard GRIMER"

        # 	line "multiplies in"

        # 	cont "toxic sludge!"

        # 	done

        # 

        # LABEL: _VermilionCityGambler1DidYouSeeText:
        # 	text "Did you see S.S."

        # 	line "ANNE moored in"

        # 	cont "the harbor?"

        # 	done

        # 

        # LABEL: _VermilionCityGambler1SSAnneDepartedText:
        # 	text "So, S.S.ANNE has"

        # 	line "departed!"

        # 

        # 	para "She'll be back in"

        # 	line "about a year."

        # 	done

        # 

        # LABEL: _VermilionCitySailor1WelcomeToSSAnneText:
        # 	text "Welcome to S.S."

        # 	line "ANNE!"

        # 	done

        # 

        # LABEL: _VermilionCitySailor1DoYouHaveATicketText:
        # 	text "Welcome to S.S."

        # 	line "ANNE!"

        # 

        # 	para "Excuse me, do you"

        # 	line "have a ticket?"

        # 	prompt

        # 

        # LABEL: _VermilionCitySailor1FlashedTicketText:
        # 	text "<PLAYER> flashed"

        # 	line "the S.S.TICKET!"

        # 

        # 	para "Great! Welcome to"

        # 	line "S.S.ANNE!"

        # 	done

        # 

        # LABEL: _VermilionCitySailor1YouNeedATicketText:
        # 	text "<PLAYER> doesn't"

        # 	line "have the needed"

        # 	cont "S.S.TICKET."

        # 

        # 	para "Sorry!"

        # 

        # 	para "You need a ticket"

        # 	line "to get aboard."

        # 	done

        # 

        # LABEL: _VermilionCitySailor1ShipSetSailText:
        # 	text "The ship set sail."

        # 	done

        # 

        # LABEL: _VermilionCityGambler2Text:
        # 	text "I'm putting up a"

        # 	line "building on this"

        # 	cont "plot of land."

        # 

        # 	para "My #MON is"

        # 	line "tamping the land."

        # 	done

        # 

        # LABEL: _VermilionCityMachopText:
        # 	text "MACHOP: Guoh!"

        # 	line "Gogogoh!@"

        # 	text_end

        # 

        # LABEL: _VermilionCityMachopStompingTheLandFlatText:
        # 	text_start

        # 	para "A MACHOP is"

        # 	line "stomping the land"

        # 	cont "flat."

        # 	done

        # 

        # LABEL: _VermilionCitySailor2Text:
        # 	text "S.S.ANNE is a"

        # 	line "famous luxury"

        # 	cont "cruise ship."

        # 

        # 	para "We visit VERMILION"

        # 	line "once a year."

        # 	done

        # 

        # LABEL: _VermilionCitySignText:
        # 	text "VERMILION CITY"

        # 	line "The Port of"

        # 	cont "Exquisite Sunsets"

        # 	done

        # 

        # LABEL: _VermilionCityNoticeSignText:
        # 	text "NOTICE!"

        # 

        # 	para "ROUTE 12 may be"

        # 	line "blocked off by a"

        # 	cont "sleeping #MON."

        # 

        # 	para "Detour through"

        # 	line "ROCK TUNNEL to"

        # 	cont "LAVENDER TOWN."

        # 

        # 	para "VERMILION POLICE"

        # 	done

        # 

        # LABEL: _VermilionCityPokemonFanClubSignText:
        # 	text "#MON FAN CLUB"

        # 	line "All #MON fans"

        # 	cont "welcome!"

        # 	done

        # 

        # LABEL: _VermilionCityGymSignText:
        # 	text "VERMILION CITY"

        # 	line "#MON GYM"

        # 	cont "LEADER: LT.SURGE"

        # 

        # 	para "The Lightning "

        # 	line "American!"

        # 	done

        # 

        # LABEL: _VermilionCityHarborSignText:
        # 	text "VERMILION HARBOR"

        # 	done


