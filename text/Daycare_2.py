class Z80_text_Daycare_2:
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
        # LABEL: _DaycareGentlemanAllRightThenText:
        # 	text "All right then,"

        # 	line "@"

        # 	text_end

        # 

        # LABEL: _DaycareGentlemanComeAgainText:
        # 	text "come again."

        # 	done

        # 

        # LABEL: _DaycareGentlemanNoRoomForMonText:
        # 	text "You have no room"

        # 	line "for this #MON!"

        # 	done

        # 

        # LABEL: _DaycareGentlemanOnlyHaveOneMonText:
        # 	text "You only have one"

        # 	line "#MON with you."

        # 	done

        # 

        # LABEL: _DaycareGentlemanCantAcceptMonWithHMText:
        # 	text "I can't accept a"

        # 	line "#MON that"

        # 	cont "knows an HM move."

        # 	done

        # 

        # LABEL: _DaycareGentlemanHeresYourMonText:
        # 	text "Thank you! Here's"

        # 	line "your #MON!"

        # 	prompt

        # 

        # LABEL: _DaycareGentlemanNotEnoughMoneyText:
        # 	text "Hey, you don't"

        # 	line "have enough ¥!"

        # 	done


