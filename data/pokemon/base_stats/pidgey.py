class Z80_data_pokemon_base_stats_pidgey:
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
        # 	db DEX_PIDGEY ; pokedex id

        # 

        # 	db  40,  45,  40,  56,  35

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db NORMAL, FLYING ; type

        # 	db 255 ; catch rate

        # 	db 55 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/pidgey.pic", 0, 1 ; sprite dimensions

        # 	dw PidgeyPicFront, PidgeyPicBack

        # 

        # 	db GUST, NO_MOVE, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm RAZOR_WIND,   WHIRLWIND,    TOXIC,        TAKE_DOWN,    DOUBLE_EDGE,  \

        # 	     RAGE,         MIMIC,        DOUBLE_TEAM,  REFLECT,      BIDE,         \

        # 	     SWIFT,        SKY_ATTACK,   REST,         SUBSTITUTE,   FLY

        # 	; end

        # 

        # 	db 0 ; padding


