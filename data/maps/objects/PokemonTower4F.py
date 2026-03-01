class Z80_data_maps_objects_PokemonTower4F:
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
        # 	object_const_def

        # 	const_export POKEMONTOWER4F_CHANNELER1

        # 	const_export POKEMONTOWER4F_CHANNELER2

        # 	const_export POKEMONTOWER4F_CHANNELER3

        # 	const_export POKEMONTOWER4F_ELIXER

        # 	const_export POKEMONTOWER4F_AWAKENING

        # 	const_export POKEMONTOWER4F_HP_UP

        # 

        # LABEL: PokemonTower4F_Object
        # 	db $1 ; border block

        # 

        # 	def_warp_events

        # 	warp_event  3,  9, POKEMON_TOWER_5F, 1

        # 	warp_event 18,  9, POKEMON_TOWER_3F, 2

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  5, 10, SPRITE_CHANNELER, STAY, RIGHT, TEXT_POKEMONTOWER4F_CHANNELER1, OPP_CHANNELER, 9

        # 	object_event 15,  7, SPRITE_CHANNELER, STAY, DOWN, TEXT_POKEMONTOWER4F_CHANNELER2, OPP_CHANNELER, 10

        # 	object_event 14, 12, SPRITE_CHANNELER, STAY, LEFT, TEXT_POKEMONTOWER4F_CHANNELER3, OPP_CHANNELER, 12

        # 	object_event 12, 10, SPRITE_POKE_BALL, STAY, NONE, TEXT_POKEMONTOWER4F_ELIXER, ELIXER

        # 	object_event  9, 10, SPRITE_POKE_BALL, STAY, NONE, TEXT_POKEMONTOWER4F_AWAKENING, AWAKENING

        # 	object_event 12, 16, SPRITE_POKE_BALL, STAY, NONE, TEXT_POKEMONTOWER4F_HP_UP, HP_UP

        # 

        # 	def_warps_to POKEMON_TOWER_4F


