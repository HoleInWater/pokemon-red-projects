class Z80_data_pokemon_base_stats_seadra:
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
        # 	db DEX_SEADRA ; pokedex id

        # 

        # 	db  55,  65,  95,  85,  95

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db WATER, WATER ; type

        # 	db 75 ; catch rate

        # 	db 155 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/seadra.pic", 0, 1 ; sprite dimensions

        # 	dw SeadraPicFront, SeadraPicBack

        # 

        # 	db BUBBLE, SMOKESCREEN, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        TAKE_DOWN,    DOUBLE_EDGE,  BUBBLEBEAM,   WATER_GUN,    \

        # 	     ICE_BEAM,     BLIZZARD,     HYPER_BEAM,   RAGE,         MIMIC,        \

        # 	     DOUBLE_TEAM,  BIDE,         SWIFT,        SKULL_BASH,   REST,         \

        # 	     SUBSTITUTE,   SURF

        # 	; end

        # 

        # 	db 0 ; padding


