class Z80_scripts_FuchsiaCity:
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
        # LABEL: FuchsiaCity_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: FuchsiaCity_TextPointers
        # 	def_text_pointers

        # 	dw_const FuchsiaCityYoungster1Text,      TEXT_FUCHSIACITY_YOUNGSTER1

        # 	dw_const FuchsiaCityGamblerText,         TEXT_FUCHSIACITY_GAMBLER

        # 	dw_const FuchsiaCityErikText,            TEXT_FUCHSIACITY_ERIK

        # 	dw_const FuchsiaCityYoungster2Text,      TEXT_FUCHSIACITY_YOUNGSTER2

        # 	dw_const FuchsiaCityPokemonText,         TEXT_FUCHSIACITY_CHANSEY

        # 	dw_const FuchsiaCityPokemonText,         TEXT_FUCHSIACITY_VOLTORB

        # 	dw_const FuchsiaCityPokemonText,         TEXT_FUCHSIACITY_KANGASKHAN

        # 	dw_const FuchsiaCityPokemonText,         TEXT_FUCHSIACITY_SLOWPOKE

        # 	dw_const FuchsiaCityPokemonText,         TEXT_FUCHSIACITY_LAPRAS

        # 	dw_const FuchsiaCityPokemonText,         TEXT_FUCHSIACITY_FOSSIL

        # 	dw_const FuchsiaCitySignText,            TEXT_FUCHSIACITY_SIGN1

        # 	dw_const FuchsiaCitySignText,            TEXT_FUCHSIACITY_SIGN2

        # 	dw_const FuchsiaCitySafariGameSignText,  TEXT_FUCHSIACITY_SAFARI_GAME_SIGN

        # 	dw_const MartSignText,                   TEXT_FUCHSIACITY_MART_SIGN

        # 	dw_const PokeCenterSignText,             TEXT_FUCHSIACITY_POKECENTER_SIGN

        # 	dw_const FuchsiaCityWardensHomeSignText, TEXT_FUCHSIACITY_WARDENS_HOME_SIGN

        # 	dw_const FuchsiaCitySafariZoneSignText,  TEXT_FUCHSIACITY_SAFARI_ZONE_SIGN

        # 	dw_const FuchsiaCityGymSignText,         TEXT_FUCHSIACITY_GYM_SIGN

        # 	dw_const FuchsiaCityChanseySignText,     TEXT_FUCHSIACITY_CHANSEY_SIGN

        # 	dw_const FuchsiaCityVoltorbSignText,     TEXT_FUCHSIACITY_VOLTORB_SIGN

        # 	dw_const FuchsiaCityKangaskhanSignText,  TEXT_FUCHSIACITY_KANGASKHAN_SIGN

        # 	dw_const FuchsiaCitySlowpokeSignText,    TEXT_FUCHSIACITY_SLOWPOKE_SIGN

        # 	dw_const FuchsiaCityLaprasSignText,      TEXT_FUCHSIACITY_LAPRAS_SIGN

        # 	dw_const FuchsiaCityFossilSignText,      TEXT_FUCHSIACITY_FOSSIL_SIGN

        # 

        # LABEL: FuchsiaCityYoungster1Text
        # 	text_far _FuchsiaCityYoungster1Text

        # 	text_end

        # 

        # LABEL: FuchsiaCityGamblerText
        # 	text_far _FuchsiaCityGamblerText

        # 	text_end

        # 

        # LABEL: FuchsiaCityErikText
        # 	text_far _FuchsiaCityErikText

        # 	text_end

        # 

        # LABEL: FuchsiaCityYoungster2Text
        # 	text_far _FuchsiaCityYoungster2Text

        # 	text_end

        # 

        # LABEL: FuchsiaCityPokemonText
        # 	text_far _FuchsiaCityPokemonText

        # 	text_end

        # 

        # LABEL: FuchsiaCitySignText
        # 	text_far _FuchsiaCitySignText

        # 	text_end

        # 

        # LABEL: FuchsiaCitySafariGameSignText
        # 	text_far _FuchsiaCitySafariGameSignText

        # 	text_end

        # 

        # LABEL: FuchsiaCityWardensHomeSignText
        # 	text_far _FuchsiaCityWardensHomeSignText

        # 	text_end

        # 

        # LABEL: FuchsiaCitySafariZoneSignText
        # 	text_far _FuchsiaCitySafariZoneSignText

        # 	text_end

        # 

        # LABEL: FuchsiaCityGymSignText
        # 	text_far _FuchsiaCityGymSignText

        # 	text_end

        # 

        # LABEL: FuchsiaCityChanseySignText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        self.A = CHANSEY
        # self.DisplayPokedex()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _FuchsiaCityChanseySignText

        # 	text_end

        # 

        # LABEL: FuchsiaCityVoltorbSignText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        self.A = VOLTORB
        # self.DisplayPokedex()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _FuchsiaCityVoltorbSignText

        # 	text_end

        # 

        # LABEL: FuchsiaCityKangaskhanSignText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        self.A = KANGASKHAN
        # self.DisplayPokedex()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _FuchsiaCityKangaskhanSignText

        # 	text_end

        # 

        # LABEL: FuchsiaCitySlowpokeSignText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        self.A = SLOWPOKE
        # self.DisplayPokedex()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _FuchsiaCitySlowpokeSignText

        # 	text_end

        # 

        # LABEL: FuchsiaCityLaprasSignText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        self.A = LAPRAS
        # self.DisplayPokedex()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _FuchsiaCityLaprasSignText

        # 	text_end

        # 

        # LABEL: FuchsiaCityFossilSignText
        # 	text_asm

        # 	CheckEvent EVENT_GOT_DOME_FOSSIL

        # Jump to nz, .got_dome_fossil
        # 	CheckEventReuseA EVENT_GOT_HELIX_FOSSIL

        # Jump to nz, .got_helix_fossil
        self.HL = .UndeterminedText
        # self.PrintText()
        # Jump to .done
        # .got_dome_fossil

        self.HL = .OmanyteText
        # self.PrintText()
        self.A = OMANYTE
        # Jump to .display
        # .got_helix_fossil

        self.HL = .KabutoText
        # self.PrintText()
        self.A = KABUTO
        # .display

        # self.DisplayPokedex()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .OmanyteText
        # 	text_far _FuchsiaCityFossilSignOmanyteText

        # 	text_end

        # 

        # LABEL: .KabutoText
        # 	text_far _FuchsiaCityFossilSignKabutoText

        # 	text_end

        # 

        # LABEL: .UndeterminedText
        # 	text_far _FuchsiaCityFossilSignUndeterminedText

        # 	text_end


