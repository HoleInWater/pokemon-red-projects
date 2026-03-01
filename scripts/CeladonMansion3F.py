class Z80_scripts_CeladonMansion3F:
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
        # LABEL: CeladonMansion3F_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: CeladonMansion3F_TextPointers
        # 	def_text_pointers

        # 	dw_const CeladonMansion3FProgrammerText,     TEXT_CELADONMANSION3F_PROGRAMMER

        # 	dw_const CeladonMansion3FGraphicArtistText,  TEXT_CELADONMANSION3F_GRAPHIC_ARTIST

        # 	dw_const CeladonMansion3FWriterText,         TEXT_CELADONMANSION3F_WRITER

        # 	dw_const CeladonMansion3FGameDesignerText,   TEXT_CELADONMANSION3F_GAME_DESIGNER

        # 	dw_const CeladonMansion3FGameProgramPCText,  TEXT_CELADONMANSION3F_GAME_PROGRAM_PC

        # 	dw_const CeladonMansion3FPlayingGamePCText,  TEXT_CELADONMANSION3F_PLAYING_GAME_PC

        # 	dw_const CeladonMansion3FGameScriptPCText,   TEXT_CELADONMANSION3F_GAME_SCRIPT_PC

        # 	dw_const CeladonMansion3FDevRoomSignText,    TEXT_CELADONMANSION3F_DEV_ROOM_SIGN

        # 

        # LABEL: CeladonMansion3FProgrammerText
        # 	text_far _CeladonMansion3FProgrammerText

        # 	text_end

        # 

        # LABEL: CeladonMansion3FGraphicArtistText
        # 	text_far _CeladonMansion3FGraphicArtistText

        # 	text_end

        # 

        # LABEL: CeladonMansion3FWriterText
        # 	text_far _CeladonMansion3FWriterText

        # 	text_end

        # 

        # LABEL: CeladonMansion3FGameDesignerText
        # 	text_asm

        self.HL = wPokedexOwned
        self.B = wPokedexOwnedEnd - wPokedexOwned
        # self.CountSetBits()
        self.A = [wNumSetBits]
        # Compare A with NUM_POKEMON - 1  #  discount Mew
        # Jump to nc, .completed_dex
        self.HL = .Text
        # Jump to .done
        # .completed_dex

        self.HL = .CompletedDexText
        # .done

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _CeladonMansion3FGameDesignerText

        # 	text_end

        # 

        # LABEL: .CompletedDexText
        # 	text_far _CeladonMansion3FGameDesignerCompletedDexText

        # 	text_promptbutton

        # 	text_asm

        # 	callfar DisplayDiploma

        self.A = TRUE
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        # Jump to TextScriptEnd
        # 

        # LABEL: CeladonMansion3FGameProgramPCText
        # 	text_far _CeladonMansion3FGameProgramPCText

        # 	text_end

        # 

        # LABEL: CeladonMansion3FPlayingGamePCText
        # 	text_far _CeladonMansion3FPlayingGamePCText

        # 	text_end

        # 

        # LABEL: CeladonMansion3FGameScriptPCText
        # 	text_far _CeladonMansion3FGameScriptPCText

        # 	text_end

        # 

        # LABEL: CeladonMansion3FDevRoomSignText
        # 	text_far _CeladonMansion3FDevRoomSignText

        # 	text_end


