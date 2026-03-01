class Z80_scripts_PewterPokecenter:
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
        # LABEL: PewterPokecenter_Script
        # self.Serial_TryEstablishingExternallyClockedConnection()
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: PewterPokecenter_TextPointers
        # 	def_text_pointers

        # 	dw_const PewterPokecenterNurseText,            TEXT_PEWTERPOKECENTER_NURSE

        # 	dw_const PewterPokecenterGentlemanText,        TEXT_PEWTERPOKECENTER_GENTLEMAN

        # 	dw_const PewterPokecenterJigglypuffText,       TEXT_PEWTERPOKECENTER_JIGGLYPUFF

        # 	dw_const PewterPokecenterLinkReceptionistText, TEXT_PEWTERPOKECENTER_LINK_RECEPTIONIST

        # 

        # LABEL: PewterPokecenterNurseText
        # 	script_pokecenter_nurse

        # 

        # LABEL: PewterPokecenterGentlemanText
        # 	text_far _PewterPokecenterGentlemanText

        # 	text_end

        # 

        # LABEL: PewterPokecenterJigglypuffText
        # 	text_asm

        self.A = TRUE
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        self.HL = .Text
        # self.PrintText()
        # 

        self.A = SFX_STOP_ALL_MUSIC
        # self.PlaySound()
        self.C = 32
        # self.DelayFrames()
        # 

        self.HL = .FacingDirections
        self.DE = wJigglypuffFacingDirections
        self.BC = .FacingDirectionsEnd - .FacingDirections
        # self.CopyData()
        # 

        self.A = [wSprite03StateData1ImageIndex]
        self.HL = wJigglypuffFacingDirections
        # .findMatchingFacingDirectionLoop

        # Compare A with [hl]
        self.HL = (self.HL + 1) & 0xFF
        # Jump to nz, .findMatchingFacingDirectionLoop
        self.HL = (self.HL - 1) & 0xFF
        # 

        # Stack operation: push hl
        self.C = BANK(Music_JigglypuffSong)
        self.A = MUSIC_JIGGLYPUFF_SONG
        # self.PlayMusic()
        # Stack operation: pop hl
        # 

        # .spinMovementLoop

        self.A = [hl]
        # 	ld [wSprite03StateData1ImageIndex], a

        # ; rotate the array

        # Stack operation: push hl
        self.HL = wJigglypuffFacingDirections
        self.DE = wJigglypuffFacingDirections - 1
        self.BC = .FacingDirectionsEnd - .FacingDirections
        # self.CopyData()
        self.A = [wJigglypuffFacingDirections - 1]
        # 	ld [wJigglypuffFacingDirections + 3], a

        # Stack operation: pop hl
        self.C = 24
        # self.DelayFrames()
        self.A = [wChannelSoundIDs]
        self.B = self.A
        self.A = [wChannelSoundIDs + CHAN2]
        self.A = self.A | self.B
        # Jump to nz, .spinMovementLoop
        # 

        self.C = 48
        # self.DelayFrames()
        # self.PlayDefaultMusic()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _PewterPokecenterJigglypuffText

        # 	text_end

        # 

        # LABEL: .FacingDirections
        # 	db $30 | SPRITE_FACING_DOWN

        # 	db $30 | SPRITE_FACING_LEFT

        # 	db $30 | SPRITE_FACING_UP

        # 	db $30 | SPRITE_FACING_RIGHT

        # LABEL: .FacingDirectionsEnd
        # 

        # LABEL: PewterPokecenterLinkReceptionistText
        # 	script_cable_club_receptionist


