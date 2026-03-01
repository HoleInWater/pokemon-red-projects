// Converted from data/maps/objects/SafariZoneNorthRestHouse.asm
class data_maps_objects_SafariZoneNorthRestHouse {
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
	const_export SAFARIZONENORTHRESTHOUSE_SCIENTIST
	const_export SAFARIZONENORTHRESTHOUSE_SAFARI_ZONE_WORKER
	const_export SAFARIZONENORTHRESTHOUSE_GENTLEMAN

SafariZoneNorthRestHouse_Object:
	db $a ; border block

	def_warp_events
	warp_event  2,  7, SAFARI_ZONE_NORTH, 9
	warp_event  3,  7, SAFARI_ZONE_NORTH, 9

	def_bg_events

	def_object_events
	object_event  6,  3, SPRITE_SCIENTIST, WALK, LEFT_RIGHT, TEXT_SAFARIZONENORTHRESTHOUSE_SCIENTIST
	object_event  3,  4, SPRITE_SAFARI_ZONE_WORKER, STAY, NONE, TEXT_SAFARIZONENORTHRESTHOUSE_SAFARI_ZONE_WORKER
	object_event  1,  5, SPRITE_GENTLEMAN, WALK, UP_DOWN, TEXT_SAFARIZONENORTHRESTHOUSE_GENTLEMAN

	def_warps_to SAFARI_ZONE_NORTH_REST_HOUSE

    */
    
    run() {
        // TODO: Implement game logic based on Z80 code above
        console.log("Running data_maps_objects_SafariZoneNorthRestHouse");
    }
}
