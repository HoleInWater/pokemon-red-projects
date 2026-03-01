// Converted from text/SilphCo10F.asm
class text_SilphCo10F {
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
_SilphCo10FSilphWorkerFImScaredText::
	text "Waaaaa!"
	cont "I'm scared!"
	done

_SilphCo10FSilphWorkerFQuietAboutMyCryingText::
	text "Please keep quiet"
	line "about my crying!"
	done

_SilphCo10FRocketBattleText::
	text "Welcome to the"
	line "10F! So good of"
	cont "you to join me!"
	done

_SilphCo10FRocketEndBattleText::
	text "I'm"
	line "stunned!"
	prompt

_SilphCo10FRocketAfterBattleText::
	text "Nice try, but the"
	line "boardroom is up"
	cont "one more floor!"
	done

_SilphCo10FScientistBattleText::
	text "Enough of your"
	line "silly games!"
	done

_SilphCo10FScientistEndBattleText::
	text "No"
	line "continues left!"
	prompt

_SilphCo10FScientistAfterBattleText::
	text "Are you satisfied"
	line "with beating me?"
	cont "Then go on home!"
	done

    */
    
    run() {
        // TODO: Implement game logic based on Z80 code above
        console.log("Running text_SilphCo10F");
    }
}
