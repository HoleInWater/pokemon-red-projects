class Z80_data_maps_objects_PokemonTower2F:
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

        # 	const_export POKEMONTOWER2F_RIVAL

        # 	const_export POKEMONTOWER2F_CHANNELER

        # 

        # LABEL: PokemonTower2F_Object
        # 	db $1 ; border block

        # 

        # 	def_warp_events

        # 	warp_event  3,  9, POKEMON_TOWER_3F, 1

        # 	warp_event 18,  9, POKEMON_TOWER_1F, 3

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event 14,  5, SPRITE_BLUE, STAY, NONE, TEXT_POKEMONTOWER2F_RIVAL

        # 	object_event  3,  7, SPRITE_CHANNELER, STAY, RIGHT, TEXT_POKEMONTOWER2F_CHANNELER

        # 

        # 	def_warps_to POKEMON_TOWER_2F


