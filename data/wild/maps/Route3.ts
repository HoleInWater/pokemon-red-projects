// Converted from data/wild/maps/Route3.asm
class data_wild_maps_Route3 {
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
Route3WildMons:
	def_grass_wildmons 20 ; encounter rate
	db  6, PIDGEY
	db  5, SPEAROW
	db  7, PIDGEY
	db  6, SPEAROW
	db  7, SPEAROW
	db  8, PIDGEY
	db  8, SPEAROW
	db  3, JIGGLYPUFF
	db  5, JIGGLYPUFF
	db  7, JIGGLYPUFF
	end_grass_wildmons

	def_water_wildmons 0 ; encounter rate
	end_water_wildmons

    */
    
    run() {
        // TODO: Implement game logic based on Z80 code above
        console.log("Running data_wild_maps_Route3");
    }
}
