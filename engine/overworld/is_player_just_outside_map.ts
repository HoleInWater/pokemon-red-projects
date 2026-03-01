// Converted from engine/overworld/is_player_just_outside_map.asm
class engine_overworld_is_player_just_outside_map {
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
; returns whether the player is one tile outside the map in Z
IsPlayerJustOutsideMap:
	ld a, [wYCoord]
	ld b, a
	ld a, [wCurMapHeight]
	call .compareCoordWithMapDimension
	ret z
	ld a, [wXCoord]
	ld b, a
	ld a, [wCurMapWidth]
.compareCoordWithMapDimension
	add a
	cp b
	ret z
	inc b
	ret

    */
    
    run() {
        // TODO: Implement game logic based on Z80 code above
        console.log("Running engine_overworld_is_player_just_outside_map");
    }
}
