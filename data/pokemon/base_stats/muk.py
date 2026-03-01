class Z80_data_pokemon_base_stats_muk:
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
        # 	db DEX_MUK ; pokedex id

        # 

        # 	db 105, 105,  75,  50,  65

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db POISON, POISON ; type

        # 	db 75 ; catch rate

        # 	db 157 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/muk.pic", 0, 1 ; sprite dimensions

        # 	dw MukPicFront, MukPicBack

        # 

        # 	db POUND, DISABLE, POISON_GAS, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        BODY_SLAM,    HYPER_BEAM,   RAGE,         MEGA_DRAIN,   \

        # 	     THUNDERBOLT,  THUNDER,      MIMIC,        DOUBLE_TEAM,  BIDE,         \

        # 	     SELFDESTRUCT, FIRE_BLAST,   REST,         EXPLOSION,    SUBSTITUTE

        # 	; end

        # 

        # 	db 0 ; padding


