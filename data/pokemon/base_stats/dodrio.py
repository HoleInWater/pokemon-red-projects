class Z80_data_pokemon_base_stats_dodrio:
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
        # 	db DEX_DODRIO ; pokedex id

        # 

        # 	db  60, 110,  70, 100,  60

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db NORMAL, FLYING ; type

        # 	db 45 ; catch rate

        # 	db 158 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/dodrio.pic", 0, 1 ; sprite dimensions

        # 	dw DodrioPicFront, DodrioPicBack

        # 

        # 	db PECK, GROWL, FURY_ATTACK, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm WHIRLWIND,    TOXIC,        BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  \

        # 	     HYPER_BEAM,   RAGE,         MIMIC,        DOUBLE_TEAM,  REFLECT,      \

        # 	     BIDE,         SKULL_BASH,   SKY_ATTACK,   REST,         TRI_ATTACK,   \

        # 	     SUBSTITUTE,   FLY

        # 	; end

        # 

        # 	db 0 ; padding


