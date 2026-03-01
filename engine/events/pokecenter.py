class Z80_engine_events_pokecenter:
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
        # LABEL: DisplayPokemonCenterDialogue_:
        # self.SaveScreenTilesToBuffer1()  #  save screen
        self.HL = PokemonCenterWelcomeText
        # self.PrintText()
        self.HL = wStatusFlags4
        # 	bit BIT_USED_POKECENTER, [hl]

        # 	set BIT_UNKNOWN_4_1, [hl]

        # 	set BIT_USED_POKECENTER, [hl]

        # Jump to nz, .skipShallWeHealYourPokemon
        self.HL = ShallWeHealYourPokemonText
        # self.PrintText()
        # .skipShallWeHealYourPokemon

        # self.YesNoChoicePokeCenter()  #  yes/no menu
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .declinedHealing  #  if the player chose No
        # self.SetLastBlackoutMap()
        # self.LoadScreenTilesFromBuffer1()  #  restore screen
        self.HL = NeedYourPokemonText
        # self.PrintText()
        self.A = 0x18
        # 	ld [wSprite01StateData1ImageIndex], a ; make the nurse turn to face the machine

        # self.Delay3()
        # 	predef HealParty

        # 	farcall AnimateHealingMachine ; do the healing machine animation

        self.A = 0
        # 	ld [wAudioFadeOutControl], a

        self.A = [wAudioSavedROMBank]
        # 	ld [wAudioROMBank], a

        self.A = [wMapMusicSoundID]
        # 	ld [wLastMusicSoundID], a

        # 	ld [wNewSoundID], a

        # self.PlaySound()
        self.HL = PokemonFightingFitText
        # self.PrintText()
        self.A = 0x14
        # 	ld [wSprite01StateData1ImageIndex], a ; make the nurse bow

        self.C = self.A
        # self.DelayFrames()
        # Jump to .done
        # .declinedHealing

        # self.LoadScreenTilesFromBuffer1()  #  restore screen
        # .done

        self.HL = PokemonCenterFarewellText
        # self.PrintText()
        # Jump to UpdateSprites
        # 

        # LABEL: PokemonCenterWelcomeText
        # 	text_far _PokemonCenterWelcomeText

        # 	text_end

        # 

        # LABEL: ShallWeHealYourPokemonText
        # 	text_pause

        # 	text_far _ShallWeHealYourPokemonText

        # 	text_end

        # 

        # LABEL: NeedYourPokemonText
        # 	text_far _NeedYourPokemonText

        # 	text_end

        # 

        # LABEL: PokemonFightingFitText
        # 	text_far _PokemonFightingFitText

        # 	text_end

        # 

        # LABEL: PokemonCenterFarewellText
        # 	text_pause

        # 	text_far _PokemonCenterFarewellText

        # 	text_end


