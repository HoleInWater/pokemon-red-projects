class Z80_data_pokemon_base_stats_nidoranf:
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
        # 	db DEX_NIDORAN_F ; pokedex id

        # 

        # 	db  55,  47,  52,  41,  40

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db POISON, POISON ; type

        # 	db 235 ; catch rate

        # 	db 59 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/nidoranf.pic", 0, 1 ; sprite dimensions

        # 	dw NidoranFPicFront, NidoranFPicBack

        # 

        # 	db GROWL, TACKLE, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  BLIZZARD,     \

        # 	     RAGE,         THUNDERBOLT,  THUNDER,      MIMIC,        DOUBLE_TEAM,  \

        # 	     REFLECT,      BIDE,         SKULL_BASH,   REST,         SUBSTITUTE

        # 	; end

        # 

        # 	db 0 ; padding


