class Z80_data_pokemon_base_stats_jolteon:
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
        # 	db DEX_JOLTEON ; pokedex id

        # 

        # 	db  65,  65,  60, 130, 110

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db ELECTRIC, ELECTRIC ; type

        # 	db 45 ; catch rate

        # 	db 197 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/jolteon.pic", 0, 1 ; sprite dimensions

        # 	dw JolteonPicFront, JolteonPicBack

        # 

        # 	db TACKLE, SAND_ATTACK, QUICK_ATTACK, THUNDERSHOCK ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  HYPER_BEAM,   \

        # 	     RAGE,         THUNDERBOLT,  THUNDER,      MIMIC,        DOUBLE_TEAM,  \

        # 	     REFLECT,      BIDE,         SWIFT,        SKULL_BASH,   REST,         \

        # 	     THUNDER_WAVE, SUBSTITUTE,   FLASH

        # 	; end

        # 

        # 	db 0 ; padding


