class Z80_text_SaffronGates:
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
        # LABEL: _SaffronGateGuardGeeImThirstyText:
        # 	text "I'm on guard duty."

        # 	line "Gee, I'm thirsty,"

        # 	cont "though!"

        # 

        # 	para "Oh wait there,"

        # 	line "the road's closed."

        # 	done

        # 

        # LABEL: _SaffronGateGuardImParchedText:
        # 	text "Whoa, boy!"

        # 	line "I'm parched!"

        # 	cont "..."

        # 	cont "Huh? I can have"

        # 	cont "this drink?"

        # 	cont "Gee, thanks!@"

        # 	text_end

        # 

        # LABEL: _SaffronGateGuardYouCanGoOnThroughText:
        # 	text_start

        # 

        # 	para "..."

        # 	line "Glug glug..."

        # 	cont "..."

        # 	cont "Gulp..."

        # 	cont "If you want to go"

        # 	cont "to SAFFRON CITY..."

        # 	cont "..."

        # 	cont "You can go on"

        # 	cont "through. I'll"

        # 	cont "share this with"

        # 	cont "the other guards!"

        # 	done

        # 

        # LABEL: _SaffronGateGuardThanksForTheDrinkText:
        # 	text "Hi, thanks for"

        # 	line "the cool drinks!"

        # 	done


