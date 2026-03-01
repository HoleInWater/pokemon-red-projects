class Z80_scripts_Route15Gate2F:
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
        # LABEL: Route15Gate2F_Script
        # Jump to DisableAutoTextBoxDrawing
        # 

        # LABEL: Route15Gate2F_TextPointers
        # 	def_text_pointers

        # 	dw_const Route15Gate2FOaksAideText,   TEXT_ROUTE15GATE2F_OAKS_AIDE

        # 	dw_const Route15Gate2FBinocularsText, TEXT_ROUTE15GATE2F_BINOCULARS

        # 

        # LABEL: Route15Gate2FOaksAideText
        # 	text_asm

        # 	CheckEvent EVENT_GOT_EXP_ALL

        # Jump to nz, .got_item
        self.A = 50
        # 	ldh [hOaksAideRequirement], a

        self.A = EXP_ALL
        # 	ldh [hOaksAideRewardItem], a

        # 	ld [wNamedObjectIndex], a

        # self.GetItemName()
        self.HL = wNameBuffer
        self.DE = wOaksAideRewardItemName
        self.BC = 0xITEM_NAME_LENGT
        # self.CopyData()
        # 	predef OaksAideScript

        # 	ldh a, [hOaksAideResult]

        # Compare A with OAKS_AIDE_GOT_ITEM
        # Jump to nz, .no_item
        # 	SetEvent EVENT_GOT_EXP_ALL

        # .got_item

        self.HL = .ExpAllText
        # self.PrintText()
        # .no_item

        # Jump to TextScriptEnd
        # 

        # LABEL: .ExpAllText
        # 	text_far _Route15Gate2FOaksAideExpAllText

        # 	text_end

        # 

        # LABEL: Route15Gate2FBinocularsText
        # 	text_asm

        self.HL = .Text
        # Jump to GateUpstairsScript_PrintIfFacingUp
        # 

        # LABEL: .Text
        # 	text_far _Route15Gate2FBinocularsText

        # 	text_end


