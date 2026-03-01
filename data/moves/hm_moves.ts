// Converted from data/moves/hm_moves.asm
class data_moves_hm_moves {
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
; This file is INCLUDEd twice:
; - for HMMoves in home/names.asm
; - for HMMoveArray in engine/pokemon/bills_pc.asm

	db CUT
	db FLY
	db SURF
	db STRENGTH
	db FLASH
	db -1 ; end

    */
    
    run() {
        // TODO: Implement game logic based on Z80 code above
        console.log("Running data_moves_hm_moves");
    }
}
