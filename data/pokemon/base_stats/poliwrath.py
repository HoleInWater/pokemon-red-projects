class Z80_data_pokemon_base_stats_poliwrath:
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
        # 	db DEX_POLIWRATH ; pokedex id

        # 

        # 	db  90,  85,  95,  70,  70

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db WATER, FIGHTING ; type

        # 	db 45 ; catch rate

        # 	db 185 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/poliwrath.pic", 0, 1 ; sprite dimensions

        # 	dw PoliwrathPicFront, PoliwrathPicBack

        # 

        # 	db HYPNOSIS, WATER_GUN, DOUBLESLAP, BODY_SLAM ; level 1 learnset

        # 	db GROWTH_MEDIUM_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm MEGA_PUNCH,   MEGA_KICK,    TOXIC,        BODY_SLAM,    TAKE_DOWN,    \

        # 	     DOUBLE_EDGE,  BUBBLEBEAM,   WATER_GUN,    ICE_BEAM,     BLIZZARD,     \

        # 	     HYPER_BEAM,   SUBMISSION,   COUNTER,      SEISMIC_TOSS, RAGE,         \

        # 	     EARTHQUAKE,   FISSURE,      PSYCHIC_M,    MIMIC,        DOUBLE_TEAM,  \

        # 	     BIDE,         METRONOME,    SKULL_BASH,   REST,         PSYWAVE,      \

        # 	     SUBSTITUTE,   SURF,         STRENGTH

        # 	; end

        # 

        # 	db 0 ; padding


