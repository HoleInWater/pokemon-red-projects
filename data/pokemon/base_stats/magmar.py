class Z80_data_pokemon_base_stats_magmar:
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
        # 	db DEX_MAGMAR ; pokedex id

        # 

        # 	db  65,  95,  57,  93,  85

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db FIRE, FIRE ; type

        # 	db 45 ; catch rate

        # 	db 167 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/magmar.pic", 0, 1 ; sprite dimensions

        # 	dw MagmarPicFront, MagmarPicBack

        # 

        # 	db EMBER, NO_MOVE, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm MEGA_PUNCH,   MEGA_KICK,    TOXIC,        BODY_SLAM,    TAKE_DOWN,    \

        # 	     DOUBLE_EDGE,  HYPER_BEAM,   SUBMISSION,   COUNTER,      SEISMIC_TOSS, \

        # 	     RAGE,         PSYCHIC_M,    TELEPORT,     MIMIC,        DOUBLE_TEAM,  \

        # 	     BIDE,         METRONOME,    FIRE_BLAST,   SKULL_BASH,   REST,         \

        # 	     PSYWAVE,      SUBSTITUTE,   STRENGTH

        # 	; end

        # 

        # 	db 0 ; padding


