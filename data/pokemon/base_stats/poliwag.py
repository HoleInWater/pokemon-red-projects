class Z80_data_pokemon_base_stats_poliwag:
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
        # 	db DEX_POLIWAG ; pokedex id

        # 

        # 	db  40,  50,  40,  90,  40

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db WATER, WATER ; type

        # 	db 255 ; catch rate

        # 	db 77 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/poliwag.pic", 0, 1 ; sprite dimensions

        # 	dw PoliwagPicFront, PoliwagPicBack

        # 

        # 	db BUBBLE, NO_MOVE, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  BUBBLEBEAM,   \

        # 	     WATER_GUN,    ICE_BEAM,     BLIZZARD,     RAGE,         PSYCHIC_M,    \

        # 	     MIMIC,        DOUBLE_TEAM,  BIDE,         SKULL_BASH,   REST,         \

        # 	     PSYWAVE,      SUBSTITUTE,   SURF

        # 	; end

        # 

        # 	db 0 ; padding


