class Z80_data_pokemon_base_stats_goldeen:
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
        # 	db DEX_GOLDEEN ; pokedex id

        # 

        # 	db  45,  67,  60,  63,  50

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db WATER, WATER ; type

        # 	db 225 ; catch rate

        # 	db 111 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/goldeen.pic", 0, 1 ; sprite dimensions

        # 	dw GoldeenPicFront, GoldeenPicBack

        # 

        # 	db PECK, TAIL_WHIP, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        HORN_DRILL,   TAKE_DOWN,    DOUBLE_EDGE,  BUBBLEBEAM,   \

        # 	     WATER_GUN,    ICE_BEAM,     BLIZZARD,     RAGE,         MIMIC,        \

        # 	     DOUBLE_TEAM,  BIDE,         SWIFT,        SKULL_BASH,   REST,         \

        # 	     SUBSTITUTE,   SURF

        # 	; end

        # 

        # 	db 0 ; padding


