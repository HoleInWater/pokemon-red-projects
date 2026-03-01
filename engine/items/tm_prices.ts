// Converted from engine/items/tm_prices.asm
class engine_items_tm_prices {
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
GetMachinePrice::
; Input:  [wCurItem] = Item ID of a TM
; Output: Stores the TM price at hItemPrice
	ld a, [wCurItem]
	sub TM01 ; underflows below 0 for HM items (before TM items)
	ret c ; HMs are priceless
	ld d, a
	ld hl, TechnicalMachinePrices
	srl a
	ld c, a
	ld b, 0
	add hl, bc
	ld a, [hl] ; a contains byte whose high or low nybble is the TM price (in thousands)
	srl d
	jr nc, .highNybbleIsPrice ; is TM id odd?
	swap a
.highNybbleIsPrice
	and $f0
	ldh [hItemPrice + 1], a
	xor a
	ldh [hItemPrice], a
	ldh [hItemPrice + 2], a
	ret

INCLUDE "data/items/tm_prices.asm"

    */
    
    run() {
        // TODO: Implement game logic based on Z80 code above
        console.log("Running engine_items_tm_prices");
    }
}
