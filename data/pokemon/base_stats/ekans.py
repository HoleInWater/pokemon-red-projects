class Z80_data_pokemon_base_stats_ekans:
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
        # 	db DEX_EKANS ; pokedex id

        # 

        # 	db  35,  60,  44,  55,  40

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db POISON, POISON ; type

        # 	db 255 ; catch rate

        # 	db 62 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/ekans.pic", 0, 1 ; sprite dimensions

        # 	dw EkansPicFront, EkansPicBack

        # 

        # 	db WRAP, LEER, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  RAGE,         \

        # 	     MEGA_DRAIN,   EARTHQUAKE,   FISSURE,      DIG,          MIMIC,        \

        # 	     DOUBLE_TEAM,  BIDE,         SKULL_BASH,   REST,         ROCK_SLIDE,   \

        # 	     SUBSTITUTE,   STRENGTH

        # 	; end

        # 

        # 	db 0 ; padding


