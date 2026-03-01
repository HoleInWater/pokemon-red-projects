class Z80_scripts_PokemonTower1F:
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
        # LABEL: PokemonTower1F_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: PokemonTower1F_TextPointers
        # 	def_text_pointers

        # 	dw_const PokemonTower1FReceptionistText,    TEXT_POKEMONTOWER1F_RECEPTIONIST

        # 	dw_const PokemonTower1FMiddleAgedWomanText, TEXT_POKEMONTOWER1F_MIDDLE_AGED_WOMAN

        # 	dw_const PokemonTower1FBaldingGuyText,      TEXT_POKEMONTOWER1F_BALDING_GUY

        # 	dw_const PokemonTower1FGirlText,            TEXT_POKEMONTOWER1F_GIRL

        # 	dw_const PokemonTower1FChannelerText,       TEXT_POKEMONTOWER1F_CHANNELER

        # 

        # LABEL: PokemonTower1FReceptionistText
        # 	text_far _PokemonTower1FReceptionistText

        # 	text_end

        # 

        # LABEL: PokemonTower1FMiddleAgedWomanText
        # 	text_far _PokemonTower1FMiddleAgedWomanText

        # 	text_end

        # 

        # LABEL: PokemonTower1FBaldingGuyText
        # 	text_far _PokemonTower1FBaldingGuyText

        # 	text_end

        # 

        # LABEL: PokemonTower1FGirlText
        # 	text_far _PokemonTower1FGirlText

        # 	text_end

        # 

        # LABEL: PokemonTower1FChannelerText
        # 	text_far _PokemonTower1FChannelerText

        # 	text_end


