// Converted from scripts/SaffronPidgeyHouse.asm
class scripts_SaffronPidgeyHouse {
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
SaffronPidgeyHouse_Script:
	jp EnableAutoTextBoxDrawing

SaffronPidgeyHouse_TextPointers:
	def_text_pointers
	dw_const SaffronPidgeyHouseBrunetteGirlText, TEXT_SAFFRONPIDGEYHOUSE_BRUNETTE_GIRL
	dw_const SaffronPidgeyHousePidgeyText,       TEXT_SAFFRONPIDGEYHOUSE_PIDGEY
	dw_const SaffronPidgeyHouseYoungsterText,    TEXT_SAFFRONPIDGEYHOUSE_YOUNGSTER
	dw_const SaffronPidgeyHousePaperText,        TEXT_SAFFRONPIDGEYHOUSE_PAPER

SaffronPidgeyHouseBrunetteGirlText:
	text_far _SaffronPidgeyHouseBrunetteGirlText
	text_end

SaffronPidgeyHousePidgeyText:
	text_far _SaffronPidgeyHousePidgeyText
	text_asm
	ld a, PIDGEY
	call PlayCry
	jp TextScriptEnd

SaffronPidgeyHouseYoungsterText:
	text_far _SaffronPidgeyHouseYoungsterText
	text_end

SaffronPidgeyHousePaperText:
	text_far _SaffronPidgeyHousePaperText
	text_end

    */
    
    run() {
        // TODO: Implement game logic based on Z80 code above
        console.log("Running scripts_SaffronPidgeyHouse");
    }
}
