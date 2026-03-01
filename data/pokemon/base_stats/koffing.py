class Z80_data_pokemon_base_stats_koffing:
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
        # 	db DEX_KOFFING ; pokedex id

        # 

        # 	db  40,  65,  95,  35,  60

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db POISON, POISON ; type

        # 	db 190 ; catch rate

        # 	db 114 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/koffing.pic", 0, 1 ; sprite dimensions

        # 	dw KoffingPicFront, KoffingPicBack

        # 

        # 	db TACKLE, SMOG, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        RAGE,         THUNDERBOLT,  THUNDER,      MIMIC,        \

        # 	     DOUBLE_TEAM,  BIDE,         SELFDESTRUCT, FIRE_BLAST,   REST,         \

        # 	     EXPLOSION,    SUBSTITUTE

        # 	; end

        # 

        # 	db 0 ; padding


