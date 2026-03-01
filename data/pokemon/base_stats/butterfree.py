class Z80_data_pokemon_base_stats_butterfree:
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
        # 	db DEX_BUTTERFREE ; pokedex id

        # 

        # 	db  60,  45,  50,  70,  80

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db BUG, FLYING ; type

        # 	db 45 ; catch rate

        # 	db 160 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/butterfree.pic", 0, 1 ; sprite dimensions

        # 	dw ButterfreePicFront, ButterfreePicBack

        # 

        # 	db CONFUSION, NO_MOVE, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm RAZOR_WIND,   WHIRLWIND,    TOXIC,        TAKE_DOWN,    DOUBLE_EDGE,  \

        # 	     HYPER_BEAM,   RAGE,         MEGA_DRAIN,   SOLARBEAM,    PSYCHIC_M,    \

        # 	     TELEPORT,     MIMIC,        DOUBLE_TEAM,  REFLECT,      BIDE,         \

        # 	     SWIFT,        REST,         PSYWAVE,      SUBSTITUTE

        # 	; end

        # 

        # 	db 0 ; padding


