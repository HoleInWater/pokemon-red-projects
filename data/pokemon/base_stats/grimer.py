class Z80_data_pokemon_base_stats_grimer:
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
        # 	db DEX_GRIMER ; pokedex id

        # 

        # 	db  80,  80,  50,  25,  40

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db POISON, POISON ; type

        # 	db 190 ; catch rate

        # 	db 90 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/grimer.pic", 0, 1 ; sprite dimensions

        # 	dw GrimerPicFront, GrimerPicBack

        # 

        # 	db POUND, DISABLE, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        BODY_SLAM,    RAGE,         MEGA_DRAIN,   THUNDERBOLT,  \

        # 	     THUNDER,      MIMIC,        DOUBLE_TEAM,  BIDE,         SELFDESTRUCT, \

        # 	     FIRE_BLAST,   REST,         EXPLOSION,    SUBSTITUTE

        # 	; end

        # 

        # 	db 0 ; padding


