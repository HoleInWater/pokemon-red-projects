class Z80_data_pokemon_base_stats_doduo:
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
        # 	db DEX_DODUO ; pokedex id

        # 

        # 	db  35,  85,  45,  75,  35

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db NORMAL, FLYING ; type

        # 	db 190 ; catch rate

        # 	db 96 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/doduo.pic", 0, 1 ; sprite dimensions

        # 	dw DoduoPicFront, DoduoPicBack

        # 

        # 	db PECK, NO_MOVE, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm WHIRLWIND,    TOXIC,        BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  \

        # 	     RAGE,         MIMIC,        DOUBLE_TEAM,  REFLECT,      BIDE,         \

        # 	     SKULL_BASH,   SKY_ATTACK,   REST,         TRI_ATTACK,   SUBSTITUTE,   \

        # 	     FLY

        # 	; end

        # 

        # 	db 0 ; padding


