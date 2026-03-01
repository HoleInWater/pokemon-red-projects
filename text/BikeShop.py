class Z80_text_BikeShop:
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
        # LABEL: _BikeShopClerkWelcomeText:
        # 	text "Hi! Welcome to"

        # 	line "our BIKE SHOP."

        # 

        # 	para "Have we got just"

        # 	line "the BIKE for you!"

        # 	prompt

        # 

        # LABEL: _BikeShopClerkDoYouLikeItText:
        # 	text "It's a cool BIKE!"

        # 	line "Do you want it?"

        # 	done

        # 

        # LABEL: _BikeShopCantAffordText:
        # 	text "Sorry! You can't"

        # 	line "afford it!"

        # 	prompt

        # 

        # LABEL: _BikeShopClerkOhThatsAVoucherText:
        # 	text "Oh, that's..."

        # 

        # 	para "A BIKE VOUCHER!"

        # 

        # 	para "OK! Here you go!"

        # 	prompt

        # 

        # LABEL: _BikeShopExchangedVoucherText:
        # 	text "<PLAYER> exchanged"

        # 	line "the BIKE VOUCHER"

        # 	cont "for a BICYCLE.@"

        # 	text_end

        # 

        # LABEL: _BikeShopComeAgainText:
        # 	text "Come back again"

        # 	line "some time!"

        # 	done

        # 

        # LABEL: _BikeShopClerkHowDoYouLikeYourBicycleText:
        # 	text "How do you like"

        # 	line "your new BICYCLE?"

        # 

        # 	para "You can take it"

        # 	line "on CYCLING ROAD"

        # 	cont "and in caves!"

        # 	done

        # 

        # LABEL: _BikeShopBagFullText:
        # 	text "You better make"

        # 	line "room for this!"

        # 	done

        # 

        # LABEL: _BikeShopMiddleAgedWomanText:
        # 	text "A plain city BIKE"

        # 	line "is good enough"

        # 	cont "for me!"

        # 

        # 	para "You can't put a"

        # 	line "shopping basket"

        # 	cont "on an MTB!"

        # 	done

        # 

        # LABEL: _BikeShopYoungsterTheseBikesAreExpensiveText:
        # 	text "These BIKEs are"

        # 	line "cool, but they're"

        # 	cont "way expensive!"

        # 	done

        # 

        # LABEL: _BikeShopYoungsterCoolBikeText:
        # 	text "Wow. Your BIKE is"

        # 	line "really cool!"

        # 	done


