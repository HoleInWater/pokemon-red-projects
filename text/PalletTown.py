class Z80_text_PalletTown:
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
        # LABEL: _PalletTownOakHeyWaitDontGoOutText:
        # 	text "OAK: Hey! Wait!"

        # 	line "Don't go out!@"

        # 	text_end

        # 

        # LABEL: _PalletTownOakItsUnsafeText:
        # 	text "OAK: It's unsafe!"

        # 	line "Wild #MON live"

        # 	cont "in tall grass!"

        # 

        # 	para "You need your own"

        # 	line "#MON for your"

        # 	cont "protection."

        # 	cont "I know!"

        # 

        # 	para "Here, come with"

        # 	line "me!"

        # 	done

        # 

        # LABEL: _PalletTownGirlText:
        # 	text "I'm raising"

        # 	line "#MON too!"

        # 

        # 	para "When they get"

        # 	line "strong, they can"

        # 	cont "protect me!"

        # 	done

        # 

        # LABEL: _PalletTownFisherText:
        # 	text "Technology is"

        # 	line "incredible!"

        # 

        # 	para "You can now store"

        # 	line "and recall items"

        # 	cont "and #MON as"

        # 	cont "data via PC!"

        # 	done

        # 

        # LABEL: _PalletTownOaksLabSignText:
        # 	text "OAK #MON"

        # 	line "RESEARCH LAB"

        # 	done

        # 

        # LABEL: _PalletTownSignText:
        # 	text "PALLET TOWN"

        # 	line "Shades of your"

        # 	cont "journey await!"

        # 	done

        # 

        # LABEL: _PalletTownPlayersHouseSignText:
        # 	text "<PLAYER>'s house "

        # 	done

        # 

        # LABEL: _PalletTownRivalsHouseSignText:
        # 	text "<RIVAL>'s house "

        # 	done


