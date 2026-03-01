class Z80_data_pokemon_base_stats_kadabra:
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
        # 	db DEX_KADABRA ; pokedex id

        # 

        # 	db  40,  35,  30, 105, 120

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db PSYCHIC_TYPE, PSYCHIC_TYPE ; type

        # 	db 100 ; catch rate

        # 	db 145 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/kadabra.pic", 0, 1 ; sprite dimensions

        # 	dw KadabraPicFront, KadabraPicBack

        # 

        # 	db TELEPORT, CONFUSION, DISABLE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm MEGA_PUNCH,   MEGA_KICK,    TOXIC,        BODY_SLAM,    TAKE_DOWN,    \

        # 	     DOUBLE_EDGE,  SUBMISSION,   COUNTER,      SEISMIC_TOSS, RAGE,         \

        # 	     DIG,          PSYCHIC_M,    TELEPORT,     MIMIC,        DOUBLE_TEAM,  \

        # 	     REFLECT,      BIDE,         METRONOME,    SKULL_BASH,   REST,         \

        # 	     THUNDER_WAVE, PSYWAVE,      TRI_ATTACK,   SUBSTITUTE,   FLASH

        # 	; end

        # 

        # 	db 0 ; padding


