class Z80_text_SSAnne2F:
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
        # LABEL: _SSAnne2FWaiterText:
        # 	text "This ship, she is"

        # 	line "a luxury liner"

        # 	cont "for trainers!"

        # 

        # 	para "At every port, we"

        # 	line "hold parties with"

        # 	cont "invited trainers!"

        # 	done

        # 

        # LABEL: _SSAnne2FRivalText:
        # 	text "<RIVAL>: Bonjour!"

        # 	line "<PLAYER>!"

        # 

        # 	para "Imagine seeing"

        # 	line "you here!"

        # 

        # 	para "<PLAYER>, were you"

        # 	line "really invited?"

        # 

        # 	para "So how's your"

        # 	line "#DEX coming?"

        # 

        # 	para "I already caught"

        # 	line "40 kinds, pal!"

        # 

        # 	para "Different kinds"

        # 	line "are everywhere!"

        # 

        # 	para "Crawl around in"

        # 	line "grassy areas!"

        # 	done

        # 

        # LABEL: _SSAnne2FRivalDefeatedText:
        # 	text "Humph!"

        # 

        # 	para "At least you're"

        # 	line "raising your"

        # 	cont "#MON!"

        # 	prompt

        # 

        # LABEL: _SSAnne2FRivalVictoryText:
        # 	text "<PLAYER>! What are"

        # 	line "you, seasick?"

        # 

        # 	para "You should shape"

        # 	line "up, pal!"

        # 	prompt

        # 

        # LABEL: _SSAnne2FRivalCutMasterText:
        # 	text "<RIVAL>: I heard"

        # 	line "there was a CUT"

        # 	cont "master on board."

        # 

        # 	para "But, he was just a"

        # 	line "seasick, old man!"

        # 

        # 	para "But, CUT itself is"

        # 	line "really useful!"

        # 

        # 	para "You should go see"

        # 	line "him! Smell ya!"

        # 	done


