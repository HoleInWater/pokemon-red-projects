// Converted from data/items/names.asm
class data_items_names {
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
ItemNames::
	list_start
	li "MASTER BALL"
	li "ULTRA BALL"
	li "GREAT BALL"
	li "POKé BALL"
	li "TOWN MAP"
	li "BICYCLE"
	li "?????" ; SURFBOARD
	li "SAFARI BALL"
	li "POKéDEX"
	li "MOON STONE"
	li "ANTIDOTE"
	li "BURN HEAL"
	li "ICE HEAL"
	li "AWAKENING"
	li "PARLYZ HEAL"
	li "FULL RESTORE"
	li "MAX POTION"
	li "HYPER POTION"
	li "SUPER POTION"
	li "POTION"
	li "BOULDERBADGE"
	li "CASCADEBADGE"
	li "THUNDERBADGE"
	li "RAINBOWBADGE"
	li "SOULBADGE"
	li "MARSHBADGE"
	li "VOLCANOBADGE"
	li "EARTHBADGE"
	li "ESCAPE ROPE"
	li "REPEL"
	li "OLD AMBER"
	li "FIRE STONE"
	li "THUNDERSTONE"
	li "WATER STONE"
	li "HP UP"
	li "PROTEIN"
	li "IRON"
	li "CARBOS"
	li "CALCIUM"
	li "RARE CANDY"
	li "DOME FOSSIL"
	li "HELIX FOSSIL"
	li "SECRET KEY"
	li "?????" ; ITEM_2C
	li "BIKE VOUCHER"
	li "X ACCURACY"
	li "LEAF STONE"
	li "CARD KEY"
	li "NUGGET"
	li "PP UP" ; ITEM_32
	li "POKé DOLL"
	li "FULL HEAL"
	li "REVIVE"
	li "MAX REVIVE"
	li "GUARD SPEC."
	li "SUPER REPEL"
	li "MAX REPEL"
	li "DIRE HIT"
	li "COIN"
	li "FRESH WATER"
	li "SODA POP"
	li "LEMONADE"
	li "S.S.TICKET"
	li "GOLD TEETH"
	li "X ATTACK"
	li "X DEFEND"
	li "X SPEED"
	li "X SPECIAL"
	li "COIN CASE"
	li "OAK's PARCEL"
	li "ITEMFINDER"
	li "SILPH SCOPE"
	li "POKé FLUTE"
	li "LIFT KEY"
	li "EXP.ALL"
	li "OLD ROD"
	li "GOOD ROD"
	li "SUPER ROD"
	li "PP UP"
	li "ETHER"
	li "MAX ETHER"
	li "ELIXER"
	li "MAX ELIXER"
	assert_list_length NUM_ITEMS
	li "B2F"
	li "B1F"
	li "1F"
	li "2F"
	li "3F"
	li "4F"
	li "5F"
	li "6F"
	li "7F"
	li "8F"
	li "9F"
	li "10F"
	li "11F"
	li "B4F"
	assert_list_length NUM_ITEMS + NUM_FLOORS

    */
    
    run() {
        // TODO: Implement game logic based on Z80 code above
        console.log("Running data_items_names");
    }
}
