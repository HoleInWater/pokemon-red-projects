class Z80_home_start_menu:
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
        # LABEL: DisplayStartMenu:
        self.A = BANK(StartMenu_Pokedex)
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        self.A = [wWalkBikeSurfState]  #  walking/biking/surfing
        # 	ld [wWalkBikeSurfStateCopy], a

        self.A = SFX_START_MENU
        # self.PlaySound()
        # 

        # LABEL: RedisplayStartMenu:
        # 	farcall DrawStartMenu

        # 	farcall PrintSafariZoneSteps ; print Safari Zone info, if in Safari Zone

        # self.UpdateSprites()
        # .loop

        # self.HandleMenuInput()
        self.B = self.A
        # .checkIfUpPressed

        # 	bit B_PAD_UP, a

        # Jump to z, .checkIfDownPressed
        self.A = [wCurrentMenuItem]  #  menu selection
        self.A = self.A & self.A
        # Jump to nz, .loop
        self.A = [wLastMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .loop
        # ; if the player pressed tried to go past the top item, wrap around to the bottom

        # 	CheckEvent EVENT_GOT_POKEDEX

        self.A = 6  #  there are 7 menu items with the pokedex, so the max index is 6
        # Jump to nz, .wrapMenuItemId
        self.A = (self.A - 1) & 0xFF  #  there are only 6 menu items without the pokedex
        # .wrapMenuItemId

        # 	ld [wCurrentMenuItem], a

        # self.EraseMenuCursor()
        # Jump to .loop
        # .checkIfDownPressed

        # 	bit B_PAD_DOWN, a

        # Jump to z, .buttonPressed
        # ; if the player pressed tried to go past the bottom item, wrap around to the top

        # 	CheckEvent EVENT_GOT_POKEDEX

        self.A = [wCurrentMenuItem]
        self.C = 7  #  there are 7 menu items with the pokedex
        # Jump to nz, .checkIfPastBottom
        self.C = (self.C - 1) & 0xFF  #  there are only 6 menu items without the pokedex
        # .checkIfPastBottom

        # Compare A with c
        # Jump to nz, .loop
        # ; the player went past the bottom, so wrap to the top

        self.A = 0
        # 	ld [wCurrentMenuItem], a

        # self.EraseMenuCursor()
        # Jump to .loop
        # .buttonPressed ; A, B, or Start button pressed

        # self.PlaceUnfilledArrowMenuCursor()
        self.A = [wCurrentMenuItem]
        # 	ld [wBattleAndStartSavedMenuItem], a ; save current menu selection

        self.A = self.B
        self.A = self.A & PAD_B | PAD_START  #  was the Start button or B button pressed?
        # Jump to nz, CloseStartMenu
        # self.SaveScreenTilesToBuffer2()  #  copy background from wTileMap to wTileMapBackup2
        # 	CheckEvent EVENT_GOT_POKEDEX

        self.A = [wCurrentMenuItem]
        # Jump to nz, .displayMenuItem
        self.A = (self.A + 1) & 0xFF  #  adjust position to account for missing pokedex menu item
        # .displayMenuItem

        # Compare A with 0
        # Jump to z, StartMenu_Pokedex
        # Compare A with 1
        # Jump to z, StartMenu_Pokemon
        # Compare A with 2
        # Jump to z, StartMenu_Item
        # Compare A with 3
        # Jump to z, StartMenu_TrainerInfo
        # Compare A with 4
        # Jump to z, StartMenu_SaveReset
        # Compare A with 5
        # Jump to z, StartMenu_Option
        # 

        # ; EXIT falls through to here

        # LABEL: CloseStartMenu:
        # self.Joypad()
        # 	ldh a, [hJoyPressed]

        # 	bit B_PAD_A, a

        # Jump to nz, CloseStartMenu
        # self.LoadTextBoxTilePatterns()
        # Jump to CloseTextDisplay

