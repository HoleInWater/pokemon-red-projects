class Z80_data_pokemon_base_stats_gastly:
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
        # 	db DEX_GASTLY ; pokedex id

        # 

        # 	db  30,  35,  30,  80, 100

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db GHOST, POISON ; type

        # 	db 190 ; catch rate

        # 	db 95 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/gastly.pic", 0, 1 ; sprite dimensions

        # 	dw GastlyPicFront, GastlyPicBack

        # 

        # 	db LICK, CONFUSE_RAY, NIGHT_SHADE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        RAGE,         MEGA_DRAIN,   THUNDERBOLT,  THUNDER,      \

        # 	     PSYCHIC_M,    MIMIC,        DOUBLE_TEAM,  BIDE,         SELFDESTRUCT, \

        # 	     DREAM_EATER,  REST,         PSYWAVE,      EXPLOSION,    SUBSTITUTE

        # 	; end

        # 

        # 	db 0 ; padding


