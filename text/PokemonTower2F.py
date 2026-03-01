class Z80_text_PokemonTower2F:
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
        # LABEL: _PokemonTower2FRivalWhatBringsYouHereText:
        # 	text "<RIVAL>: Hey,"

        # 	line "<PLAYER>! What"

        # 	cont "brings you here?"

        # 	cont "Your #MON"

        # 	cont "don't look dead!"

        # 

        # 	para "I can at least"

        # 	line "make them faint!"

        # 	cont "Let's go, pal!"

        # 	done

        # 

        # LABEL: _PokemonTower2FRivalDefeatedText:
        # 	text "What?"

        # 	line "You stinker!"

        # 

        # 	para "I took it easy on"

        # 	line "you too!"

        # 	prompt

        # 

        # LABEL: _PokemonTower2FRivalVictoryText:
        # 	text "<RIVAL>: Well,"

        # 	line "look at all your"

        # 	cont "wimpy #MON!"

        # 

        # 	para "Toughen them up a"

        # 	line "bit more!"

        # 	prompt

        # 

        # LABEL: _PokemonTower2FRivalHowsYourDexText:
        # 	text "How's your #DEX"

        # 	line "coming, pal?"

        # 	cont "I just caught a"

        # 	cont "CUBONE!"

        # 

        # 	para "I can't find the"

        # 	line "grown-up MAROWAK"

        # 	cont "yet!"

        # 

        # 	para "I doubt there are"

        # 	line "any left! Well, I"

        # 	cont "better get going!"

        # 	cont "I've got a lot to"

        # 	cont "accomplish, pal!"

        # 

        # 	para "Smell ya later!"

        # 	done

        # 

        # LABEL: _PokemonTower2FChannelerText:
        # 	text "Even we could not"

        # 	line "identify the"

        # 	cont "wayward GHOSTs!"

        # 

        # 	para "A SILPH SCOPE"

        # 	line "might be able to"

        # 	cont "unmask them."

        # 	done


