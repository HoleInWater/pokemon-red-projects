class Z80_data_pokemon_base_stats_cloyster:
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
        # 	db DEX_CLOYSTER ; pokedex id

        # 

        # 	db  50,  95, 180,  70,  85

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db WATER, ICE ; type

        # 	db 60 ; catch rate

        # 	db 203 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/cloyster.pic", 0, 1 ; sprite dimensions

        # 	dw CloysterPicFront, CloysterPicBack

        # 

        # 	db WITHDRAW, SUPERSONIC, CLAMP, AURORA_BEAM ; level 1 learnset

        # 	db GROWTH_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        TAKE_DOWN,    DOUBLE_EDGE,  BUBBLEBEAM,   WATER_GUN,    \

        # 	     ICE_BEAM,     BLIZZARD,     HYPER_BEAM,   RAGE,         TELEPORT,     \

        # 	     MIMIC,        DOUBLE_TEAM,  REFLECT,      BIDE,         SELFDESTRUCT, \

        # 	     SWIFT,        REST,         EXPLOSION,    TRI_ATTACK,   SUBSTITUTE,   \

        # 	     SURF

        # 	; end

        # 

        # 	db 0 ; padding


