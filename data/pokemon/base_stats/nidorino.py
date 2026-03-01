class Z80_data_pokemon_base_stats_nidorino:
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
        # 	db DEX_NIDORINO ; pokedex id

        # 

        # 	db  61,  72,  57,  65,  55

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db POISON, POISON ; type

        # 	db 120 ; catch rate

        # 	db 118 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/nidorino.pic", 0, 1 ; sprite dimensions

        # 	dw NidorinoPicFront, NidorinoPicBack

        # 

        # 	db LEER, TACKLE, HORN_ATTACK, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        HORN_DRILL,   BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  \

        # 	     BUBBLEBEAM,   WATER_GUN,    ICE_BEAM,     BLIZZARD,     RAGE,         \

        # 	     THUNDERBOLT,  THUNDER,      MIMIC,        DOUBLE_TEAM,  REFLECT,      \

        # 	     BIDE,         SKULL_BASH,   REST,         SUBSTITUTE

        # 	; end

        # 

        # 	db 0 ; padding


