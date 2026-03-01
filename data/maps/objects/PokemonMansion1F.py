class Z80_data_maps_objects_PokemonMansion1F:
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

        # 	const_export POKEMONMANSION1F_SCIENTIST

        # 	const_export POKEMONMANSION1F_ESCAPE_ROPE

        # 	const_export POKEMONMANSION1F_CARBOS

        # 

        # LABEL: PokemonMansion1F_Object
        # 	db $2e ; border block

        # 

        # 	def_warp_events

        # 	warp_event  4, 27, LAST_MAP, 1

        # 	warp_event  5, 27, LAST_MAP, 1

        # 	warp_event  6, 27, LAST_MAP, 1

        # 	warp_event  7, 27, LAST_MAP, 1

        # 	warp_event  5, 10, POKEMON_MANSION_2F, 1

        # 	warp_event 21, 23, POKEMON_MANSION_B1F, 1

        # 	warp_event 26, 27, LAST_MAP, 1

        # 	warp_event 27, 27, LAST_MAP, 1

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event 17, 17, SPRITE_SCIENTIST, STAY, LEFT, TEXT_POKEMONMANSION1F_SCIENTIST, OPP_SCIENTIST, 4

        # 	object_event 14,  3, SPRITE_POKE_BALL, STAY, NONE, TEXT_POKEMONMANSION1F_ESCAPE_ROPE, ESCAPE_ROPE

        # 	object_event 18, 21, SPRITE_POKE_BALL, STAY, NONE, TEXT_POKEMONMANSION1F_CARBOS, CARBOS

        # 

        # 	def_warps_to POKEMON_MANSION_1F


