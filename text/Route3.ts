// Converted from text/Route3.asm
class text_Route3 {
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
_Route3Text1::
	text "Whew... I better"
	line "take a rest..."
	cont "Groan..."

	para "That tunnel from"
	line "CERULEAN takes a"
	cont "lot out of you!"
	done

_Route3Youngster1BattleText::
	text "Hey! I met you in"
	line "VIRIDIAN FOREST!"
	done

_Route3Youngster1EndBattleText::
	text "You"
	line "beat me again!"
	prompt

_Route3Youngster1AfterBattleText::
	text "There are other"
	line "kinds of #MON"
	cont "than those found"
	cont "in the forest!"
	done

_Route3Youngster2BattleText::
	text "Hi! I like shorts!"
	line "They're comfy and"
	cont "easy to wear!"
	done

_Route3Youngster2EndBattleText::
	text "I don't"
	line "believe it!"
	prompt

_Route3Youngster2AfterBattleText::
	text "Are you storing"
	line "your #MON on"
	cont "PC? Each BOX can"
	cont "hold 20 #MON!"
	done

_Route3CooltrainerF1BattleText::
	text "You looked at me,"
	line "didn't you?"
	done

_Route3CooltrainerF1EndBattleText::
	text "You're"
	line "mean!"
	prompt

_Route3CooltrainerF1AfterBattleText::
	text "Quit staring if"
	line "you don't want to"
	cont "fight!"
	done

_Route3Youngster3BattleText::
	text "Are you a trainer?"
	line "Let's fight!"
	done

_Route3Youngster3EndBattleText::
	text "If I"
	line "had new #MON I"
	cont "would've won!"
	prompt

_Route3Youngster3AfterBattleText::
	text "If a #MON BOX"
	line "on the PC gets"
	cont "full, just switch"
	cont "to another BOX!"
	done

_Route3CooltrainerF2BattleText::
	text "That look you"
	line "gave me, it's so"
	cont "intriguing!"
	done

_Route3CooltrainerF2EndBattleText::
	text "Be nice!"
	prompt

_Route3CooltrainerF2AfterBattleText::
	text "Avoid fights by"
	line "not letting"
	cont "people see you!"
	done

_Route3Youngster4BattleText::
	text "Hey! You're not"
	line "wearing shorts!"
	done

_Route3Youngster4EndBattleText::
	text "Lost!"
	line "Lost! Lost!"
	prompt

_Route3Youngster4AfterBattleText::
	text "I always wear"
	line "shorts, even in"
	cont "winter!"
	done

_Route3Youngster5BattleText::
	text "You can fight my"
	line "new #MON!"
	done

_Route3Youngster5EndBattleText::
	text "Done"
	line "like dinner!"
	prompt

_Route3Youngster5AfterBattleText::
	text "Trained #MON"
	line "are stronger than"
	cont "the wild ones!"
	done

_Route3CooltrainerF3BattleText::
	text "Eek! Did you"
	line "touch me?"
	done

_Route3CooltrainerF3EndBattleText::
	text "That's it?"
	prompt

_Route3CooltrainerF3AfterBattleText::
	text "ROUTE 4 is at the"
	line "foot of MT.MOON."
	done

_Route3SignText::
	text "ROUTE 3"
	line "MT.MOON AHEAD"
	done

    */
    
    run() {
        // TODO: Implement game logic based on Z80 code above
        console.log("Running text_Route3");
    }
}
