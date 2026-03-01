// Converted from text/RocketHideoutB1F.asm
class text_RocketHideoutB1F {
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
_RocketHideoutB1FRocket5EndBattleText::
	text "Why...?@"
	text_end

_RocketHideoutB1FRocket1BattleText::
	text "Who are you? How"
	line "did you get here?"
	done

_RocketHideoutB1FRocket1EndBattleText::
	text "Oww!"
	line "Beaten!"
	prompt

_RocketHideoutB1FRocket1AfterBattleText::
	text "Are you dissing"
	line "TEAM ROCKET?"
	done

_RocketHideoutB1FRocket2BattleText::
	text "You broke into"
	line "our operation?"
	done

_RocketHideoutB1FRocket2EndBattleText::
	text "Burnt!"
	prompt

_RocketHideoutB1FRocket2AfterBattleText::
	text "You're not going"
	line "to get away with"
	cont "this, brat!"
	done

_RocketHideoutB1FRocket3BattleText::
	text "Intruder alert!"
	done

_RocketHideoutB1FRocket3EndBattleText::
	text "I"
	line "can't do it!"
	prompt

_RocketHideoutB1FRocket3AfterBattleText::
	text "SILPH SCOPE?"
	line "I don't know"
	cont "where it is!"
	done

_RocketHideoutB1FRocket4BattleText::
	text "Why did you come"
	line "here?"
	done

_RocketHideoutB1FRocket4EndBattleText::
	text "This"
	line "won't do!"
	prompt

_RocketHideoutB1FRocket4AfterBattleText::
	text "OK, I'll talk!"
	line "Take the elevator"
	cont "to see my BOSS!"
	done

_RocketHideoutB1FRocket5BattleText::
	text "Are you lost, you"
	line "little rat?"
	done

_RocketHideoutB1FRocket5AfterBattleText::
	text "Uh-oh, that fight"
	line "opened the door!"
	done

    */
    
    run() {
        // TODO: Implement game logic based on Z80 code above
        console.log("Running text_RocketHideoutB1F");
    }
}
