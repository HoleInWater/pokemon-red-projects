class Z80_data_pokemon_base_stats_rhydon:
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
        # 	db DEX_RHYDON ; pokedex id

        # 

        # 	db 105, 130, 120,  40,  45

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db GROUND, ROCK ; type

        # 	db 60 ; catch rate

        # 	db 204 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/rhydon.pic", 0, 1 ; sprite dimensions

        # 	dw RhydonPicFront, RhydonPicBack

        # 

        # 	db HORN_ATTACK, STOMP, TAIL_WHIP, FURY_ATTACK ; level 1 learnset

        # 	db GROWTH_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm MEGA_PUNCH,   MEGA_KICK,    TOXIC,        HORN_DRILL,   BODY_SLAM,    \

        # 	     TAKE_DOWN,    DOUBLE_EDGE,  BUBBLEBEAM,   WATER_GUN,    ICE_BEAM,     \

        # 	     BLIZZARD,     HYPER_BEAM,   PAY_DAY,      SUBMISSION,   COUNTER,      \

        # 	     SEISMIC_TOSS, RAGE,         THUNDERBOLT,  THUNDER,      EARTHQUAKE,   \

        # 	     FISSURE,      DIG,          MIMIC,        DOUBLE_TEAM,  BIDE,         \

        # 	     FIRE_BLAST,   SKULL_BASH,   REST,         ROCK_SLIDE,   SUBSTITUTE,   \

        # 	     SURF,         STRENGTH

        # 	; end

        # 

        # 	db 0 ; padding


