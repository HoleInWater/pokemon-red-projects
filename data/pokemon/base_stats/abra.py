class Z80_data_pokemon_base_stats_abra:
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
        # 	db DEX_ABRA ; pokedex id

        # 

        # 	db  25,  20,  15,  90, 105

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db PSYCHIC_TYPE, PSYCHIC_TYPE ; type

        # 	db 200 ; catch rate

        # 	db 73 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/abra.pic", 0, 1 ; sprite dimensions

        # 	dw AbraPicFront, AbraPicBack

        # 

        # 	db TELEPORT, NO_MOVE, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm MEGA_PUNCH,   MEGA_KICK,    TOXIC,        BODY_SLAM,    TAKE_DOWN,    \

        # 	     DOUBLE_EDGE,  SUBMISSION,   COUNTER,      SEISMIC_TOSS, RAGE,         \

        # 	     PSYCHIC_M,    TELEPORT,     MIMIC,        DOUBLE_TEAM,  REFLECT,      \

        # 	     BIDE,         METRONOME,    SKULL_BASH,   REST,         THUNDER_WAVE, \

        # 	     PSYWAVE,      TRI_ATTACK,   SUBSTITUTE,   FLASH

        # 	; end

        # 

        # 	db 0 ; padding


