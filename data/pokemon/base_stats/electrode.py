class Z80_data_pokemon_base_stats_electrode:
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
        # 	db DEX_ELECTRODE ; pokedex id

        # 

        # 	db  60,  50,  70, 140,  80

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db ELECTRIC, ELECTRIC ; type

        # 	db 60 ; catch rate

        # 	db 150 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/electrode.pic", 0, 1 ; sprite dimensions

        # 	dw ElectrodePicFront, ElectrodePicBack

        # 

        # 	db TACKLE, SCREECH, SONICBOOM, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        TAKE_DOWN,    HYPER_BEAM,   RAGE,         THUNDERBOLT,  \

        # 	     THUNDER,      TELEPORT,     MIMIC,        DOUBLE_TEAM,  REFLECT,      \

        # 	     BIDE,         SELFDESTRUCT, SWIFT,        SKULL_BASH,   REST,         \

        # 	     THUNDER_WAVE, EXPLOSION,    SUBSTITUTE,   FLASH

        # 	; end

        # 

        # 	db 0 ; padding


