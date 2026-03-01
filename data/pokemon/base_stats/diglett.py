class Z80_data_pokemon_base_stats_diglett:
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
        # 	db DEX_DIGLETT ; pokedex id

        # 

        # 	db  10,  55,  25,  95,  45

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db GROUND, GROUND ; type

        # 	db 255 ; catch rate

        # 	db 81 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/diglett.pic", 0, 1 ; sprite dimensions

        # 	dw DiglettPicFront, DiglettPicBack

        # 

        # 	db SCRATCH, NO_MOVE, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  RAGE,         \

        # 	     EARTHQUAKE,   FISSURE,      DIG,          MIMIC,        DOUBLE_TEAM,  \

        # 	     BIDE,         REST,         ROCK_SLIDE,   SUBSTITUTE

        # 	; end

        # 

        # 	db 0 ; padding


