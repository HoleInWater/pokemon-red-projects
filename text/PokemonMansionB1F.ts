// Converted from text/PokemonMansionB1F.asm
class text_PokemonMansionB1F {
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
_PokemonMansionB1FBurglarBattleText::
	text "Uh-oh. Where am"
	line "I now?"
	done

_PokemonMansionB1FBurglarEndBattleText::
	text "Awooh!"
	prompt

_PokemonMansionB1FBurglarAfterBattleText::
	text "You can find stuff"
	line "lying around."
	done

_PokemonMansionB1FScientistBattleText::
	text "This place is"
	line "ideal for a lab."
	done

_PokemonMansionB1FScientistEndBattleText::
	text "What"
	line "was that for?"
	prompt

_PokemonMansionB1FScientistAfterBattleText::
	text "I like it here!"
	line "It's conducive to"
	cont "my studies!"
	done

_PokemonMansionB1FDiaryText::
	text "Diary; Sept. 1"
	line "MEWTWO is far too"
	cont "powerful."

	para "We have failed to"
	line "curb its vicious"
	cont "tendencies..."
	done

    */
    
    run() {
        // TODO: Implement game logic based on Z80 code above
        console.log("Running text_PokemonMansionB1F");
    }
}
