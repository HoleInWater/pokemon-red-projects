class Z80_text_CeladonMartRoof:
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
        # LABEL: _CeladonMartRoofLittleGirlGiveHerWhichDrinkText:
        # 	text "Give her which"

        # 	line "drink?"

        # 	done

        # 

        # LABEL: _CeladonMartRoofLittleGirlYayFreshWaterText:
        # 	text "Yay!"

        # 

        # 	para "FRESH WATER!"

        # 

        # 	para "Thank you!"

        # 

        # 	para "You can have this"

        # 	line "from me!@"

        # 	text_end

        # 

        # LABEL: _CeladonMartRoofLittleGirlReceivedTM13Text:
        # 	text "<PLAYER> received"

        # 	line "@"

        # 	text_ram wStringBuffer

        # 	text "!@"

        # 	text_end

        # 

        # LABEL: _CeladonMartRoofLittleGirlTM13ExplanationText:
        # 	text_start

        # 

        # 	para "@"

        # 	text_ram wStringBuffer

        # 	text " contains"

        # 	line "ICE BEAM!"

        # 

        # 	para "It can freeze the"

        # 	line "target sometimes!@"

        # 	text_end

        # 

        # LABEL: _CeladonMartRoofLittleGirlYaySodaPopText:
        # 	text "Yay!"

        # 

        # 	para "SODA POP!"

        # 

        # 	para "Thank you!"

        # 

        # 	para "You can have this"

        # 	line "from me!@"

        # 	text_end

        # 

        # LABEL: _CeladonMartRoofLittleGirlReceivedTM48Text:
        # 	text "<PLAYER> received"

        # 	line "@"

        # 	text_ram wStringBuffer

        # 	text "!@"

        # 	text_end

        # 

        # LABEL: _CeladonMartRoofLittleGirlTM48ExplanationText:
        # 	text_start

        # 

        # 	para "@"

        # 	text_ram wStringBuffer

        # 	text " contains"

        # 	line "ROCK SLIDE!"

        # 

        # 	para "It can spook the"

        # 	line "target sometimes!@"

        # 	text_end

        # 

        # LABEL: _CeladonMartRoofLittleGirlYayLemonadeText:
        # 	text "Yay!"

        # 

        # 	para "LEMONADE!"

        # 

        # 	para "Thank you!"

        # 

        # 	para "You can have this"

        # 	line "from me!@"

        # 	text_end

        # 

        # LABEL: _CeladonMartRoofLittleGirlReceivedTM49Text:
        # 	text "<PLAYER> received"

        # 	line "TM49!@"

        # 	text_end

        # 

        # LABEL: _CeladonMartRoofLittleGirlTM49ExplanationText:
        # 	text_start

        # 

        # 	para "TM49 contains"

        # 	line "TRI ATTACK!@"

        # 	text_end

        # 

        # LABEL: _CeladonMartRoofLittleGirlNoRoomText:
        # 	text "You don't have"

        # 	line "space for this!@"

        # 	text_end

        # 

        # LABEL: _CeladonMartRoofLittleGirlImNotThirstyText:
        # 	text "No thank you!"

        # 	line "I'm not thirsty"

        # 	cont "after all!@"

        # 	text_end

        # 

        # LABEL: _CeladonMartRoofSuperNerdText:
        # 	text "My sister is a"

        # 	line "trainer, believe"

        # 	cont "it or not."

        # 

        # 	para "But, she's so"

        # 	line "immature, she"

        # 	cont "drives me nuts!"

        # 	done

        # 

        # LABEL: _CeladonMartRoofLittleGirlImThirstyText:
        # 	text "I'm thirsty!"

        # 	line "I want something"

        # 	cont "to drink!"

        # 	done

        # 

        # LABEL: _CeladonMartRoofLittleGirlGiveHerADrinkText:
        # 	text "I'm thirsty!"

        # 	line "I want something"

        # 	cont "to drink!"

        # 

        # 	para "Give her a drink?"

        # 	done

        # 

        # LABEL: _CeladonMartRoofCurrentFloorSignText:
        # 	text "ROOFTOP SQUARE:"

        # 	line "VENDING MACHINES"

        # 	done

        # 

        # LABEL: _VendingMachineText1:
        # 	text "A vending machine!"

        # 	line "Here's the menu!"

        # 	prompt

        # 

        # LABEL: _VendingMachineText4:
        # 	text "Oops, not enough"

        # 	line "money!"

        # 	done

        # 

        # LABEL: _VendingMachineText5:
        # 	text_ram wStringBuffer

        # 	text_start

        # 	line "popped out!"

        # 	done

        # 

        # LABEL: _VendingMachineText6:
        # 	text "There's no more"

        # 	line "room for stuff!"

        # 	done

        # 

        # LABEL: _VendingMachineText7:
        # 	text "Not thirsty!"

        # 	done


