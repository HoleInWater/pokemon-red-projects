class Z80_data_pokemon_base_stats_seaking:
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
        # 	db DEX_SEAKING ; pokedex id

        # 

        # 	db  80,  92,  65,  68,  80

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db WATER, WATER ; type

        # 	db 60 ; catch rate

        # 	db 170 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/seaking.pic", 0, 1 ; sprite dimensions

        # 	dw SeakingPicFront, SeakingPicBack

        # 

        # 	db PECK, TAIL_WHIP, SUPERSONIC, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        HORN_DRILL,   TAKE_DOWN,    DOUBLE_EDGE,  BUBBLEBEAM,   \

        # 	     WATER_GUN,    ICE_BEAM,     BLIZZARD,     HYPER_BEAM,   RAGE,         \

        # 	     MIMIC,        DOUBLE_TEAM,  BIDE,         SWIFT,        SKULL_BASH,   \

        # 	     REST,         SUBSTITUTE,   SURF

        # 	; end

        # 

        # 	db 0 ; padding


