class Z80_scripts_MrFujisHouse:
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
        # LABEL: MrFujisHouse_Script
        # self.EnableAutoTextBoxDrawing()
        return
        # 

        # LABEL: MrFujisHouse_TextPointers
        # 	def_text_pointers

        # 	dw_const MrFujisHouseSuperNerdText,     TEXT_MRFUJISHOUSE_SUPER_NERD

        # 	dw_const MrFujisHouseLittleGirlText,    TEXT_MRFUJISHOUSE_LITTLE_GIRL

        # 	dw_const MrFujisHousePsyduckText,       TEXT_MRFUJISHOUSE_PSYDUCK

        # 	dw_const MrFujisHouseNidorinoText,      TEXT_MRFUJISHOUSE_NIDORINO

        # 	dw_const MrFujisHouseMrFujiText,        TEXT_MRFUJISHOUSE_MR_FUJI

        # 	dw_const MrFujisHouseMrFujiPokedexText, TEXT_MRFUJISHOUSE_POKEDEX

        # 

        # LABEL: MrFujisHouseSuperNerdText
        # 	text_asm

        # 	CheckEvent EVENT_RESCUED_MR_FUJI

        # Jump to nz, .rescued_mr_fuji
        self.HL = .MrFujiIsntHereText
        # self.PrintText()
        # Jump to .done
        # .rescued_mr_fuji

        self.HL = .MrFujiHadBeenPrayingText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .MrFujiIsntHereText
        # 	text_far _MrFujisHouseSuperNerdMrFujiIsntHereText

        # 	text_end

        # 

        # LABEL: .MrFujiHadBeenPrayingText
        # 	text_far _MrFujisHouseSuperNerdMrFujiHadBeenPrayingText

        # 	text_end

        # 

        # LABEL: MrFujisHouseLittleGirlText
        # 	text_asm

        # 	CheckEvent EVENT_RESCUED_MR_FUJI

        # Jump to nz, .rescued_mr_fuji
        self.HL = .ThisIsMrFujisHouseText
        # self.PrintText()
        # Jump to .done
        # .rescued_mr_fuji

        self.HL = .PokemonAreNiceToHugText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .ThisIsMrFujisHouseText
        # 	text_far _MrFujisHouseLittleGirlThisIsMrFujisHouseText

        # 	text_end

        # 

        # LABEL: .PokemonAreNiceToHugText
        # 	text_far _MrFujisHouseLittleGirlPokemonAreNiceToHugText

        # 	text_end

        # 

        # LABEL: MrFujisHousePsyduckText
        # 	text_far _MrFujisHousePsyduckText

        # 	text_asm

        self.A = PSYDUCK
        # self.PlayCry()
        # Jump to TextScriptEnd
        # 

        # LABEL: MrFujisHouseNidorinoText
        # 	text_far _MrFujisHouseNidorinoText

        # 	text_asm

        self.A = NIDORINO
        # self.PlayCry()
        # Jump to TextScriptEnd
        # 

        # LABEL: MrFujisHouseMrFujiText
        # 	text_asm

        # 	CheckEvent EVENT_GOT_POKE_FLUTE

        # Jump to nz, .got_item
        self.HL = .IThinkThisMayHelpYourQuestText
        # self.PrintText()
        # 	lb bc, POKE_FLUTE, 1

        # self.GiveItem()
        # Jump to nc, .bag_full
        self.HL = .ReceivedPokeFluteText
        # self.PrintText()
        # 	SetEvent EVENT_GOT_POKE_FLUTE

        # Jump to .done
        # .bag_full

        self.HL = .PokeFluteNoRoomText
        # self.PrintText()
        # Jump to .done
        # .got_item

        self.HL = .HasMyFluteHelpedYouText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .IThinkThisMayHelpYourQuestText
        # 	text_far _MrFujisHouseMrFujiIThinkThisMayHelpYourQuestText

        # 	text_end

        # 

        # LABEL: .ReceivedPokeFluteText
        # 	text_far _MrFujisHouseMrFujiReceivedPokeFluteText

        # 	sound_get_key_item

        # 	text_far _MrFujisHouseMrFujiPokeFluteExplanationText

        # 	text_end

        # 

        # LABEL: .PokeFluteNoRoomText
        # 	text_far _MrFujisHouseMrFujiPokeFluteNoRoomText

        # 	text_end

        # 

        # LABEL: .HasMyFluteHelpedYouText
        # 	text_far _MrFujisHouseMrFujiHasMyFluteHelpedYouText

        # 	text_end

        # 

        # LABEL: MrFujisHouseMrFujiPokedexText
        # 	text_far _MrFujisHouseMrFujiPokedexText

        # 	text_end


