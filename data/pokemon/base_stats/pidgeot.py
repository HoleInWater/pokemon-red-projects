class Z80_data_pokemon_base_stats_pidgeot:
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
        # 	db DEX_PIDGEOT ; pokedex id

        # 

        # 	db  83,  80,  75,  91,  70

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db NORMAL, FLYING ; type

        # 	db 45 ; catch rate

        # 	db 172 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/pidgeot.pic", 0, 1 ; sprite dimensions

        # 	dw PidgeotPicFront, PidgeotPicBack

        # 

        # 	db GUST, SAND_ATTACK, QUICK_ATTACK, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm RAZOR_WIND,   WHIRLWIND,    TOXIC,        TAKE_DOWN,    DOUBLE_EDGE,  \

        # 	     HYPER_BEAM,   RAGE,         MIMIC,        DOUBLE_TEAM,  REFLECT,      \

        # 	     BIDE,         SWIFT,        SKY_ATTACK,   REST,         SUBSTITUTE,   \

        # 	     FLY

        # 	; end

        # 

        # 	db 0 ; padding


