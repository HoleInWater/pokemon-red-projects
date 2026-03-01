class Z80_data_pokemon_base_stats_raichu:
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
        # 	db DEX_RAICHU ; pokedex id

        # 

        # 	db  60,  90,  55, 100,  90

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db ELECTRIC, ELECTRIC ; type

        # 	db 75 ; catch rate

        # 	db 122 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/raichu.pic", 0, 1 ; sprite dimensions

        # 	dw RaichuPicFront, RaichuPicBack

        # 

        # 	db THUNDERSHOCK, GROWL, THUNDER_WAVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm MEGA_PUNCH,   MEGA_KICK,    TOXIC,        BODY_SLAM,    TAKE_DOWN,    \

        # 	     DOUBLE_EDGE,  HYPER_BEAM,   PAY_DAY,      SUBMISSION,   SEISMIC_TOSS, \

        # 	     RAGE,         THUNDERBOLT,  THUNDER,      MIMIC,        DOUBLE_TEAM,  \

        # 	     REFLECT,      BIDE,         SWIFT,        SKULL_BASH,   REST,         \

        # 	     THUNDER_WAVE, SUBSTITUTE,   FLASH

        # 	; end

        # 

        # 	db 0 ; padding


