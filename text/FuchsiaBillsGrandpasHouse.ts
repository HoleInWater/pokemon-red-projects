// Converted from text/FuchsiaBillsGrandpasHouse.asm
class text_FuchsiaBillsGrandpasHouse {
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
_FuchsiaBillsGrandpasHouseMiddleAgedWomanText::
	text "SAFARI ZONE's"
	line "WARDEN is old,"
	cont "but still active!"

	para "All his teeth are"
	line "false, though."
	done

_FuchsiaBillsGrandpasHouseBillsGrandpaText::
	text "Hmm? You've met"
	line "BILL?"

	para "He's my grandson!"

	para "He always liked"
	line "collecting things"
	cont "even as a child!"
	done

_FuchsiaBillsGrandpasHouseYoungsterText::
	text "BILL files his"
	line "own #MON data"
	cont "on his PC!"

	para "Did he show you?"
	done

    */
    
    run() {
        // TODO: Implement game logic based on Z80 code above
        console.log("Running text_FuchsiaBillsGrandpasHouse");
    }
}
