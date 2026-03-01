// Converted from data/items/use_overworld.asm
class data_items_use_overworld {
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
; items which close the item menu when used
UsableItems_CloseMenu:
	db ESCAPE_ROPE
	db ITEMFINDER
	db POKE_FLUTE
	db OLD_ROD
	db GOOD_ROD
	db SUPER_ROD
	db -1 ; end

    */
    
    run() {
        // TODO: Implement game logic based on Z80 code above
        console.log("Running data_items_use_overworld");
    }
}
