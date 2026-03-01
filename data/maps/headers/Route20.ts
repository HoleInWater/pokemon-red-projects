// Converted from data/maps/headers/Route20.asm
class data_maps_headers_Route20 {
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
	map_header Route20, ROUTE_20, OVERWORLD, WEST | EAST
	connection west, CinnabarIsland, CINNABAR_ISLAND, 0
	connection east, Route19, ROUTE_19, -18
	end_map_header

    */
    
    run() {
        // TODO: Implement game logic based on Z80 code above
        console.log("Running data_maps_headers_Route20");
    }
}
