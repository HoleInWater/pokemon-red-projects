class Z80_data_pokemon_base_stats_raticate:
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
        # 	db DEX_RATICATE ; pokedex id

        # 

        # 	db  55,  81,  60,  97,  50

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db NORMAL, NORMAL ; type

        # 	db 90 ; catch rate

        # 	db 116 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/raticate.pic", 0, 1 ; sprite dimensions

        # 	dw RaticatePicFront, RaticatePicBack

        # 

        # 	db TACKLE, TAIL_WHIP, QUICK_ATTACK, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  BUBBLEBEAM,   \

        # 	     WATER_GUN,    ICE_BEAM,     BLIZZARD,     HYPER_BEAM,   RAGE,         \

        # 	     THUNDERBOLT,  THUNDER,      DIG,          MIMIC,        DOUBLE_TEAM,  \

        # 	     BIDE,         SWIFT,        SKULL_BASH,   REST,         SUBSTITUTE

        # 	; end

        # 

        # 	db 0 ; padding


