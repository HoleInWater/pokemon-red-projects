class Z80_data_pokemon_base_stats_gyarados:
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
        # 	db DEX_GYARADOS ; pokedex id

        # 

        # 	db  95, 125,  79,  81, 100

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db WATER, FLYING ; type

        # 	db 45 ; catch rate

        # 	db 214 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/gyarados.pic", 0, 1 ; sprite dimensions

        # 	dw GyaradosPicFront, GyaradosPicBack

        # 

        # 	db BITE, DRAGON_RAGE, LEER, HYDRO_PUMP ; level 1 learnset

        # 	db GROWTH_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  BUBBLEBEAM,   \

        # 	     WATER_GUN,    ICE_BEAM,     BLIZZARD,     HYPER_BEAM,   RAGE,         \

        # 	     DRAGON_RAGE,  THUNDERBOLT,  THUNDER,      MIMIC,        DOUBLE_TEAM,  \

        # 	     REFLECT,      BIDE,         FIRE_BLAST,   SKULL_BASH,   REST,         \

        # 	     SUBSTITUTE,   SURF,         STRENGTH

        # 	; end

        # 

        # 	db 0 ; padding


