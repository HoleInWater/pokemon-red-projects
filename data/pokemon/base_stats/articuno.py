class Z80_data_pokemon_base_stats_articuno:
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
        # 	db DEX_ARTICUNO ; pokedex id

        # 

        # 	db  90,  85, 100,  85, 125

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db ICE, FLYING ; type

        # 	db 3 ; catch rate

        # 	db 215 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/articuno.pic", 0, 1 ; sprite dimensions

        # 	dw ArticunoPicFront, ArticunoPicBack

        # 

        # 	db PECK, ICE_BEAM, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm RAZOR_WIND,   WHIRLWIND,    TOXIC,        TAKE_DOWN,    DOUBLE_EDGE,  \

        # 	     BUBBLEBEAM,   WATER_GUN,    ICE_BEAM,     BLIZZARD,     HYPER_BEAM,   \

        # 	     RAGE,         MIMIC,        DOUBLE_TEAM,  REFLECT,      BIDE,         \

        # 	     SWIFT,        SKY_ATTACK,   REST,         SUBSTITUTE,   FLY

        # 	; end

        # 

        # 	db 0 ; padding


