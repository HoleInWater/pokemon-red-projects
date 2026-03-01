// Converted from data/tilesets/spinner_tiles.asm
class data_tilesets_spinner_tiles {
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
MACRO spinner
; \1: source
; \2: offset (BANK() chokes on literals)
; \3: dest
	dw \1 tile \2
	db 1
	db BANK(\1)
	dw vTileset tile \3
ENDM

FacilitySpinnerArrows:
	spinner SpinnerArrowAnimTiles, 0,   $20
	spinner SpinnerArrowAnimTiles, 1,   $21
	spinner SpinnerArrowAnimTiles, 2,   $30
	spinner SpinnerArrowAnimTiles, 3,   $31
	spinner Facility_GFX,          $20, $20
	spinner Facility_GFX,          $21, $21
	spinner Facility_GFX,          $30, $30
	spinner Facility_GFX,          $31, $31

GymSpinnerArrows:
	spinner SpinnerArrowAnimTiles, 1,   $3c
	spinner SpinnerArrowAnimTiles, 3,   $3d
	spinner SpinnerArrowAnimTiles, 0,   $4c
	spinner SpinnerArrowAnimTiles, 2,   $4d
	spinner Gym_GFX,               $3c, $3c
	spinner Gym_GFX,               $3d, $3d
	spinner Gym_GFX,               $4c, $4c
	spinner Gym_GFX,               $4d, $4d

    */
    
    run() {
        // TODO: Implement game logic based on Z80 code above
        console.log("Running data_tilesets_spinner_tiles");
    }
}
