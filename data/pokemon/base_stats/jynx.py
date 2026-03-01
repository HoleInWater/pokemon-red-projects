class Z80_data_pokemon_base_stats_jynx:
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
        # 	db DEX_JYNX ; pokedex id

        # 

        # 	db  65,  50,  35,  95,  95

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db ICE, PSYCHIC_TYPE ; type

        # 	db 45 ; catch rate

        # 	db 137 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/jynx.pic", 0, 1 ; sprite dimensions

        # 	dw JynxPicFront, JynxPicBack

        # 

        # 	db POUND, LOVELY_KISS, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm MEGA_PUNCH,   MEGA_KICK,    TOXIC,        BODY_SLAM,    TAKE_DOWN,    \

        # 	     DOUBLE_EDGE,  BUBBLEBEAM,   WATER_GUN,    ICE_BEAM,     BLIZZARD,     \

        # 	     HYPER_BEAM,   SUBMISSION,   COUNTER,      SEISMIC_TOSS, RAGE,         \

        # 	     PSYCHIC_M,    TELEPORT,     MIMIC,        DOUBLE_TEAM,  REFLECT,      \

        # 	     BIDE,         METRONOME,    SKULL_BASH,   REST,         PSYWAVE,      \

        # 	     SUBSTITUTE

        # 	; end

        # 

        # 	db 0 ; padding


