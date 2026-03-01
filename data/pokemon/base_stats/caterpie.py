class Z80_data_pokemon_base_stats_caterpie:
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
        # 	db DEX_CATERPIE ; pokedex id

        # 

        # 	db  45,  30,  35,  45,  20

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db BUG, BUG ; type

        # 	db 255 ; catch rate

        # 	db 53 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/caterpie.pic", 0, 1 ; sprite dimensions

        # 	dw CaterpiePicFront, CaterpiePicBack

        # 

        # 	db TACKLE, STRING_SHOT, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm

        # 	; end

        # 

        # 	db 0 ; padding


