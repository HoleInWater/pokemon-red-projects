// Converted from text/SafariZoneWestRestHouse.asm
class text_SafariZoneWestRestHouse {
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
_SafariZoneWestRestHouseScientistText::
	text "Tossing ROCKs at"
	line "#MON might"
	cont "make them run,"
	cont "but they'll be"
	cont "easier to catch."
	done

_SafariZoneWestRestHouseCooltrainerMText::
	text "Using BAIT will"
	line "make #MON"
	cont "easier to catch."
	done

_SafariZoneWestRestHouseSilphWorkerFText::
	text "I hiked a lot, but"
	line "I didn't see any"
	cont "#MON I wanted."
	done

    */
    
    run() {
        // TODO: Implement game logic based on Z80 code above
        console.log("Running text_SafariZoneWestRestHouse");
    }
}
