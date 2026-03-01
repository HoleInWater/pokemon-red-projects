class Z80_data_pokemon_base_stats_exeggutor:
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
        # 	db DEX_EXEGGUTOR ; pokedex id

        # 

        # 	db  95,  95,  85,  55, 125

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db GRASS, PSYCHIC_TYPE ; type

        # 	db 45 ; catch rate

        # 	db 212 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/exeggutor.pic", 0, 1 ; sprite dimensions

        # 	dw ExeggutorPicFront, ExeggutorPicBack

        # 

        # 	db BARRAGE, HYPNOSIS, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        TAKE_DOWN,    DOUBLE_EDGE,  HYPER_BEAM,   RAGE,         \

        # 	     MEGA_DRAIN,   SOLARBEAM,    PSYCHIC_M,    TELEPORT,     MIMIC,        \

        # 	     DOUBLE_TEAM,  REFLECT,      BIDE,         SELFDESTRUCT, EGG_BOMB,     \

        # 	     REST,         PSYWAVE,      EXPLOSION,    SUBSTITUTE,   STRENGTH

        # 	; end

        # 

        # 	db 0 ; padding


