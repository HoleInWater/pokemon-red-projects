class Z80_data_pokemon_base_stats_meowth:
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
        # 	db DEX_MEOWTH ; pokedex id

        # 

        # 	db  40,  45,  35,  90,  40

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db NORMAL, NORMAL ; type

        # 	db 255 ; catch rate

        # 	db 69 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/meowth.pic", 0, 1 ; sprite dimensions

        # 	dw MeowthPicFront, MeowthPicBack

        # 

        # 	db SCRATCH, GROWL, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  BUBBLEBEAM,   \

        # 	     WATER_GUN,    PAY_DAY,      RAGE,         THUNDERBOLT,  THUNDER,      \

        # 	     MIMIC,        DOUBLE_TEAM,  BIDE,         SWIFT,        SKULL_BASH,   \

        # 	     REST,         SUBSTITUTE

        # 	; end

        # 

        # 	db 0 ; padding


