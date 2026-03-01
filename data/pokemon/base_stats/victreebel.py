class Z80_data_pokemon_base_stats_victreebel:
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
        # 	db DEX_VICTREEBEL ; pokedex id

        # 

        # 	db  80, 105,  65,  70, 100

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db GRASS, POISON ; type

        # 	db 45 ; catch rate

        # 	db 191 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/victreebel.pic", 0, 1 ; sprite dimensions

        # 	dw VictreebelPicFront, VictreebelPicBack

        # 

        # 	db SLEEP_POWDER, STUN_SPORE, ACID, RAZOR_LEAF ; level 1 learnset

        # 	db GROWTH_MEDIUM_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm SWORDS_DANCE, TOXIC,        BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  \

        # 	     HYPER_BEAM,   RAGE,         MEGA_DRAIN,   SOLARBEAM,    MIMIC,        \

        # 	     DOUBLE_TEAM,  REFLECT,      BIDE,         REST,         SUBSTITUTE,   \

        # 	     CUT

        # 	; end

        # 

        # 	db 0 ; padding


