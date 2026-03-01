class Z80_data_pokemon_base_stats_growlithe:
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
        # 	db DEX_GROWLITHE ; pokedex id

        # 

        # 	db  55,  70,  45,  60,  50

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db FIRE, FIRE ; type

        # 	db 190 ; catch rate

        # 	db 91 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/growlithe.pic", 0, 1 ; sprite dimensions

        # 	dw GrowlithePicFront, GrowlithePicBack

        # 

        # 	db BITE, ROAR, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  RAGE,         \

        # 	     DRAGON_RAGE,  DIG,          MIMIC,        DOUBLE_TEAM,  REFLECT,      \

        # 	     BIDE,         FIRE_BLAST,   SWIFT,        SKULL_BASH,   REST,         \

        # 	     SUBSTITUTE

        # 	; end

        # 

        # 	db 0 ; padding


