class Z80_scripts_PokemonFanClub:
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
        # LABEL: PokemonFanClub_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: PokemonFanClub_CheckBikeInBag
        # ; check if any bike paraphernalia in bag

        # 	CheckEvent EVENT_GOT_BIKE_VOUCHER

        # 	ret nz

        self.B = BICYCLE
        # self.IsItemInBag()
        # 	ret nz

        self.B = BIKE_VOUCHER
        # Jump to IsItemInBag
        # 

        # LABEL: PokemonFanClub_TextPointers
        # 	def_text_pointers

        # 	dw_const PokemonFanClubPikachuFanText,   TEXT_POKEMONFANCLUB_PIKACHU_FAN

        # 	dw_const PokemonFanClubSeelFanText,      TEXT_POKEMONFANCLUB_SEEL_FAN

        # 	dw_const PokemonFanClubPikachuText,      TEXT_POKEMONFANCLUB_PIKACHU

        # 	dw_const PokemonFanClubSeelText,         TEXT_POKEMONFANCLUB_SEEL

        # 	dw_const PokemonFanClubChairmanText,     TEXT_POKEMONFANCLUB_CHAIRMAN

        # 	dw_const PokemonFanClubReceptionistText, TEXT_POKEMONFANCLUB_RECEPTIONIST

        # 	dw_const PokemonFanClubSign1Text,        TEXT_POKEMONFANCLUB_SIGN_1

        # 	dw_const PokemonFanClubSign2Text,        TEXT_POKEMONFANCLUB_SIGN_2

        # 

        # LABEL: PokemonFanClubPikachuFanText
        # 	text_asm

        # 	CheckEvent EVENT_PIKACHU_FAN_BOAST

        # Jump to nz, .mineisbetter
        self.HL = .NormalText
        # self.PrintText()
        # 	SetEvent EVENT_SEEL_FAN_BOAST

        # Jump to .done
        # .mineisbetter

        self.HL = .BetterText
        # self.PrintText()
        # 	ResetEvent EVENT_PIKACHU_FAN_BOAST

        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .NormalText
        # 	text_far _PokemonFanClubPikachuFanNormalText

        # 	text_end

        # 

        # LABEL: .BetterText
        # 	text_far _PokemonFanClubPikachuFanBetterText

        # 	text_end

        # 

        # LABEL: PokemonFanClubSeelFanText
        # 	text_asm

        # 	CheckEvent EVENT_SEEL_FAN_BOAST

        # Jump to nz, .mineisbetter
        self.HL = .NormalText
        # self.PrintText()
        # 	SetEvent EVENT_PIKACHU_FAN_BOAST

        # Jump to .done
        # .mineisbetter

        self.HL = .BetterText
        # self.PrintText()
        # 	ResetEvent EVENT_SEEL_FAN_BOAST

        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .NormalText
        # 	text_far _PokemonFanClubSeelFanNormalText

        # 	text_end

        # 

        # LABEL: .BetterText
        # 	text_far _PokemonFanClubSeelFanBetterText

        # 	text_end

        # 

        # LABEL: PokemonFanClubPikachuText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        self.A = PIKACHU
        # self.PlayCry()
        # self.WaitForSoundToFinish()
        # Jump to TextScriptEnd
        # 

        # .Text

        # 	text_far _PokemonFanClubPikachuText

        # 	text_end

        # 

        # LABEL: PokemonFanClubSeelText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        self.A = SEEL
        # self.PlayCry()
        # self.WaitForSoundToFinish()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _PokemonFanClubSeelText

        # 	text_end

        # 

        # LABEL: PokemonFanClubChairmanText
        # 	text_asm

        # self.PokemonFanClub_CheckBikeInBag()
        # Jump to nz, .nothingleft
        # 

        self.HL = .IntroText
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .nothanks
        # 

        # 	; tell the story

        self.HL = .StoryText
        # self.PrintText()
        # 	lb bc, BIKE_VOUCHER, 1

        # self.GiveItem()
        # Jump to nc, .bag_full
        self.HL = .BikeVoucherText
        # self.PrintText()
        # 	SetEvent EVENT_GOT_BIKE_VOUCHER

        # Jump to .done
        # .bag_full

        self.HL = .BagFullText
        # self.PrintText()
        # Jump to .done
        # .nothanks

        self.HL = .NoStoryText
        # self.PrintText()
        # Jump to .done
        # .nothingleft

        self.HL = .FinalText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .IntroText
        # 	text_far _PokemonFanClubChairmanIntroText

        # 	text_end

        # 

        # LABEL: .StoryText
        # 	text_far _PokemonFanClubChairmanStoryText

        # 	text_end

        # 

        # LABEL: .BikeVoucherText
        # 	text_far _PokemonFanClubReceivedBikeVoucherText

        # 	sound_get_key_item

        # 	text_far _PokemonFanClubExplainBikeVoucherText

        # 	text_end

        # 

        # LABEL: .NoStoryText
        # 	text_far _PokemonFanClubNoStoryText

        # 	text_end

        # 

        # LABEL: .FinalText
        # 	text_far _PokemonFanClubChairFinalText

        # 	text_end

        # 

        # LABEL: .BagFullText
        # 	text_far _PokemonFanClubBagFullText

        # 	text_end

        # 

        # LABEL: PokemonFanClubReceptionistText
        # 	text_far _PokemonFanClubReceptionistText

        # 	text_end

        # 

        # LABEL: PokemonFanClubSign1Text
        # 	text_far _PokemonFanClubSign1Text

        # 	text_end

        # 

        # LABEL: PokemonFanClubSign2Text
        # 	text_far _PokemonFanClubSign2Text

        # 	text_end


