class Z80_text_SSAnneCaptainsRoom:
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
        # LABEL: _SSAnneCaptainsRoomRubCaptainsBackText:
        # 	text "CAPTAIN: Ooargh..."

        # 	line "I feel hideous..."

        # 	cont "Urrp! Seasick..."

        # 

        # 	para "<PLAYER> rubbed"

        # 	line "the CAPTAIN's"

        # 	cont "back!"

        # 

        # 	para "Rub-rub..."

        # 	line "Rub-rub...@"

        # 	text_end

        # 

        # LABEL: _SSAnneCaptainsRoomCaptainIFeelMuchBetterText:
        # 	text "CAPTAIN: Whew!"

        # 	line "Thank you! I"

        # 	cont "feel much better!"

        # 

        # 	para "You want to see"

        # 	line "my CUT technique?"

        # 

        # 	para "I could show you"

        # 	line "if I wasn't ill..."

        # 

        # 	para "I know! You can"

        # 	line "have this!"

        # 

        # 	para "Teach it to your"

        # 	line "#MON and you"

        # 	cont "can see it CUT"

        # 	cont "any time!"

        # 	prompt

        # 

        # LABEL: _SSAnneCaptainsRoomCaptainReceivedHM01Text:
        # 	text "<PLAYER> got"

        # 	line "@"

        # 	text_ram wStringBuffer

        # 	text "!@"

        # 	text_end

        # 

        # LABEL: _SSAnneCaptainsRoomCaptainNotSickAnymoreText:
        # 	text "CAPTAIN: Whew!"

        # 

        # 	para "Now that I'm not"

        # 	line "sick any more, I"

        # 	cont "guess it's time."

        # 	done

        # 

        # LABEL: _SSAnneCaptainsRoomCaptainHM01NoRoomText:
        # 	text "Oh no! You have"

        # 	line "no room for this!"

        # 	done

        # 

        # LABEL: _SSAnneCaptainsRoomTrashText:
        # 	text "Yuck! Shouldn't"

        # 	line "have looked!"

        # 	done

        # 

        # LABEL: _SSAnneCaptainsRoomSeasickBookText:
        # 	text "How to Conquer"

        # 	line "Seasickness..."

        # 	cont "The CAPTAIN's"

        # 	cont "reading this!"

        # 	done


