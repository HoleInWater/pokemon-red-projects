class Z80_data_pokemon_base_stats_parasect:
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
        # 	db DEX_PARASECT ; pokedex id

        # 

        # 	db  60,  95,  80,  30,  80

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db BUG, GRASS ; type

        # 	db 75 ; catch rate

        # 	db 128 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/parasect.pic", 0, 1 ; sprite dimensions

        # 	dw ParasectPicFront, ParasectPicBack

        # 

        # 	db SCRATCH, STUN_SPORE, LEECH_LIFE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm SWORDS_DANCE, TOXIC,        BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  \

        # 	     HYPER_BEAM,   RAGE,         MEGA_DRAIN,   SOLARBEAM,    DIG,          \

        # 	     MIMIC,        DOUBLE_TEAM,  REFLECT,      BIDE,         SKULL_BASH,   \

        # 	     REST,         SUBSTITUTE,   CUT

        # 	; end

        # 

        # 	db 0 ; padding


