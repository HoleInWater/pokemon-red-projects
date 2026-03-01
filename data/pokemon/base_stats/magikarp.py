class Z80_data_pokemon_base_stats_magikarp:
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
        # 	db DEX_MAGIKARP ; pokedex id

        # 

        # 	db  20,  10,  55,  80,  20

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db WATER, WATER ; type

        # 	db 255 ; catch rate

        # 	db 20 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/magikarp.pic", 0, 1 ; sprite dimensions

        # 	dw MagikarpPicFront, MagikarpPicBack

        # 

        # 	db SPLASH, NO_MOVE, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm

        # 	; end

        # 

        # 	db 0 ; padding


