class Z80_scripts_Route2Gate:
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
        # LABEL: Route2Gate_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: Route2Gate_TextPointers
        # 	def_text_pointers

        # 	dw_const Route2GateOaksAideText,  TEXT_ROUTE2GATE_OAKS_AIDE

        # 	dw_const Route2GateYoungsterText, TEXT_ROUTE2GATE_YOUNGSTER

        # 

        # LABEL: Route2GateOaksAideText
        # 	text_asm

        # 	CheckEvent EVENT_GOT_HM05

        # Jump to nz, .got_item
        self.A = 10
        # 	ldh [hOaksAideRequirement], a

        self.A = 0xHM_FLAS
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
        # 	SetEvent EVENT_GOT_HM05

        # .got_item

        self.HL = .FlashExplanationText
        # self.PrintText()
        # .no_item

        # Jump to TextScriptEnd
        # 

        # LABEL: .FlashExplanationText
        # 	text_far _Route2GateOaksAideFlashExplanationText

        # 	text_end

        # 

        # LABEL: Route2GateYoungsterText
        # 	text_far _Route2GateYoungsterText

        # 	text_end


