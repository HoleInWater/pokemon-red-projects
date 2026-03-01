class Z80_data_pokemon_base_stats_pinsir:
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
        # 	db DEX_PINSIR ; pokedex id

        # 

        # 	db  65, 125, 100,  85,  55

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db BUG, BUG ; type

        # 	db 45 ; catch rate

        # 	db 200 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/pinsir.pic", 0, 1 ; sprite dimensions

        # 	dw PinsirPicFront, PinsirPicBack

        # 

        # 	db VICEGRIP, NO_MOVE, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm SWORDS_DANCE, TOXIC,        BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  \

        # 	     HYPER_BEAM,   SUBMISSION,   SEISMIC_TOSS, RAGE,         MIMIC,        \

        # 	     DOUBLE_TEAM,  BIDE,         REST,         SUBSTITUTE,   CUT,          \

        # 	     STRENGTH

        # 	; end

        # 

        # 	db 0 ; padding


