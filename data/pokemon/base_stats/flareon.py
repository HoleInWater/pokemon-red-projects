class Z80_data_pokemon_base_stats_flareon:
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
        # 	db DEX_FLAREON ; pokedex id

        # 

        # 	db  65, 130,  60,  65, 110

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db FIRE, FIRE ; type

        # 	db 45 ; catch rate

        # 	db 198 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/flareon.pic", 0, 1 ; sprite dimensions

        # 	dw FlareonPicFront, FlareonPicBack

        # 

        # 	db TACKLE, SAND_ATTACK, QUICK_ATTACK, EMBER ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  HYPER_BEAM,   \

        # 	     RAGE,         MIMIC,        DOUBLE_TEAM,  REFLECT,      BIDE,         \

        # 	     FIRE_BLAST,   SWIFT,        SKULL_BASH,   REST,         SUBSTITUTE

        # 	; end

        # 

        # 	db 0 ; padding


