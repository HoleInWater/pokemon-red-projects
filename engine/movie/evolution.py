class Z80_engine_movie_evolution:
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
        # LABEL: EvolveMon
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        self.A = [wCurPartySpecies]
        # Stack operation: push af
        self.A = [wCurSpecies]
        # Stack operation: push af
        self.A = 0
        # 	ld [wLowHealthAlarm], a

        # 	ld [wChannelSoundIDs + CHAN5], a

        self.A = (self.A - 1) & 0xFF  #  SFX_STOP_ALL_MUSIC
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        self.A = 0x1
        # 	ldh [hAutoBGTransferEnabled], a

        self.A = SFX_TINK
        # self.PlaySound()
        # self.Delay3()
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # 	ldh [hTileAnimations], a

        self.A = [wEvoOldSpecies]
        # 	ld [wWholeScreenPaletteMonSpecies], a

        self.C = 0
        # self.EvolutionSetWholeScreenPalette()
        self.A = [wEvoNewSpecies]
        # 	ld [wCurPartySpecies], a

        # 	ld [wCurSpecies], a

        # self.Evolution_LoadPic()
        self.DE = vFrontPic
        self.HL = vBackPic
        self.BC = 7 * 7
        # self.CopyVideoData()
        self.A = [wEvoOldSpecies]
        # 	ld [wCurPartySpecies], a

        # 	ld [wCurSpecies], a

        # self.Evolution_LoadPic()
        self.A = 0x1
        # 	ldh [hAutoBGTransferEnabled], a

        self.A = [wEvoOldSpecies]
        # self.PlayCry()
        # self.WaitForSoundToFinish()
        self.C = BANK(Music_SafariZone)
        self.A = MUSIC_SAFARI_ZONE
        # self.PlayMusic()
        self.C = 80
        # self.DelayFrames()
        self.C = 1  #  set PAL_BLACK instead of mon palette
        # self.EvolutionSetWholeScreenPalette()
        # 	lb bc, $1, $10

        # .animLoop

        # Stack operation: push bc
        # self.Evolution_CheckForCancel()
        # Jump to c, .evolutionCancelled
        # self.Evolution_BackAndForthAnim()
        # Stack operation: pop bc
        self.B = (self.B + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .animLoop
        self.A = 0
        # 	ld [wEvoCancelled], a

        self.A = 0x31
        # 	ld [wEvoMonTileOffset], a

        # self.Evolution_ChangeMonPic()  #  show the new species pic
        self.A = [wEvoNewSpecies]
        # .done

        # 	ld [wWholeScreenPaletteMonSpecies], a

        self.A = SFX_STOP_ALL_MUSIC
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        self.A = [wWholeScreenPaletteMonSpecies]
        # self.PlayCry()
        self.C = 0
        # self.EvolutionSetWholeScreenPalette()
        # Stack operation: pop af
        # 	ld [wCurSpecies], a

        # Stack operation: pop af
        # 	ld [wCurPartySpecies], a

        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        self.A = [wEvoCancelled]
        self.A = self.A & self.A
        # 	ret z

        # 	scf

        return
        # .evolutionCancelled

        # Stack operation: pop bc
        self.A = 1
        # 	ld [wEvoCancelled], a

        self.A = [wEvoOldSpecies]
        # Jump to .done
        # 

        # LABEL: EvolutionSetWholeScreenPalette
        self.B = SET_PAL_POKEMON_WHOLE_SCREEN
        # Jump to RunPaletteCommand
        # 

        # LABEL: Evolution_LoadPic
        # self.GetMonHeader()
        # 	hlcoord 7, 2

        # Jump to LoadFlippedFrontSpriteByMonIndex
        # 

        # LABEL: Evolution_BackAndForthAnim
        # ; show the mon change back and forth between the new and old species b times

        self.A = 0x31
        # 	ld [wEvoMonTileOffset], a

        # self.Evolution_ChangeMonPic()
        self.A = -$31
        # 	ld [wEvoMonTileOffset], a

        # self.Evolution_ChangeMonPic()
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, Evolution_BackAndForthAnim
        return
        # 

        # LABEL: Evolution_ChangeMonPic
        # Stack operation: push bc
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # 	hlcoord 7, 2

        # 	lb bc, 7, 7

        self.DE = SCREEN_WIDTH - 7
        # .loop

        # Stack operation: push bc
        # .innerLoop

        self.A = [wEvoMonTileOffset]
        # 	add [hl]

        # 	ld [hli], a

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .innerLoop
        # Stack operation: pop bc
        self.HL = (self.HL + DE) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        self.A = 1
        # 	ldh [hAutoBGTransferEnabled], a

        # self.Delay3()
        # Stack operation: pop bc
        return
        # 

        # LABEL: Evolution_CheckForCancel
        # self.DelayFrame()
        # Stack operation: push bc
        # self.JoypadLowSensitivity()
        # 	ldh a, [hJoy5]

        # Stack operation: pop bc
        self.A = self.A & PAD_B
        # Jump to nz, .pressedB
        # .notAllowedToCancel

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, Evolution_CheckForCancel
        self.A = self.A & self.A
        return
        # .pressedB

        self.A = [wForceEvolution]
        self.A = self.A & self.A
        # Jump to nz, .notAllowedToCancel
        # 	scf

        return

