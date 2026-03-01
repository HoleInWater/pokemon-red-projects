class Z80_data_pokemon_base_stats_lapras:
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
        # 	db DEX_LAPRAS ; pokedex id

        # 

        # 	db 130,  85,  80,  60,  95

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db WATER, ICE ; type

        # 	db 45 ; catch rate

        # 	db 219 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/lapras.pic", 0, 1 ; sprite dimensions

        # 	dw LaprasPicFront, LaprasPicBack

        # 

        # 	db WATER_GUN, GROWL, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        HORN_DRILL,   BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  \

        # 	     BUBBLEBEAM,   WATER_GUN,    ICE_BEAM,     BLIZZARD,     HYPER_BEAM,   \

        # 	     RAGE,         SOLARBEAM,    DRAGON_RAGE,  THUNDERBOLT,  THUNDER,      \

        # 	     PSYCHIC_M,    MIMIC,        DOUBLE_TEAM,  REFLECT,      BIDE,         \

        # 	     SKULL_BASH,   REST,         PSYWAVE,      SUBSTITUTE,   SURF,         \

        # 	     STRENGTH

        # 	; end

        # 

        # 	db 0 ; padding


