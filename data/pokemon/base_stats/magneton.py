class Z80_data_pokemon_base_stats_magneton:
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
        # 	db DEX_MAGNETON ; pokedex id

        # 

        # 	db  50,  60,  95,  70, 120

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db ELECTRIC, ELECTRIC ; type

        # 	db 60 ; catch rate

        # 	db 161 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/magneton.pic", 0, 1 ; sprite dimensions

        # 	dw MagnetonPicFront, MagnetonPicBack

        # 

        # 	db TACKLE, SONICBOOM, THUNDERSHOCK, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        TAKE_DOWN,    DOUBLE_EDGE,  HYPER_BEAM,   RAGE,         \

        # 	     THUNDERBOLT,  THUNDER,      TELEPORT,     MIMIC,        DOUBLE_TEAM,  \

        # 	     REFLECT,      BIDE,         SWIFT,        REST,         THUNDER_WAVE, \

        # 	     SUBSTITUTE,   FLASH

        # 	; end

        # 

        # 	db 0 ; padding


