class Z80_text_Route16FlyHouse:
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
        # LABEL: _Route16FlyHouseBrunetteGirlText:
        # 	text "Oh, you found my"

        # 	line "secret retreat!"

        # 

        # 	para "Please don't tell"

        # 	line "anyone I'm here."

        # 	cont "I'll make it up"

        # 	cont "to you with this!"

        # 	prompt

        # 

        # LABEL: _Route16FlyHouseBrunetteGirlReceivedHM02Text:
        # 	text "<PLAYER> received"

        # 	line "HM02!@"

        # 	text_end

        # 

        # LABEL: _Route16FlyHouseBrunetteGirlHM02ExplanationText:
        # 	text "HM02 is FLY."

        # 	line "It will take you"

        # 	cont "back to any town."

        # 

        # 	para "Put it to good"

        # 	line "use!"

        # 	done

        # 

        # LABEL: _Route16FlyHouseBrunetteGirlHM02NoRoomText:
        # 	text "You don't have any"

        # 	line "room for this."

        # 	done

        # 

        # LABEL: _Route16FlyHouseFearowText:
        # 	text "FEAROW: Kyueen!"

        # 	done


