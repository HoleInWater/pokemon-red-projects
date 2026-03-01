class Z80_data_pokemon_base_stats_graveler:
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
        # 	db DEX_GRAVELER ; pokedex id

        # 

        # 	db  55,  95, 115,  35,  45

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db ROCK, GROUND ; type

        # 	db 120 ; catch rate

        # 	db 134 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/graveler.pic", 0, 1 ; sprite dimensions

        # 	dw GravelerPicFront, GravelerPicBack

        # 

        # 	db TACKLE, DEFENSE_CURL, NO_MOVE, NO_MOVE ; level 1 learnset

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


