class Z80_data_pokemon_base_stats_golbat:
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
        # 	db DEX_GOLBAT ; pokedex id

        # 

        # 	db  75,  80,  70,  90,  75

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db POISON, FLYING ; type

        # 	db 90 ; catch rate

        # 	db 171 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/golbat.pic", 0, 1 ; sprite dimensions

        # 	dw GolbatPicFront, GolbatPicBack

        # 

        # 	db LEECH_LIFE, SCREECH, BITE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm RAZOR_WIND,   WHIRLWIND,    TOXIC,        TAKE_DOWN,    DOUBLE_EDGE,  \

        # 	     HYPER_BEAM,   RAGE,         MEGA_DRAIN,   MIMIC,        DOUBLE_TEAM,  \

        # 	     BIDE,         SWIFT,        REST,         SUBSTITUTE

        # 	; end

        # 

        # 	db 0 ; padding


