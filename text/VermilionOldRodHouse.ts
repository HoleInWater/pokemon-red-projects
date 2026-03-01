// Converted from text/VermilionOldRodHouse.asm
class text_VermilionOldRodHouse {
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
_VermilionOldRodHouseFishingGuruDoYouLikeToFishText::
	text "I'm the FISHING"
	line "GURU!"

	para "I simply Looove"
	line "fishing!"

	para "Do you like to"
	line "fish?"
	done

_VermilionOldRodHouseFishingGuruTakeThisText::
	text "Grand! I like"
	line "your style!"

	para "Take this and"
	line "fish, young one!"

	para "<PLAYER> received"
	line "an @"
	text_ram wStringBuffer
	text "!@"
	text_end

_VermilionOldRodHouseFishingGuruFishingIsAWayOfLifeText::
	text_start

	para "Fishing is a way"
	line "of life!"

	para "From the seas to"
	line "rivers, go out"
	cont "and land the big"
	cont "one, young one!"
	done

_VermilionOldRodHouseFishingGuruThatsSoDisappointingText::
	text "Oh... That's so"
	line "disappointing..."
	done

_VermilionOldRodHouseFishingGuruHowAreTheFishBitingText::
	text "Hello there,"
	line "<PLAYER>!"

	para "How are the fish"
	line "biting?"
	done

_VermilionOldRodHouseFishingGuruNoRoomText::
	text "Oh no!"

	para "You have no room"
	line "for my gift!"
	done

    */
    
    run() {
        // TODO: Implement game logic based on Z80 code above
        console.log("Running text_VermilionOldRodHouse");
    }
}
