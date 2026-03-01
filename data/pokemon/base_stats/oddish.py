class Z80_data_pokemon_base_stats_oddish:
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
        # 	db DEX_ODDISH ; pokedex id

        # 

        # 	db  45,  50,  55,  30,  75

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db GRASS, POISON ; type

        # 	db 255 ; catch rate

        # 	db 78 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/oddish.pic", 0, 1 ; sprite dimensions

        # 	dw OddishPicFront, OddishPicBack

        # 

        # 	db ABSORB, NO_MOVE, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm SWORDS_DANCE, TOXIC,        TAKE_DOWN,    DOUBLE_EDGE,  RAGE,         \

        # 	     MEGA_DRAIN,   SOLARBEAM,    MIMIC,        DOUBLE_TEAM,  REFLECT,      \

        # 	     BIDE,         REST,         SUBSTITUTE,   CUT

        # 	; end

        # 

        # 	db 0 ; padding


