class Z80_scripts_Route11Gate2F:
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
        # LABEL: Route11Gate2F_Script
        # Jump to DisableAutoTextBoxDrawing
        # 

        # LABEL: Route11Gate2F_TextPointers
        # 	def_text_pointers

        # 	dw_const Route11Gate2FYoungsterText,       TEXT_ROUTE11GATE2F_YOUNGSTER

        # 	dw_const Route11Gate2FOaksAideText,        TEXT_ROUTE11GATE2F_OAKS_AIDE

        # 	dw_const Route11Gate2FLeftBinocularsText,  TEXT_ROUTE11GATE2F_LEFT_BINOCULARS

        # 	dw_const Route11Gate2FRightBinocularsText, TEXT_ROUTE11GATE2F_RIGHT_BINOCULARS

        # 

        # LABEL: Route11Gate2FYoungsterText
        # 	text_asm

        self.A = 0  #  TRADE_FOR_TERRY
        # 	ld [wWhichTrade], a

        # 	predef DoInGameTradeDialogue

        # LABEL: Route11Gate2FScriptEnd
        # Jump to TextScriptEnd
        # 

        # LABEL: Route11Gate2FOaksAideText
        # 	text_asm

        # 	CheckEvent EVENT_GOT_ITEMFINDER, 1

        # Jump to c, .got_item
        self.A = 30
        # 	ldh [hOaksAideRequirement], a

        self.A = ITEMFINDER
        # 	ldh [hOaksAideRewardItem], a

        # 	ld [wNamedObjectIndex], a

        # self.GetItemName()
        self.H = self.D
        self.L = self.E
        self.DE = wOaksAideRewardItemName
        self.BC = 0xITEM_NAME_LENGT
        # self.CopyData()
        # 	predef OaksAideScript

        # 	ldh a, [hOaksAideResult]

        self.A = (self.A - 1) & 0xFF  #  OAKS_AIDE_GOT_ITEM?
        # Jump to nz, .no_item
        # 	SetEvent EVENT_GOT_ITEMFINDER

        # .got_item

        self.HL = .ItemfinderDescriptionText
        # self.PrintText()
        # .no_item

        # Jump to Route11Gate2FScriptEnd
        # 

        # LABEL: .ItemfinderDescriptionText
        # 	text_far _Route11Gate2FOaksAideItemfinderDescriptionText

        # 	text_end

        # 

        # LABEL: Route11Gate2FLeftBinocularsText
        # 	text_asm

        self.A = [wSpritePlayerStateData1FacingDirection]
        # Compare A with SPRITE_FACING_UP
        # Jump to nz, GateUpstairsScript_PrintIfFacingUp
        # 	CheckEvent EVENT_BEAT_ROUTE12_SNORLAX

        self.HL = .SnorlaxText
        # Jump to z, .print
        self.HL = .NoSnorlaxText
        # .print

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .SnorlaxText
        # 	text_far _Route11Gate2FLeftBinocularsSnorlaxText

        # 	text_end

        # 

        # LABEL: .NoSnorlaxText
        # 	text_far _Route11Gate2FLeftBinocularsNoSnorlaxText

        # 	text_end

        # 

        # LABEL: Route11Gate2FRightBinocularsText
        # 	text_asm

        self.HL = .Text
        # Jump to GateUpstairsScript_PrintIfFacingUp
        # 

        # LABEL: .Text
        # 	text_far _Route11Gate2FRightBinocularsText

        # 	text_end


