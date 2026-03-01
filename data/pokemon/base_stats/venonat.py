class Z80_data_pokemon_base_stats_venonat:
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
        # 	db DEX_VENONAT ; pokedex id

        # 

        # 	db  60,  55,  50,  45,  40

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db BUG, POISON ; type

        # 	db 190 ; catch rate

        # 	db 75 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/venonat.pic", 0, 1 ; sprite dimensions

        # 	dw VenonatPicFront, VenonatPicBack

        # 

        # 	db TACKLE, DISABLE, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        TAKE_DOWN,    DOUBLE_EDGE,  RAGE,         MEGA_DRAIN,   \

        # 	     SOLARBEAM,    PSYCHIC_M,    MIMIC,        DOUBLE_TEAM,  REFLECT,      \

        # 	     BIDE,         REST,         PSYWAVE,      SUBSTITUTE

        # 	; end

        # 

        # 	db 0 ; padding


