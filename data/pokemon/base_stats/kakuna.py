class Z80_data_pokemon_base_stats_kakuna:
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
        # 	db DEX_KAKUNA ; pokedex id

        # 

        # 	db  45,  25,  50,  35,  25

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db BUG, POISON ; type

        # 	db 120 ; catch rate

        # 	db 71 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/kakuna.pic", 0, 1 ; sprite dimensions

        # 	dw KakunaPicFront, KakunaPicBack

        # 

        # 	db HARDEN, NO_MOVE, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm

        # 	; end

        # 

        # 	db 0 ; padding


