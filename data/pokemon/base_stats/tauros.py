class Z80_data_pokemon_base_stats_tauros:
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
        # 	db DEX_TAUROS ; pokedex id

        # 

        # 	db  75, 100,  95, 110,  70

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db NORMAL, NORMAL ; type

        # 	db 45 ; catch rate

        # 	db 211 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/tauros.pic", 0, 1 ; sprite dimensions

        # 	dw TaurosPicFront, TaurosPicBack

        # 

        # 	db TACKLE, NO_MOVE, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        HORN_DRILL,   BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  \

        # 	     ICE_BEAM,     BLIZZARD,     HYPER_BEAM,   RAGE,         THUNDERBOLT,  \

        # 	     THUNDER,      EARTHQUAKE,   FISSURE,      MIMIC,        DOUBLE_TEAM,  \

        # 	     BIDE,         FIRE_BLAST,   SKULL_BASH,   REST,         SUBSTITUTE,   \

        # 	     STRENGTH

        # 	; end

        # 

        # 	db 0 ; padding


