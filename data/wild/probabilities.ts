// Converted from data/wild/probabilities.asm
class data_wild_probabilities {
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
WildMonEncounterSlotChances:
; There are 10 slots for wild pokemon, and this is the table that defines how common each of
; those 10 slots is. A random number is generated and then the first byte of each pair in this
; table is compared against that random number. If the random number is less than or equal
; to the first byte, then that slot is chosen.  The second byte is double the slot number.
	db  50, $00 ; 51/256 = 19.9% chance of slot 0
	db 101, $02 ; 51/256 = 19.9% chance of slot 1
	db 140, $04 ; 39/256 = 15.2% chance of slot 2
	db 165, $06 ; 25/256 =  9.8% chance of slot 3
	db 190, $08 ; 25/256 =  9.8% chance of slot 4
	db 215, $0A ; 25/256 =  9.8% chance of slot 5
	db 228, $0C ; 13/256 =  5.1% chance of slot 6
	db 241, $0E ; 13/256 =  5.1% chance of slot 7
	db 252, $10 ; 11/256 =  4.3% chance of slot 8
	db 255, $12 ;  3/256 =  1.2% chance of slot 9

    */
    
    run() {
        // TODO: Implement game logic based on Z80 code above
        console.log("Running data_wild_probabilities");
    }
}
