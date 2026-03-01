class Z80_data_pokemon_base_stats_tentacool:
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
        # 	db DEX_TENTACOOL ; pokedex id

        # 

        # 	db  40,  40,  35,  70, 100

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db WATER, POISON ; type

        # 	db 190 ; catch rate

        # 	db 105 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/tentacool.pic", 0, 1 ; sprite dimensions

        # 	dw TentacoolPicFront, TentacoolPicBack

        # 

        # 	db ACID, NO_MOVE, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm SWORDS_DANCE, TOXIC,        TAKE_DOWN,    DOUBLE_EDGE,  BUBBLEBEAM,   \

        # 	     WATER_GUN,    ICE_BEAM,     BLIZZARD,     RAGE,         MEGA_DRAIN,   \

        # 	     MIMIC,        DOUBLE_TEAM,  REFLECT,      BIDE,         SKULL_BASH,   \

        # 	     REST,         SUBSTITUTE,   CUT,          SURF

        # 	; end

        # 

        # 	db 0 ; padding


