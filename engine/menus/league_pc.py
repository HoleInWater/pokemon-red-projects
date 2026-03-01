class Z80_engine_menus_league_pc:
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
        # LABEL: PKMNLeaguePC
        self.HL = AccessedHoFPCText
        # self.PrintText()
        self.HL = wStatusFlags5
        # 	set BIT_NO_TEXT_DELAY, [hl]

        # Stack operation: push hl
        self.A = [wUpdateSpritesEnabled]
        # Stack operation: push af
        # 	ldh a, [hTileAnimations]

        # Stack operation: push af
        self.A = 0
        # 	ldh [hTileAnimations], a

        # 	ld [wSpriteFlipped], a

        # 	ld [wUpdateSpritesEnabled], a

        # 	ld [wHoFTeamIndex2], a

        # 	ld [wHoFTeamNo], a

        self.A = [wNumHoFTeams]
        self.B = self.A
        # Compare A with HOF_TEAM_CAPACITY + 1
        # Jump to c, .loop
        # ; If the total number of hall of fame teams is greater than the storage

        # ; capacity, then calculate the number of the first team that is still recorded.

        self.B = HOF_TEAM_CAPACITY
        self.A = (self.A - self.B) & 0xFF
        # 	ld [wHoFTeamNo], a

        # .loop

        self.HL = wHoFTeamNo
        # 	inc [hl]

        # Stack operation: push bc
        self.A = [wHoFTeamIndex2]
        # 	ld [wHoFTeamIndex], a

        # 	farcall LoadHallOfFameTeams

        # self.LeaguePCShowTeam()
        # Stack operation: pop bc
        # Jump to c, .doneShowingTeams
        self.HL = wHoFTeamIndex2
        # 	inc [hl]

        self.A = [hl]
        # Compare A with b
        # Jump to nz, .loop
        # .doneShowingTeams

        # Stack operation: pop af
        # 	ldh [hTileAnimations], a

        # Stack operation: pop af
        # 	ld [wUpdateSpritesEnabled], a

        # Stack operation: pop hl
        # 	res BIT_NO_TEXT_DELAY, [hl]

        # self.GBPalWhiteOutWithDelay3()
        # self.ClearScreen()
        # self.RunDefaultPaletteCommand()
        # Jump to GBPalNormal
        # 

        # LABEL: LeaguePCShowTeam
        self.C = 0xPARTY_LENGT
        # .loop

        # Stack operation: push bc
        # self.LeaguePCShowMon()
        # self.WaitForTextScrollButtonPress()
        # 	ldh a, [hJoyHeld]

        # 	bit B_PAD_B, a

        # Jump to nz, .exit
        self.HL = wHallOfFame + HOF_MON
        self.DE = wHallOfFame
        self.BC = HOF_TEAM - HOF_MON
        # self.CopyData()
        # Stack operation: pop bc
        self.A = [wHallOfFame + 0]
        # Compare A with $ff
        # Jump to z, .done
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        # .done

        self.A = self.A & self.A
        return
        # .exit

        # Stack operation: pop bc
        # 	scf

        return
        # 

        # LABEL: LeaguePCShowMon
        # self.GBPalWhiteOutWithDelay3()
        # self.ClearScreen()
        self.HL = wHallOfFame
        self.A = [hli]
        # 	ld [wHoFMonSpecies], a

        # 	ld [wCurPartySpecies], a

        # 	ld [wCurSpecies], a

        # 	ld [wBattleMonSpecies2], a

        # 	ld [wWholeScreenPaletteMonSpecies], a

        self.A = [hli]
        # 	ld [wHoFMonLevel], a

        self.DE = wNameBuffer
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        self.B = SET_PAL_POKEMON_WHOLE_SCREEN
        self.C = 0
        # self.RunPaletteCommand()
        # 	hlcoord 12, 5

        # self.GetMonHeader()
        # self.LoadFrontSpriteByMonIndex()
        # self.GBPalNormal()
        # 	hlcoord 0, 13

        self.B = 2
        self.C = 0x12
        # self.TextBoxBorder()
        # 	hlcoord 1, 15

        self.DE = HallOfFameNoText
        # self.PlaceString()
        # 	hlcoord 16, 15

        self.DE = wHoFTeamNo
        # 	lb bc, 1, 3

        # self.PrintNumber()
        # 	farjp HoFDisplayMonInfo

        # 

        # LABEL: HallOfFameNoText
        # 	db "HALL OF FAME No   @"

        # 

        # LABEL: AccessedHoFPCText
        # 	text_far _AccessedHoFPCText

        # 	text_end


