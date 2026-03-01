// Converted from text/CinnabarPokecenter.asm
class text_CinnabarPokecenter {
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
_CinnabarPokecenterCooltrainerFText::
	text "You can cancel"
	line "evolution."

	para "When a #MON is"
	line "evolving, you can"
	cont "stop it and leave"
	cont "it the way it is."
	done

_CinnabarPokecenterGentlemanText::
	text "Do you have any"
	line "friends?"

	para "#MON you get"
	line "in trades grow"
	cont "very quickly."

	para "I think it's"
	line "worth a try!"
	done

    */
    
    run() {
        // TODO: Implement game logic based on Z80 code above
        console.log("Running text_CinnabarPokecenter");
    }
}
