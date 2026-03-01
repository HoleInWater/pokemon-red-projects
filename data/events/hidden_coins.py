class Z80_data_events_hidden_coins:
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
        # MACRO hidden_coin

        # 	db \1, \3, \2

        # ENDM

        # 

        # LABEL: HiddenCoinCoords
        # 	table_width 3

        # 	; map id, x, y

        # 	hidden_coin GAME_CORNER,  0,  8

        # 	hidden_coin GAME_CORNER,  1, 16

        # 	hidden_coin GAME_CORNER,  3, 11

        # 	hidden_coin GAME_CORNER,  3, 14

        # 	hidden_coin GAME_CORNER,  4, 12

        # 	hidden_coin GAME_CORNER,  9, 12

        # 	hidden_coin GAME_CORNER,  9, 15

        # 	hidden_coin GAME_CORNER, 16, 14

        # 	hidden_coin GAME_CORNER, 10, 16

        # 	hidden_coin GAME_CORNER, 11,  7

        # 	hidden_coin GAME_CORNER, 15,  8

        # 	hidden_coin GAME_CORNER, 12, 15

        # 	assert_max_table_length MAX_HIDDEN_COINS

        # 	db -1 ; end


