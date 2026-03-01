class Z80_data_pokemon_base_stats_dewgong:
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
        # 	db DEX_DEWGONG ; pokedex id

        # 

        # 	db  90,  70,  80,  70,  95

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db WATER, ICE ; type

        # 	db 75 ; catch rate

        # 	db 176 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/dewgong.pic", 0, 1 ; sprite dimensions

        # 	dw DewgongPicFront, DewgongPicBack

        # 

        # 	db HEADBUTT, GROWL, AURORA_BEAM, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        HORN_DRILL,   BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  \

        # 	     BUBBLEBEAM,   WATER_GUN,    ICE_BEAM,     BLIZZARD,     HYPER_BEAM,   \

        # 	     PAY_DAY,      RAGE,         MIMIC,        DOUBLE_TEAM,  BIDE,         \

        # 	     SKULL_BASH,   REST,         SUBSTITUTE,   SURF,         STRENGTH

        # 	; end

        # 

        # 	db 0 ; padding


