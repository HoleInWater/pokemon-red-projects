class Z80_data_pokemon_base_stats_marowak:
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
        # 	db DEX_MAROWAK ; pokedex id

        # 

        # 	db  60,  80, 110,  45,  50

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db GROUND, GROUND ; type

        # 	db 75 ; catch rate

        # 	db 124 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/marowak.pic", 0, 1 ; sprite dimensions

        # 	dw MarowakPicFront, MarowakPicBack

        # 

        # 	db BONE_CLUB, GROWL, LEER, FOCUS_ENERGY ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm MEGA_PUNCH,   MEGA_KICK,    TOXIC,        BODY_SLAM,    TAKE_DOWN,    \

        # 	     DOUBLE_EDGE,  BUBBLEBEAM,   WATER_GUN,    ICE_BEAM,     BLIZZARD,     \

        # 	     HYPER_BEAM,   SUBMISSION,   COUNTER,      SEISMIC_TOSS, RAGE,         \

        # 	     EARTHQUAKE,   FISSURE,      DIG,          MIMIC,        DOUBLE_TEAM,  \

        # 	     BIDE,         FIRE_BLAST,   SKULL_BASH,   REST,         SUBSTITUTE,   \

        # 	     STRENGTH

        # 	; end

        # 

        # 	db 0 ; padding


