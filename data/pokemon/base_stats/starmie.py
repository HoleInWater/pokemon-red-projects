class Z80_data_pokemon_base_stats_starmie:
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
        # 	db DEX_STARMIE ; pokedex id

        # 

        # 	db  60,  75,  85, 115, 100

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db WATER, PSYCHIC_TYPE ; type

        # 	db 60 ; catch rate

        # 	db 207 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/starmie.pic", 0, 1 ; sprite dimensions

        # 	dw StarmiePicFront, StarmiePicBack

        # 

        # 	db TACKLE, WATER_GUN, HARDEN, NO_MOVE ; level 1 learnset

        # 	db GROWTH_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        TAKE_DOWN,    DOUBLE_EDGE,  BUBBLEBEAM,   WATER_GUN,    \

        # 	     ICE_BEAM,     BLIZZARD,     HYPER_BEAM,   RAGE,         THUNDERBOLT,  \

        # 	     THUNDER,      PSYCHIC_M,    TELEPORT,     MIMIC,        DOUBLE_TEAM,  \

        # 	     REFLECT,      BIDE,         SWIFT,        SKULL_BASH,   REST,         \

        # 	     THUNDER_WAVE, PSYWAVE,      TRI_ATTACK,   SUBSTITUTE,   SURF,         \

        # 	     FLASH

        # 	; end

        # 

        # 	db 0 ; padding


