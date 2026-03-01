class Z80_data_pokemon_base_stats_chansey:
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
        # 	db DEX_CHANSEY ; pokedex id

        # 

        # 	db 250,   5,   5,  50, 105

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db NORMAL, NORMAL ; type

        # 	db 30 ; catch rate

        # 	db 255 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/chansey.pic", 0, 1 ; sprite dimensions

        # 	dw ChanseyPicFront, ChanseyPicBack

        # 

        # 	db POUND, DOUBLESLAP, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm MEGA_PUNCH,   MEGA_KICK,    TOXIC,        BODY_SLAM,    TAKE_DOWN,    \

        # 	     DOUBLE_EDGE,  BUBBLEBEAM,   WATER_GUN,    ICE_BEAM,     BLIZZARD,     \

        # 	     HYPER_BEAM,   SUBMISSION,   COUNTER,      SEISMIC_TOSS, RAGE,         \

        # 	     SOLARBEAM,    THUNDERBOLT,  THUNDER,      PSYCHIC_M,    TELEPORT,     \

        # 	     MIMIC,        DOUBLE_TEAM,  REFLECT,      BIDE,         METRONOME,    \

        # 	     EGG_BOMB,     FIRE_BLAST,   SKULL_BASH,   SOFTBOILED,   REST,         \

        # 	     THUNDER_WAVE, PSYWAVE,      TRI_ATTACK,   SUBSTITUTE,   STRENGTH,     \

        # 	     FLASH

        # 	; end

        # 

        # 	db 0 ; padding


