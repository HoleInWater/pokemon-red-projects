class Z80_engine_menus_draw_start_menu:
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
        # ; function that displays the start menu

        # LABEL: DrawStartMenu:
        # 	CheckEvent EVENT_GOT_POKEDEX

        # ; menu with pokedex

        # 	hlcoord 10, 0

        self.B = 0x0e
        self.C = 0x08
        # Jump to nz, .drawTextBoxBorder
        # ; shorter menu if the player doesn't have the pokedex

        # 	hlcoord 10, 0

        self.B = 0x0c
        self.C = 0x08
        # .drawTextBoxBorder

        # self.TextBoxBorder()
        self.A = PAD_DOWN | PAD_UP | PAD_START | PAD_B | PAD_A
        # 	ld [wMenuWatchedKeys], a

        self.A = 0x02
        # 	ld [wTopMenuItemY], a ; Y position of first menu choice

        self.A = 0x0b
        # 	ld [wTopMenuItemX], a ; X position of first menu choice

        self.A = [wBattleAndStartSavedMenuItem]  #  remembered menu selection from last time
        # 	ld [wCurrentMenuItem], a

        # 	ld [wLastMenuItem], a

        self.A = 0
        # 	ld [wMenuWatchMovingOutOfBounds], a

        self.HL = wStatusFlags5
        # 	set BIT_NO_TEXT_DELAY, [hl]

        # 	hlcoord 12, 2

        # 	CheckEvent EVENT_GOT_POKEDEX

        # ; case for not having pokedex

        self.A = 0x06
        # Jump to z, .storeMenuItemCount
        # ; case for having pokedex

        self.DE = StartMenuPokedexText
        # self.PrintStartMenuItem()
        self.A = 0x07
        # .storeMenuItemCount

        # 	ld [wMaxMenuItem], a ; number of menu items

        self.DE = StartMenuPokemonText
        # self.PrintStartMenuItem()
        self.DE = StartMenuItemText
        # self.PrintStartMenuItem()
        self.DE = wPlayerName  #  player's name
        # self.PrintStartMenuItem()
        self.A = [wStatusFlags4]
        # 	bit BIT_LINK_CONNECTED, a

        # ; case for not using link feature

        self.DE = StartMenuSaveText
        # Jump to z, .printSaveOrResetText
        # ; case for using link feature

        self.DE = StartMenuResetText
        # .printSaveOrResetText

        # self.PrintStartMenuItem()
        self.DE = StartMenuOptionText
        # self.PrintStartMenuItem()
        self.DE = StartMenuExitText
        # self.PlaceString()
        self.HL = wStatusFlags5
        # 	res BIT_NO_TEXT_DELAY, [hl]

        return
        # 

        # LABEL: StartMenuPokedexText
        # 	db "POKéDEX@"

        # 

        # LABEL: StartMenuPokemonText
        # 	db "POKéMON@"

        # 

        # LABEL: StartMenuItemText
        # 	db "ITEM@"

        # 

        # LABEL: StartMenuSaveText
        # 	db "SAVE@"

        # 

        # LABEL: StartMenuResetText
        # 	db "RESET@"

        # 

        # LABEL: StartMenuExitText
        # 	db "EXIT@"

        # 

        # LABEL: StartMenuOptionText
        # 	db "OPTION@"

        # 

        # LABEL: PrintStartMenuItem
        # Stack operation: push hl
        # self.PlaceString()
        # Stack operation: pop hl
        self.DE = SCREEN_WIDTH * 2
        self.HL = (self.HL + DE) & 0xFF
        return

