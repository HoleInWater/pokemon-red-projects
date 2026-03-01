class Z80_data_pokemon_base_stats_ninetales:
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
        # 	db DEX_NINETALES ; pokedex id

        # 

        # 	db  73,  76,  75, 100, 100

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db FIRE, FIRE ; type

        # 	db 75 ; catch rate

        # 	db 178 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/ninetales.pic", 0, 1 ; sprite dimensions

        # 	dw NinetalesPicFront, NinetalesPicBack

        # 

        # 	db EMBER, TAIL_WHIP, QUICK_ATTACK, ROAR ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  HYPER_BEAM,   \

        # 	     RAGE,         DIG,          MIMIC,        DOUBLE_TEAM,  REFLECT,      \

        # 	     BIDE,         FIRE_BLAST,   SWIFT,        SKULL_BASH,   REST,         \

        # 	     SUBSTITUTE

        # 	; end

        # 

        # 	db 0 ; padding


