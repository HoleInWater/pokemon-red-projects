class Z80_data_pokemon_base_stats_farfetchd:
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
        # 	db DEX_FARFETCHD ; pokedex id

        # 

        # 	db  52,  65,  55,  60,  58

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db NORMAL, FLYING ; type

        # 	db 45 ; catch rate

        # 	db 94 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/farfetchd.pic", 0, 1 ; sprite dimensions

        # 	dw FarfetchdPicFront, FarfetchdPicBack

        # 

        # 	db PECK, SAND_ATTACK, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm RAZOR_WIND,   SWORDS_DANCE, WHIRLWIND,    TOXIC,        BODY_SLAM,    \

        # 	     TAKE_DOWN,    DOUBLE_EDGE,  RAGE,         MIMIC,        DOUBLE_TEAM,  \

        # 	     REFLECT,      BIDE,         SWIFT,        SKULL_BASH,   REST,         \

        # 	     SUBSTITUTE,   CUT,          FLY

        # 	; end

        # 

        # 	db 0 ; padding


