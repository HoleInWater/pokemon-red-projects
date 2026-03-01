class Z80_data_pokemon_base_stats_metapod:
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
        # 	db DEX_METAPOD ; pokedex id

        # 

        # 	db  50,  20,  55,  30,  25

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db BUG, BUG ; type

        # 	db 120 ; catch rate

        # 	db 72 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/metapod.pic", 0, 1 ; sprite dimensions

        # 	dw MetapodPicFront, MetapodPicBack

        # 

        # 	db HARDEN, NO_MOVE, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm

        # 	; end

        # 

        # 	db 0 ; padding


