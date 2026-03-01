// Converted from data/maps/objects/PokemonTower1F.asm
class data_maps_objects_PokemonTower1F {
    // Z80 Registers
    A: number = 0;
    B: number = 0;
    C: number = 0;
    D: number = 0;
    E: number = 0;
    H: number = 0;
    L: number = 0;
    F: number = 0;
    HL: number = 0;
    DE: number = 0;
    BC: number = 0;
    PC: number = 0;
    SP: number = 0xFFFF;
    memory: number[] = new Array(65536).fill(0);
    
    // Original Z80 code as reference
    /*
	object_const_def
	const_export POKEMONTOWER1F_RECEPTIONIST
	const_export POKEMONTOWER1F_MIDDLE_AGED_WOMAN
	const_export POKEMONTOWER1F_BALDING_GUY
	const_export POKEMONTOWER1F_GIRL
	const_export POKEMONTOWER1F_CHANNELER

PokemonTower1F_Object:
	db $1 ; border block

	def_warp_events
	warp_event 10, 17, LAST_MAP, 2
	warp_event 11, 17, LAST_MAP, 2
	warp_event 18,  9, POKEMON_TOWER_2F, 2

	def_bg_events

	def_object_events
	object_event 15, 13, SPRITE_LINK_RECEPTIONIST, STAY, UP, TEXT_POKEMONTOWER1F_RECEPTIONIST
	object_event  6,  8, SPRITE_MIDDLE_AGED_WOMAN, STAY, NONE, TEXT_POKEMONTOWER1F_MIDDLE_AGED_WOMAN
	object_event  8, 12, SPRITE_BALDING_GUY, STAY, NONE, TEXT_POKEMONTOWER1F_BALDING_GUY
	object_event 13,  7, SPRITE_GIRL, STAY, NONE, TEXT_POKEMONTOWER1F_GIRL
	object_event 17,  7, SPRITE_CHANNELER, STAY, LEFT, TEXT_POKEMONTOWER1F_CHANNELER

	def_warps_to POKEMON_TOWER_1F

    */
    
    run() {
        // TODO: Implement game logic based on Z80 code above
        console.log("Running data_maps_objects_PokemonTower1F");
    }
}
