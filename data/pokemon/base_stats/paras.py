class Z80_data_pokemon_base_stats_paras:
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
        # 	db DEX_PARAS ; pokedex id

        # 

        # 	db  35,  70,  55,  25,  55

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db BUG, GRASS ; type

        # 	db 190 ; catch rate

        # 	db 70 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/paras.pic", 0, 1 ; sprite dimensions

        # 	dw ParasPicFront, ParasPicBack

        # 

        # 	db SCRATCH, NO_MOVE, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm SWORDS_DANCE, TOXIC,        BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  \

        # 	     RAGE,         MEGA_DRAIN,   SOLARBEAM,    DIG,          MIMIC,        \

        # 	     DOUBLE_TEAM,  REFLECT,      BIDE,         SKULL_BASH,   REST,         \

        # 	     SUBSTITUTE,   CUT

        # 	; end

        # 

        # 	db 0 ; padding


