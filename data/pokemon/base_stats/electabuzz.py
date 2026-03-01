class Z80_data_pokemon_base_stats_electabuzz:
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
        # 	db DEX_ELECTABUZZ ; pokedex id

        # 

        # 	db  65,  83,  57, 105,  85

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db ELECTRIC, ELECTRIC ; type

        # 	db 45 ; catch rate

        # 	db 156 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/electabuzz.pic", 0, 1 ; sprite dimensions

        # 	dw ElectabuzzPicFront, ElectabuzzPicBack

        # 

        # 	db QUICK_ATTACK, LEER, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm MEGA_PUNCH,   MEGA_KICK,    TOXIC,        BODY_SLAM,    TAKE_DOWN,    \

        # 	     DOUBLE_EDGE,  HYPER_BEAM,   SUBMISSION,   COUNTER,      SEISMIC_TOSS, \

        # 	     RAGE,         THUNDERBOLT,  THUNDER,      PSYCHIC_M,    TELEPORT,     \

        # 	     MIMIC,        DOUBLE_TEAM,  REFLECT,      BIDE,         METRONOME,    \

        # 	     SWIFT,        SKULL_BASH,   REST,         THUNDER_WAVE, PSYWAVE,      \

        # 	     SUBSTITUTE,   STRENGTH,     FLASH

        # 	; end

        # 

        # 	db 0 ; padding


