class Z80_scripts_GameCornerPrizeRoom:
    def __init__(self):
        self.A = 0
        self.B = 0
        self.C = 0
        self.D = 0
        self.E = 0
        self.H = 0
        self.L = 0
        self.HL = 0
        self.DE = 0
        self.BC = 0
        self.memory = [0] * 65536

    def run(self):
        # LABEL: GameCornerPrizeRoom_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: GameCornerPrizeRoom_TextPointers
        # 	def_text_pointers

        # 	dw_const GameCornerPrizeRoomBaldingGuyText,  TEXT_GAMECORNERPRIZEROOM_BALDING_GUY

        # 	dw_const GameCornerPrizeRoomGamblerText,     TEXT_GAMECORNERPRIZEROOM_GAMBLER

        # 	dw_const GameCornerPRizeRoomPrizeVendorText, TEXT_GAMECORNERPRIZEROOM_PRIZE_VENDOR_1

        # 	dw_const GameCornerPRizeRoomPrizeVendorText, TEXT_GAMECORNERPRIZEROOM_PRIZE_VENDOR_2

        # 	dw_const GameCornerPRizeRoomPrizeVendorText, TEXT_GAMECORNERPRIZEROOM_PRIZE_VENDOR_3

        # 	EXPORT TEXT_GAMECORNERPRIZEROOM_PRIZE_VENDOR_1 ; used by engine/events/prize_menu.asm

        # 

        # LABEL: GameCornerPrizeRoomBaldingGuyText
        # 	text_far _GameCornerPrizeRoomBaldingGuyText

        # 	text_end

        # 

        # LABEL: GameCornerPrizeRoomGamblerText
        # 	text_far _GameCornerPrizeRoomGamblerText

        # 	text_end

        # 

        # LABEL: GameCornerPRizeRoomPrizeVendorText
        # 	script_prize_vendor


