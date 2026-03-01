class Z80_scripts_RedsHouse1F:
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
        # LABEL: RedsHouse1F_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: RedsHouse1F_TextPointers
        # 	def_text_pointers

        # 	dw_const RedsHouse1FMomText, TEXT_REDSHOUSE1F_MOM

        # 	dw_const RedsHouse1FTVText,  TEXT_REDSHOUSE1F_TV

        # 

        # LABEL: RedsHouse1FMomText
        # 	text_asm

        self.A = [wStatusFlags4]
        # 	bit BIT_GOT_STARTER, a

        # Jump to nz, .heal
        self.HL = .WakeUpText
        # self.PrintText()
        # Jump to .done
        # .heal

        # self.RedsHouse1FMomHealScript()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .WakeUpText
        # 	text_far _RedsHouse1FMomWakeUpText

        # 	text_end

        # 

        # LABEL: RedsHouse1FMomHealScript
        self.HL = RedsHouse1FMomYouShouldRestText
        # self.PrintText()
        # self.GBFadeOutToWhite()
        # self.ReloadMapData()
        # 	predef HealParty

        self.A = MUSIC_PKMN_HEALED
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        # .next

        self.A = [wChannelSoundIDs]
        # Compare A with MUSIC_PKMN_HEALED
        # Jump to z, .next
        self.A = [wMapMusicSoundID]
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        # self.GBFadeInFromWhite()
        self.HL = RedsHouse1FMomLookingGreatText
        # Jump to PrintText
        # 

        # LABEL: RedsHouse1FMomYouShouldRestText
        # 	text_far _RedsHouse1FMomYouShouldRestText

        # 	text_end

        # LABEL: RedsHouse1FMomLookingGreatText
        # 	text_far _RedsHouse1FMomLookingGreatText

        # 	text_end

        # 

        # LABEL: RedsHouse1FTVText
        # 	text_asm

        self.A = [wSpritePlayerStateData1FacingDirection]
        # Compare A with SPRITE_FACING_UP
        self.HL = .WrongSideText
        # Jump to nz, .got_text
        self.HL = .StandByMeMovieText
        # .got_text

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .StandByMeMovieText
        # 	text_far _RedsHouse1FTVStandByMeMovieText

        # 	text_end

        # 

        # LABEL: .WrongSideText
        # 	text_far _RedsHouse1FTVWrongSideText

        # 	text_end


