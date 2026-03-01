class Z80_data_pokemon_base_stats_machamp:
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
        # 	db DEX_MACHAMP ; pokedex id

        # 

        # 	db  90, 130,  80,  55,  65

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db FIGHTING, FIGHTING ; type

        # 	db 45 ; catch rate

        # 	db 193 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/machamp.pic", 0, 1 ; sprite dimensions

        # 	dw MachampPicFront, MachampPicBack

        # 

        # 	db KARATE_CHOP, LOW_KICK, LEER, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm MEGA_PUNCH,   MEGA_KICK,    TOXIC,        BODY_SLAM,    TAKE_DOWN,    \

        # 	     DOUBLE_EDGE,  HYPER_BEAM,   SUBMISSION,   COUNTER,      SEISMIC_TOSS, \

        # 	     RAGE,         EARTHQUAKE,   FISSURE,      DIG,          MIMIC,        \

        # 	     DOUBLE_TEAM,  BIDE,         METRONOME,    FIRE_BLAST,   SKULL_BASH,   \

        # 	     REST,         ROCK_SLIDE,   SUBSTITUTE,   STRENGTH

        # 	; end

        # 

        # 	db 0 ; padding


