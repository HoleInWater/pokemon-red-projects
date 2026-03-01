class Z80_data_pokemon_base_stats_zapdos:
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
        # 	db DEX_ZAPDOS ; pokedex id

        # 

        # 	db  90,  90,  85, 100, 125

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db ELECTRIC, FLYING ; type

        # 	db 3 ; catch rate

        # 	db 216 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/zapdos.pic", 0, 1 ; sprite dimensions

        # 	dw ZapdosPicFront, ZapdosPicBack

        # 

        # 	db THUNDERSHOCK, DRILL_PECK, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm RAZOR_WIND,   WHIRLWIND,    TOXIC,        TAKE_DOWN,    DOUBLE_EDGE,  \

        # 	     HYPER_BEAM,   RAGE,         THUNDERBOLT,  THUNDER,      MIMIC,        \

        # 	     DOUBLE_TEAM,  REFLECT,      BIDE,         SWIFT,        SKY_ATTACK,   \

        # 	     REST,         THUNDER_WAVE, SUBSTITUTE,   FLY,          FLASH

        # 	; end

        # 

        # 	db 0 ; padding


