class Z80_scripts_TradeCenter:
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
        # LABEL: TradeCenter_Script
        # self.EnableAutoTextBoxDrawing()
        # 	ldh a, [hSerialConnectionStatus]

        # Compare A with USING_INTERNAL_CLOCK
        self.A = SPRITE_FACING_LEFT
        # Jump to z, .next
        self.A = SPRITE_FACING_RIGHT
        # .next

        # 	ldh [hSpriteFacingDirection], a

        self.A = TRADECENTER_OPPONENT
        # 	ldh [hSpriteIndex], a

        # self.SetSpriteFacingDirection()
        self.HL = wStatusFlags3
        # 	bit BIT_INIT_TRADE_CENTER_FACING, [hl]

        # 	set BIT_INIT_TRADE_CENTER_FACING, [hl]

        # 	ret nz

        self.HL = wSprite01StateData2MapY
        self.A = 8  #  y
        # 	ld [hli], a

        self.A = 10  #  x
        # 	ld [hl], a

        self.A = SPRITE_FACING_LEFT
        # 	ld [wSprite01StateData1FacingDirection], a

        # 	ldh a, [hSerialConnectionStatus]

        # Compare A with USING_INTERNAL_CLOCK
        # 	ret z

        self.A = 7  #  x
        # 	ld [wSprite01StateData2MapX], a

        self.A = SPRITE_FACING_RIGHT
        # 	ld [wSprite01StateData1FacingDirection], a

        return
        # 

        # LABEL: TradeCenter_TextPointers
        # 	def_text_pointers

        # 	dw_const TradeCenterOpponentText, TEXT_TRADECENTER_OPPONENT

        # 

        # LABEL: TradeCenterOpponentText
        # 	text_far _TradeCenterOpponentText

        # 	text_end


