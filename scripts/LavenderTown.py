class Z80_scripts_LavenderTown:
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
        # LABEL: LavenderTown_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: LavenderTown_TextPointers
        # 	def_text_pointers

        # 	dw_const LavenderTownLittleGirlText,       TEXT_LAVENDERTOWN_LITTLE_GIRL

        # 	dw_const LavenderTownCooltrainerMText,     TEXT_LAVENDERTOWN_COOLTRAINER_M

        # 	dw_const LavenderTownSuperNerdText,        TEXT_LAVENDERTOWN_SUPER_NERD

        # 	dw_const LavenderTownSignText,             TEXT_LAVENDERTOWN_SIGN

        # 	dw_const LavenderTownSilphScopeSignText,   TEXT_LAVENDERTOWN_SILPH_SCOPE_SIGN

        # 	dw_const MartSignText,                     TEXT_LAVENDERTOWN_MART_SIGN

        # 	dw_const PokeCenterSignText,               TEXT_LAVENDERTOWN_POKECENTER_SIGN

        # 	dw_const LavenderTownPokemonHouseSignText, TEXT_LAVENDERTOWN_POKEMON_HOUSE_SIGN

        # 	dw_const LavenderTownPokemonTowerSignText, TEXT_LAVENDERTOWN_POKEMON_TOWER_SIGN

        # 

        # LABEL: LavenderTownLittleGirlText
        # 	text_asm

        self.HL = .DoYouBelieveInGhostsText
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        self.HL = .HaHaGuessNotText
        # Jump to nz, .got_text
        self.HL = .SoThereAreBelieversText
        # .got_text

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .DoYouBelieveInGhostsText
        # 	text_far _LavenderTownLittleGirlDoYouBelieveInGhostsText

        # 	text_end

        # 

        # LABEL: .SoThereAreBelieversText
        # 	text_far _LavenderTownLittleGirlSoThereAreBelieversText

        # 	text_end

        # 

        # LABEL: .HaHaGuessNotText
        # 	text_far _LavenderTownLittleGirlHaHaGuessNotText

        # 	text_end

        # 

        # LABEL: LavenderTownCooltrainerMText
        # 	text_far _LavenderTownCooltrainerMText

        # 	text_end

        # 

        # LABEL: LavenderTownSuperNerdText
        # 	text_far _LavenderTownSuperNerdText

        # 	text_end

        # 

        # LABEL: LavenderTownSignText
        # 	text_far _LavenderTownSignText

        # 	text_end

        # 

        # LABEL: LavenderTownSilphScopeSignText
        # 	text_far _LavenderTownSilphScopeSignText

        # 	text_end

        # 

        # LABEL: LavenderTownPokemonHouseSignText
        # 	text_far _LavenderTownPokemonHouseSignText

        # 	text_end

        # 

        # LABEL: LavenderTownPokemonTowerSignText
        # 	text_far _LavenderTownPokemonTowerSignText

        # 	text_end


