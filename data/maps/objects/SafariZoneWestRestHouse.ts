// Converted from data/maps/objects/SafariZoneWestRestHouse.asm
class data_maps_objects_SafariZoneWestRestHouse {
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
	const_export SAFARIZONEWESTRESTHOUSE_SCIENTIST
	const_export SAFARIZONEWESTRESTHOUSE_COOLTRAINER_M
	const_export SAFARIZONEWESTRESTHOUSE_SILPH_WORKER_F

SafariZoneWestRestHouse_Object:
	db $a ; border block

	def_warp_events
	warp_event  2,  7, SAFARI_ZONE_WEST, 8
	warp_event  3,  7, SAFARI_ZONE_WEST, 8

	def_bg_events

	def_object_events
	object_event  4,  4, SPRITE_SCIENTIST, WALK, ANY_DIR, TEXT_SAFARIZONEWESTRESTHOUSE_SCIENTIST
	object_event  0,  2, SPRITE_COOLTRAINER_M, STAY, RIGHT, TEXT_SAFARIZONEWESTRESTHOUSE_COOLTRAINER_M
	object_event  6,  2, SPRITE_SILPH_WORKER_F, STAY, DOWN, TEXT_SAFARIZONEWESTRESTHOUSE_SILPH_WORKER_F

	def_warps_to SAFARI_ZONE_WEST_REST_HOUSE

    */
    
    run() {
        // TODO: Implement game logic based on Z80 code above
        console.log("Running data_maps_objects_SafariZoneWestRestHouse");
    }
}
