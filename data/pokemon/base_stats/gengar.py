class Z80_data_pokemon_base_stats_gengar:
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
        # 	db DEX_GENGAR ; pokedex id

        # 

        # 	db  60,  65,  60, 110, 130

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db GHOST, POISON ; type

        # 	db 45 ; catch rate

        # 	db 190 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/gengar.pic", 0, 1 ; sprite dimensions

        # 	dw GengarPicFront, GengarPicBack

        # 

        # 	db LICK, CONFUSE_RAY, NIGHT_SHADE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm MEGA_PUNCH,   MEGA_KICK,    TOXIC,        BODY_SLAM,    TAKE_DOWN,    \

        # 	     DOUBLE_EDGE,  HYPER_BEAM,   SUBMISSION,   COUNTER,      SEISMIC_TOSS, \

        # 	     RAGE,         MEGA_DRAIN,   THUNDERBOLT,  THUNDER,      PSYCHIC_M,    \

        # 	     MIMIC,        DOUBLE_TEAM,  BIDE,         METRONOME,    SELFDESTRUCT, \

        # 	     SKULL_BASH,   DREAM_EATER,  REST,         PSYWAVE,      EXPLOSION,    \

        # 	     SUBSTITUTE,   STRENGTH

        # 	; end

        # 

        # 	db 0 ; padding


