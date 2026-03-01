class Z80_data_pokemon_base_stats_exeggcute:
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
        # 	db DEX_EXEGGCUTE ; pokedex id

        # 

        # 	db  60,  40,  80,  40,  60

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db GRASS, PSYCHIC_TYPE ; type

        # 	db 90 ; catch rate

        # 	db 98 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/exeggcute.pic", 0, 1 ; sprite dimensions

        # 	dw ExeggcutePicFront, ExeggcutePicBack

        # 

        # 	db BARRAGE, HYPNOSIS, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        TAKE_DOWN,    DOUBLE_EDGE,  RAGE,         PSYCHIC_M,    \

        # 	     TELEPORT,     MIMIC,        DOUBLE_TEAM,  REFLECT,      BIDE,         \

        # 	     SELFDESTRUCT, EGG_BOMB,     REST,         PSYWAVE,      EXPLOSION,    \

        # 	     SUBSTITUTE

        # 	; end

        # 

        # 	db 0 ; padding


