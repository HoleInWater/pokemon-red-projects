class Z80_data_pokemon_base_stats_geodude:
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
        # 	db DEX_GEODUDE ; pokedex id

        # 

        # 	db  40,  80, 100,  20,  30

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db ROCK, GROUND ; type

        # 	db 255 ; catch rate

        # 	db 86 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/geodude.pic", 0, 1 ; sprite dimensions

        # 	dw GeodudePicFront, GeodudePicBack

        # 

        # 	db TACKLE, NO_MOVE, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm MEGA_PUNCH,   TOXIC,        BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  \

        # 	     SUBMISSION,   COUNTER,      SEISMIC_TOSS, RAGE,         EARTHQUAKE,   \

        # 	     FISSURE,      DIG,          MIMIC,        DOUBLE_TEAM,  BIDE,         \

        # 	     METRONOME,    SELFDESTRUCT, FIRE_BLAST,   REST,         EXPLOSION,    \

        # 	     ROCK_SLIDE,   SUBSTITUTE,   STRENGTH

        # 	; end

        # 

        # 	db 0 ; padding


