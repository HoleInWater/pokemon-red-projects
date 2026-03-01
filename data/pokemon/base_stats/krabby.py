class Z80_data_pokemon_base_stats_krabby:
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
        # 	db DEX_KRABBY ; pokedex id

        # 

        # 	db  30, 105,  90,  50,  25

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db WATER, WATER ; type

        # 	db 225 ; catch rate

        # 	db 115 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/krabby.pic", 0, 1 ; sprite dimensions

        # 	dw KrabbyPicFront, KrabbyPicBack

        # 

        # 	db BUBBLE, LEER, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm SWORDS_DANCE, TOXIC,        BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  \

        # 	     BUBBLEBEAM,   WATER_GUN,    ICE_BEAM,     BLIZZARD,     RAGE,         \

        # 	     MIMIC,        DOUBLE_TEAM,  BIDE,         REST,         SUBSTITUTE,   \

        # 	     CUT,          SURF,         STRENGTH

        # 	; end

        # 

        # 	db 0 ; padding


