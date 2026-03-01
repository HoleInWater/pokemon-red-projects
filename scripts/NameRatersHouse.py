class Z80_scripts_NameRatersHouse:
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
        # LABEL: NameRatersHouse_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: NameRatersHouseYesNoScript
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        return
        # 

        # LABEL: NameRatersHouseCheckMonOTScript
        # ; return carry if mon's OT name or OT ID do not match the player's

        self.HL = wPartyMonOT
        self.BC = 0xNAME_LENGT
        self.A = [wWhichPokemon]
        # self.AddNTimes()
        self.DE = wPlayerName
        self.C = 0xNAME_LENGT
        # self..check_match_loop()
        # Jump to c, .no_match
        self.HL = wPartyMon1OTID
        self.BC = wPartyMon2 - wPartyMon1
        self.A = [wWhichPokemon]
        # self.AddNTimes()
        self.DE = wPlayerID
        self.C = 0x2
        # .check_match_loop

        self.A = [de]
        # Compare A with [hl]
        # Jump to nz, .no_match
        self.HL = (self.HL + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .check_match_loop
        self.A = self.A & self.A
        return
        # .no_match

        # 	scf

        return
        # 

        # LABEL: NameRatersHouse_TextPointers
        # 	def_text_pointers

        # 	dw_const NameRatersHouseNameRaterText, TEXT_NAMERATERSHOUSE_NAME_RATER

        # 

        # LABEL: NameRatersHouseNameRaterText
        # 	text_asm

        # self.SaveScreenTilesToBuffer2()
        self.HL = .WantMeToRateText
        # self.NameRatersHouseYesNoScript()
        # Jump to nz, .did_not_rename
        self.HL = .WhichPokemonText
        # self.PrintText()
        self.A = 0
        # 	ld [wPartyMenuTypeOrMessageID], a

        # 	ld [wUpdateSpritesEnabled], a

        # 	ld [wMenuItemToSwap], a

        # self.DisplayPartyMenu()
        # Stack operation: push af
        # self.GBPalWhiteOutWithDelay3()
        # self.RestoreScreenTilesAndReloadTilePatterns()
        # self.LoadGBPal()
        # Stack operation: pop af
        # Jump to c, .did_not_rename
        # self.GetPartyMonName2()
        # self.NameRatersHouseCheckMonOTScript()
        self.HL = .ATrulyImpeccableNameText
        # Jump to c, .done
        self.HL = .GiveItANiceNameText
        # self.NameRatersHouseYesNoScript()
        # Jump to nz, .did_not_rename
        self.HL = .WhatShouldWeNameItText
        # self.PrintText()
        # 	farcall DisplayNameRaterScreen

        # Jump to c, .did_not_rename
        self.HL = .PokemonHasBeenRenamedText
        # .done

        # self.PrintText()
        # Jump to TextScriptEnd
        # .did_not_rename

        self.HL = .ComeAnyTimeYouLikeText
        # Jump to .done
        # 

        # LABEL: .WantMeToRateText
        # 	text_far _NameRatersHouseNameRaterWantMeToRateText

        # 	text_end

        # 

        # LABEL: .WhichPokemonText
        # 	text_far _NameRatersHouseNameRaterWhichPokemonText

        # 	text_end

        # 

        # LABEL: .GiveItANiceNameText
        # 	text_far _NameRatersHouseNameRaterGiveItANiceNameText

        # 	text_end

        # 

        # LABEL: .WhatShouldWeNameItText
        # 	text_far _NameRatersHouseNameRaterWhatShouldWeNameItText

        # 	text_end

        # 

        # LABEL: .PokemonHasBeenRenamedText
        # 	text_far _NameRatersHouseNameRaterPokemonHasBeenRenamedText

        # 	text_end

        # 

        # LABEL: .ComeAnyTimeYouLikeText
        # 	text_far _NameRatersHouseNameRaterComeAnyTimeYouLikeText

        # 	text_end

        # 

        # LABEL: .ATrulyImpeccableNameText
        # 	text_far _NameRatersHouseNameRaterATrulyImpeccableNameText

        # 	text_end


