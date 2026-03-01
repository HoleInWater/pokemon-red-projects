class Z80_engine_overworld_healing_machine:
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
        # LABEL: AnimateHealingMachine
        self.DE = PokeCenterFlashingMonitorAndHealBall
        self.HL = vChars0 tile $7c
        # 	lb bc, BANK(PokeCenterFlashingMonitorAndHealBall), 3 ; should be 2

        # self.CopyVideoData()
        self.HL = wUpdateSpritesEnabled
        self.A = [hl]
        # Stack operation: push af
        # 	ld [hl], $ff

        # Stack operation: push hl
        # 	ldh a, [rOBP1]

        # Stack operation: push af
        self.A = 0xe0
        # 	ldh [rOBP1], a

        self.HL = wShadowOAMSprite33
        self.DE = PokeCenterOAMData
        # self.CopyHealingMachineOAM()
        self.A = 4
        # 	ld [wAudioFadeOutControl], a

        self.A = SFX_STOP_ALL_MUSIC
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        # .waitLoop

        self.A = [wAudioFadeOutControl]
        self.A = self.A & self.A  #  is fade-out finished?
        # Jump to nz, .waitLoop  #  if not, check again
        self.A = [wPartyCount]
        self.B = self.A
        # .partyLoop

        # self.CopyHealingMachineOAM()
        self.A = SFX_HEALING_MACHINE
        # self.PlaySound()
        self.C = 30
        # self.DelayFrames()
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .partyLoop
        self.A = [wAudioROMBank]
        # Compare A with BANK("Audio Engine 3")
        # 	ld [wAudioSavedROMBank], a

        # Jump to nz, .next
        self.A = SFX_STOP_ALL_MUSIC
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        self.A = BANK(Music_PkmnHealed)
        # 	ld [wAudioROMBank], a

        # .next

        self.A = MUSIC_PKMN_HEALED
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        self.D = 0x28
        # self.FlashSprite8Times()
        # .waitLoop2

        self.A = [wChannelSoundIDs]
        # Compare A with MUSIC_PKMN_HEALED  #  is the healed music still playing?
        # Jump to z, .waitLoop2  #  if so, check gain
        self.C = 32
        # self.DelayFrames()
        # Stack operation: pop af
        # 	ldh [rOBP1], a

        # Stack operation: pop hl
        # Stack operation: pop af
        # 	ld [hl], a

        # Jump to UpdateSprites
        # 

        # LABEL: PokeCenterFlashingMonitorAndHealBall
        # 	INCBIN "gfx/overworld/heal_machine.2bpp"

        # 

        # LABEL: PokeCenterOAMData
        # 	; heal machine monitor

        # 	dbsprite  6,  4,  4,  4, $7c, OAM_PAL1

        # 	; poke balls 1-6

        # 	dbsprite  6,  5,  0,  3, $7d, OAM_PAL1

        # 	dbsprite  7,  5,  0,  3, $7d, OAM_PAL1 | OAM_XFLIP

        # 	dbsprite  6,  6,  0,  0, $7d, OAM_PAL1

        # 	dbsprite  7,  6,  0,  0, $7d, OAM_PAL1 | OAM_XFLIP

        # 	dbsprite  6,  6,  0,  5, $7d, OAM_PAL1

        # 	dbsprite  7,  6,  0,  5, $7d, OAM_PAL1 | OAM_XFLIP

        # 

        # ; d = value to xor with palette

        # LABEL: FlashSprite8Times
        self.B = 8
        # .loop

        # 	ldh a, [rOBP1]

        # 	xor d

        # 	ldh [rOBP1], a

        self.C = 10
        # self.DelayFrames()
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: CopyHealingMachineOAM
        # ; copy one OAM entry and advance the pointers

        # REPT 4

        self.A = [de]
        self.DE = (self.DE + 1) & 0xFF
        # 	ld [hli], a

        # ENDR

        return

