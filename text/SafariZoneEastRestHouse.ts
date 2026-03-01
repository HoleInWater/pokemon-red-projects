// Converted from text/SafariZoneEastRestHouse.asm
class text_SafariZoneEastRestHouse {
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
_SafariZoneEastRestHouseScientistText::
	text "How many did you"
	line "catch? I'm bushed"
	cont "from the work!"
	done

_SafariZoneEastRestHouseRockerText::
	text "I caught a"
	line "CHANSEY!"

	para "That makes this"
	line "all worthwhile!"
	done

_SafariZoneEastRestHouseSilphWorkerMText::
	text "Whew! I'm tired"
	line "from all the fun!"
	done

    */
    
    run() {
        // TODO: Implement game logic based on Z80 code above
        console.log("Running text_SafariZoneEastRestHouse");
    }
}
