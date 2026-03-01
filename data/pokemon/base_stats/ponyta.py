class Z80_data_pokemon_base_stats_ponyta:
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
        # 	db DEX_PONYTA ; pokedex id

        # 

        # 	db  50,  85,  55,  90,  65

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db FIRE, FIRE ; type

        # 	db 190 ; catch rate

        # 	db 152 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/ponyta.pic", 0, 1 ; sprite dimensions

        # 	dw PonytaPicFront, PonytaPicBack

        # 

        # 	db EMBER, NO_MOVE, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        HORN_DRILL,   BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  \

        # 	     RAGE,         MIMIC,        DOUBLE_TEAM,  REFLECT,      BIDE,         \

        # 	     FIRE_BLAST,   SWIFT,        SKULL_BASH,   REST,         SUBSTITUTE

        # 	; end

        # 

        # 	db 0 ; padding


