class Z80_data_pokemon_base_stats_dugtrio:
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
        # 	db DEX_DUGTRIO ; pokedex id

        # 

        # 	db  35,  80,  50, 120,  70

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db GROUND, GROUND ; type

        # 	db 50 ; catch rate

        # 	db 153 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/dugtrio.pic", 0, 1 ; sprite dimensions

        # 	dw DugtrioPicFront, DugtrioPicBack

        # 

        # 	db SCRATCH, GROWL, DIG, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  HYPER_BEAM,   \

        # 	     RAGE,         EARTHQUAKE,   FISSURE,      DIG,          MIMIC,        \

        # 	     DOUBLE_TEAM,  BIDE,         REST,         ROCK_SLIDE,   SUBSTITUTE

        # 	; end

        # 

        # 	db 0 ; padding


