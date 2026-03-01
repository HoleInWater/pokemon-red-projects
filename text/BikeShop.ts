// Converted from text/BikeShop.asm
class text_BikeShop {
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
_BikeShopClerkWelcomeText::
	text "Hi! Welcome to"
	line "our BIKE SHOP."

	para "Have we got just"
	line "the BIKE for you!"
	prompt

_BikeShopClerkDoYouLikeItText::
	text "It's a cool BIKE!"
	line "Do you want it?"
	done

_BikeShopCantAffordText::
	text "Sorry! You can't"
	line "afford it!"
	prompt

_BikeShopClerkOhThatsAVoucherText::
	text "Oh, that's..."

	para "A BIKE VOUCHER!"

	para "OK! Here you go!"
	prompt

_BikeShopExchangedVoucherText::
	text "<PLAYER> exchanged"
	line "the BIKE VOUCHER"
	cont "for a BICYCLE.@"
	text_end

_BikeShopComeAgainText::
	text "Come back again"
	line "some time!"
	done

_BikeShopClerkHowDoYouLikeYourBicycleText::
	text "How do you like"
	line "your new BICYCLE?"

	para "You can take it"
	line "on CYCLING ROAD"
	cont "and in caves!"
	done

_BikeShopBagFullText::
	text "You better make"
	line "room for this!"
	done

_BikeShopMiddleAgedWomanText::
	text "A plain city BIKE"
	line "is good enough"
	cont "for me!"

	para "You can't put a"
	line "shopping basket"
	cont "on an MTB!"
	done

_BikeShopYoungsterTheseBikesAreExpensiveText::
	text "These BIKEs are"
	line "cool, but they're"
	cont "way expensive!"
	done

_BikeShopYoungsterCoolBikeText::
	text "Wow. Your BIKE is"
	line "really cool!"
	done

    */
    
    run() {
        // TODO: Implement game logic based on Z80 code above
        console.log("Running text_BikeShop");
    }
}
