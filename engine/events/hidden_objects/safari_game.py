class Z80_engine_events_hidden_objects_safari_game:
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
        # LABEL: SafariZoneCheck:
        # 	CheckEventHL EVENT_IN_SAFARI_ZONE ; if we are not in the Safari Zone,

        # Jump to z, SafariZoneGameStillGoing  #  don't bother printing game over text
        self.A = [wNumSafariBalls]
        self.A = self.A & self.A
        # Jump to z, SafariZoneGameOver
        # Jump to SafariZoneGameStillGoing
        # 

        # LABEL: SafariZoneCheckSteps:
        # IF DEF(_DEBUG)

        # self.DebugPressedOrHeldB()
        # 	ret nz

        # ENDC

        self.A = [wSafariSteps]
        self.B = self.A
        self.A = [wSafariSteps + 1]
        self.C = self.A
        self.A = self.A | self.B
        # Jump to z, SafariZoneGameOver
        self.BC = (self.BC - 1) & 0xFF
        self.A = self.B
        # 	ld [wSafariSteps], a

        self.A = self.C
        # 	ld [wSafariSteps + 1], a

        # LABEL: SafariZoneGameStillGoing
        self.A = 0
        # 	ld [wSafariZoneGameOver], a

        return
        # 

        # LABEL: SafariZoneGameOver
        # self.EnableAutoTextBoxDrawing()
        self.A = 0
        # 	ld [wAudioFadeOutControl], a

        self.A = (self.A - 1) & 0xFF  #  SFX_STOP_ALL_MUSIC
        # self.PlaySound()
        self.C = BANK(SFX_Safari_Zone_PA)
        self.A = SFX_SAFARI_ZONE_PA
        # self.PlayMusic()
        # .waitForMusicToPlay

        self.A = [wChannelSoundIDs + CHAN5]
        # Compare A with SFX_SAFARI_ZONE_PA
        # Jump to nz, .waitForMusicToPlay
        self.A = TEXT_SAFARI_GAME_OVER
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = 0
        # 	ld [wPlayerMovingDirection], a

        self.A = SAFARI_ZONE_GATE
        # 	ldh [hWarpDestinationMap], a

        self.A = 0x3
        # 	ld [wDestinationWarpID], a

        self.A = SCRIPT_SAFARIZONEGATE_LEAVING_SAFARI
        # 	ld [wSafariZoneGateCurScript], a

        # 	SetEvent EVENT_SAFARI_GAME_OVER

        self.A = 1
        # 	ld [wSafariZoneGameOver], a

        return
        # 

        # LABEL: PrintSafariGameOverText:
        self.A = 0
        # 	ld [wJoyIgnore], a

        self.HL = SafariGameOverText
        # Jump to PrintText
        # 

        # LABEL: SafariGameOverText
        # 	text_asm

        self.A = [wNumSafariBalls]
        self.A = self.A & self.A
        # Jump to z, .noMoreSafariBalls
        self.HL = TimesUpText
        # self.PrintText()
        # .noMoreSafariBalls

        self.HL = GameOverText
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: TimesUpText
        # 	text_far _TimesUpText

        # 	text_end

        # 

        # LABEL: GameOverText
        # 	text_far _GameOverText

        # 	text_end


