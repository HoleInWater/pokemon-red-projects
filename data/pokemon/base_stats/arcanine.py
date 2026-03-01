class Z80_data_pokemon_base_stats_arcanine:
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
        # 	db DEX_ARCANINE ; pokedex id

        # 

        # 	db  90, 110,  80,  95,  80

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db FIRE, FIRE ; type

        # 	db 75 ; catch rate

        # 	db 213 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/arcanine.pic", 0, 1 ; sprite dimensions

        # 	dw ArcaninePicFront, ArcaninePicBack

        # 

        # 	db ROAR, EMBER, LEER, TAKE_DOWN ; level 1 learnset

        # 	db GROWTH_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  HYPER_BEAM,   \

        # 	     RAGE,         DRAGON_RAGE,  DIG,          TELEPORT,     MIMIC,        \

        # 	     DOUBLE_TEAM,  REFLECT,      BIDE,         FIRE_BLAST,   SWIFT,        \

        # 	     SKULL_BASH,   REST,         SUBSTITUTE

        # 	; end

        # 

        # 	db 0 ; padding


