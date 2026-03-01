class Z80_data_pokemon_base_stats_rhyhorn:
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
        # 	db DEX_RHYHORN ; pokedex id

        # 

        # 	db  80,  85,  95,  25,  30

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db GROUND, ROCK ; type

        # 	db 120 ; catch rate

        # 	db 135 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/rhyhorn.pic", 0, 1 ; sprite dimensions

        # 	dw RhyhornPicFront, RhyhornPicBack

        # 

        # 	db HORN_ATTACK, NO_MOVE, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        HORN_DRILL,   BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  \

        # 	     RAGE,         THUNDERBOLT,  THUNDER,      EARTHQUAKE,   FISSURE,      \

        # 	     DIG,          MIMIC,        DOUBLE_TEAM,  BIDE,         FIRE_BLAST,   \

        # 	     SKULL_BASH,   REST,         ROCK_SLIDE,   SUBSTITUTE,   STRENGTH

        # 	; end

        # 

        # 	db 0 ; padding


