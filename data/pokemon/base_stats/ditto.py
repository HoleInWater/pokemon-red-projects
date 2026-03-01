class Z80_data_pokemon_base_stats_ditto:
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
        # 	db DEX_DITTO ; pokedex id

        # 

        # 	db  48,  48,  48,  48,  48

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db NORMAL, NORMAL ; type

        # 	db 35 ; catch rate

        # 	db 61 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/ditto.pic", 0, 1 ; sprite dimensions

        # 	dw DittoPicFront, DittoPicBack

        # 

        # 	db TRANSFORM, NO_MOVE, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm

        # 	; end

        # 

        # 	db 0 ; padding


