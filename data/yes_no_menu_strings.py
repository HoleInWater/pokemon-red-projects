class Z80_data_yes_no_menu_strings:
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
        # MACRO two_option_menu

        # 	db \1, \2, \3

        # 	dw \4

        # ENDM

        # 

        # LABEL: TwoOptionMenuStrings
        # ; entries correspond to *_MENU constants

        # 	table_width 5

        # 	; width, height, blank line before first menu item?, text pointer

        # 	two_option_menu 4, 3, FALSE, .YesNoMenu

        # 	two_option_menu 6, 3, FALSE, .NorthWestMenu

        # 	two_option_menu 6, 3, FALSE, .SouthEastMenu

        # 	two_option_menu 6, 3, FALSE, .YesNoMenu

        # 	two_option_menu 6, 3, FALSE, .NorthEastMenu

        # 	two_option_menu 7, 3, FALSE, .TradeCancelMenu

        # 	two_option_menu 7, 4, TRUE,  .HealCancelMenu

        # 	two_option_menu 4, 3, FALSE, .NoYesMenu

        # 	assert_table_length NUM_TWO_OPTION_MENUS

        # 

        # LABEL: .NoYesMenu
        # 	db   "NO"

        # 	next "YES@"

        # 

        # LABEL: .YesNoMenu
        # 	db   "YES"

        # 	next "NO@"

        # 

        # LABEL: .NorthWestMenu
        # 	db   "NORTH"

        # 	next "WEST@"

        # 

        # LABEL: .SouthEastMenu
        # 	db   "SOUTH"

        # 	next "EAST@"

        # 

        # LABEL: .NorthEastMenu
        # 	db   "NORTH"

        # 	next "EAST@"

        # 

        # LABEL: .TradeCancelMenu
        # 	db   "TRADE"

        # 	next "CANCEL@"

        # 

        # LABEL: .HealCancelMenu
        # 	db   "HEAL"

        # 	next "CANCEL@"


