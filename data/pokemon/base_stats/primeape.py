class Z80_data_pokemon_base_stats_primeape:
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
        # 	db DEX_PRIMEAPE ; pokedex id

        # 

        # 	db  65, 105,  60,  95,  60

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db FIGHTING, FIGHTING ; type

        # 	db 75 ; catch rate

        # 	db 149 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/primeape.pic", 0, 1 ; sprite dimensions

        # 	dw PrimeapePicFront, PrimeapePicBack

        # 

        # 	db SCRATCH, LEER, KARATE_CHOP, FURY_SWIPES ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm MEGA_PUNCH,   MEGA_KICK,    TOXIC,        BODY_SLAM,    TAKE_DOWN,    \

        # 	     DOUBLE_EDGE,  HYPER_BEAM,   PAY_DAY,      SUBMISSION,   COUNTER,      \

        # 	     SEISMIC_TOSS, RAGE,         THUNDERBOLT,  THUNDER,      DIG,          \

        # 	     MIMIC,        DOUBLE_TEAM,  BIDE,         METRONOME,    SWIFT,        \

        # 	     SKULL_BASH,   REST,         ROCK_SLIDE,   SUBSTITUTE,   STRENGTH

        # 	; end

        # 

        # 	db 0 ; padding


