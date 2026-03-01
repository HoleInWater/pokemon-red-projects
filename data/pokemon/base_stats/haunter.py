class Z80_data_pokemon_base_stats_haunter:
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
        # 	db DEX_HAUNTER ; pokedex id

        # 

        # 	db  45,  50,  45,  95, 115

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db GHOST, POISON ; type

        # 	db 90 ; catch rate

        # 	db 126 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/haunter.pic", 0, 1 ; sprite dimensions

        # 	dw HaunterPicFront, HaunterPicBack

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


