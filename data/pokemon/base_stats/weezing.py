class Z80_data_pokemon_base_stats_weezing:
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
        # 	db DEX_WEEZING ; pokedex id

        # 

        # 	db  65,  90, 120,  60,  85

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db POISON, POISON ; type

        # 	db 60 ; catch rate

        # 	db 173 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/weezing.pic", 0, 1 ; sprite dimensions

        # 	dw WeezingPicFront, WeezingPicBack

        # 

        # 	db TACKLE, SMOG, SLUDGE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        HYPER_BEAM,   RAGE,         THUNDERBOLT,  THUNDER,      \

        # 	     MIMIC,        DOUBLE_TEAM,  BIDE,         SELFDESTRUCT, FIRE_BLAST,   \

        # 	     REST,         EXPLOSION,    SUBSTITUTE

        # 	; end

        # 

        # 	db 0 ; padding


