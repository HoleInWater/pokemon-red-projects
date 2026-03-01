class Z80_engine_slots_game_corner_slots2:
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
        # LABEL: AbleToPlaySlotsCheck
        self.A = [wSpritePlayerStateData1ImageIndex]
        self.A = self.A & $8
        # Jump to z, .done  #  not able
        self.B = COIN_CASE
        # 	predef GetQuantityOfItemInBag

        self.A = self.B
        self.A = self.A & self.A
        self.B = (GameCornerCoinCaseText_id - TextPredefs) / 2 + 1
        # Jump to z, .printCoinCaseRequired
        self.HL = wPlayerCoins
        self.A = [hli]
        self.A = self.A | [HL]
        # Jump to nz, .done  #  able to play
        self.B = (GameCornerNoCoinsText_id - TextPredefs) / 2 + 1
        # .printCoinCaseRequired

        # self.EnableAutoTextBoxDrawing()
        self.A = self.B
        # self.PrintPredefTextID()
        self.A = 0
        # .done

        # 	ld [wCanPlaySlots], a

        return
        # 

        # LABEL: GameCornerCoinCaseText:
        # 	text_far _GameCornerCoinCaseText

        # 	text_end

        # 

        # LABEL: GameCornerNoCoinsText:
        # 	text_far _GameCornerNoCoinsText

        # 	text_end


