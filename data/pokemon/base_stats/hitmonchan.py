class Z80_data_pokemon_base_stats_hitmonchan:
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
        # 	db DEX_HITMONCHAN ; pokedex id

        # 

        # 	db  50, 105,  79,  76,  35

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db FIGHTING, FIGHTING ; type

        # 	db 45 ; catch rate

        # 	db 140 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/hitmonchan.pic", 0, 1 ; sprite dimensions

        # 	dw HitmonchanPicFront, HitmonchanPicBack

        # 

        # 	db COMET_PUNCH, AGILITY, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm MEGA_PUNCH,   MEGA_KICK,    TOXIC,        BODY_SLAM,    TAKE_DOWN,    \

        # 	     DOUBLE_EDGE,  SUBMISSION,   COUNTER,      SEISMIC_TOSS, RAGE,         \

        # 	     MIMIC,        DOUBLE_TEAM,  BIDE,         METRONOME,    SWIFT,        \

        # 	     SKULL_BASH,   REST,         SUBSTITUTE,   STRENGTH

        # 	; end

        # 

        # 	db 0 ; padding


