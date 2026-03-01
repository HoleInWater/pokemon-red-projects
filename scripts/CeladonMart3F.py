class Z80_scripts_CeladonMart3F:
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
        # LABEL: CeladonMart3F_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: CeladonMart3F_TextPointers
        # 	def_text_pointers

        # 	dw_const CeladonMart3FClerkText,            TEXT_CELADONMART3F_CLERK

        # 	dw_const CeladonMart3FGameBoyKid1Text,      TEXT_CELADONMART3F_GAMEBOY_KID1

        # 	dw_const CeladonMart3FGameBoyKid2Text,      TEXT_CELADONMART3F_GAMEBOY_KID2

        # 	dw_const CeladonMart3FGameBoyKid3Text,      TEXT_CELADONMART3F_GAMEBOY_KID3

        # 	dw_const CeladonMart3FLittleBoyText,        TEXT_CELADONMART3F_LITTLE_BOY

        # 	dw_const CeladonMart3FSNESText,             TEXT_CELADONMART3F_SNES1

        # 	dw_const CeladonMart3FRPGText,              TEXT_CELADONMART3F_RPG

        # 	dw_const CeladonMart3FSNESText,             TEXT_CELADONMART3F_SNES2

        # 	dw_const CeladonMart3FSportsGameText,       TEXT_CELADONMART3F_SPORTS_GAME

        # 	dw_const CeladonMart3FSNESText,             TEXT_CELADONMART3F_SNES3

        # 	dw_const CeladonMart3FPuzzleGameText,       TEXT_CELADONMART3F_PUZZLE_GAME

        # 	dw_const CeladonMart3FSNESText,             TEXT_CELADONMART3F_SNES4

        # 	dw_const CeladonMart3FFightingGameText,     TEXT_CELADONMART3F_FIGHTING_GAME

        # 	dw_const CeladonMart3FCurrentFloorSignText, TEXT_CELADONMART3F_CURRENT_FLOOR_SIGN

        # 	dw_const CeladonMart3FPokemonPosterText,    TEXT_CELADONMART3F_POKEMON_POSTER1

        # 	dw_const CeladonMart3FPokemonPosterText,    TEXT_CELADONMART3F_POKEMON_POSTER2

        # 	dw_const CeladonMart3FPokemonPosterText,    TEXT_CELADONMART3F_POKEMON_POSTER3

        # 

        # LABEL: CeladonMart3FClerkText
        # 	text_asm

        # 	CheckEvent EVENT_GOT_TM18

        # Jump to nz, .got_item
        self.HL = .TM18PreReceiveText
        # self.PrintText()
        # 	lb bc, TM_COUNTER, 1

        # self.GiveItem()
        # Jump to nc, .bag_full
        # 	SetEvent EVENT_GOT_TM18

        self.HL = .ReceivedTM18Text
        # Jump to .done
        # .bag_full

        self.HL = .TM18NoRoomText
        # Jump to .done
        # .got_item

        self.HL = .TM18ExplanationText
        # .done

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .TM18PreReceiveText
        # 	text_far _CeladonMart3FClerkTM18PreReceiveText

        # 	text_end

        # 

        # LABEL: .ReceivedTM18Text
        # 	text_far _CeladonMart3FClerkReceivedTM18Text

        # 	sound_get_item_1

        # 	text_end

        # 

        # LABEL: .TM18ExplanationText
        # 	text_far _CeladonMart3FClerkTM18ExplanationText

        # 	text_end

        # 

        # LABEL: .TM18NoRoomText
        # 	text_far _CeladonMart3FClerkTM18NoRoomText

        # 	text_end

        # 

        # LABEL: CeladonMart3FGameBoyKid1Text
        # 	text_far _CeladonMart3FGameBoyKid1Text

        # 	text_end

        # 

        # LABEL: CeladonMart3FGameBoyKid2Text
        # 	text_far _CeladonMart3FGameBoyKid2Text

        # 	text_end

        # 

        # LABEL: CeladonMart3FGameBoyKid3Text
        # 	text_far _CeladonMart3FGameBoyKid3Text

        # 	text_end

        # 

        # LABEL: CeladonMart3FLittleBoyText
        # 	text_far _CeladonMart3FLittleBoyText

        # 	text_end

        # 

        # LABEL: CeladonMart3FSNESText
        # 	text_far _CeladonMart3FSNESText

        # 	text_end

        # 

        # LABEL: CeladonMart3FRPGText
        # 	text_far _CeladonMart3FRPGText

        # 	text_end

        # 

        # LABEL: CeladonMart3FSportsGameText
        # 	text_far _CeladonMart3FSportsGameText

        # 	text_end

        # 

        # LABEL: CeladonMart3FPuzzleGameText
        # 	text_far _CeladonMart3FPuzzleGameText

        # 	text_end

        # 

        # LABEL: CeladonMart3FFightingGameText
        # 	text_far _CeladonMart3FFightingGameText

        # 	text_end

        # 

        # LABEL: CeladonMart3FCurrentFloorSignText
        # 	text_far _CeladonMart3FCurrentFloorSignText

        # 	text_end

        # 

        # LABEL: CeladonMart3FPokemonPosterText
        # 	text_far _CeladonMart3FPokemonPosterText

        # 	text_end


