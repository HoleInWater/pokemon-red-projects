class Z80_scripts_LavenderMart:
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
        # LABEL: LavenderMart_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: LavenderMart_TextPointers
        # 	def_text_pointers

        # 	dw_const LavenderMartClerkText,        TEXT_LAVENDERMART_CLERK

        # 	dw_const LavenderMartBaldingGuyText,   TEXT_LAVENDERMART_BALDING_GUY

        # 	dw_const LavenderMartCooltrainerMText, TEXT_LAVENDERMART_COOLTRAINER_M

        # 

        # LABEL: LavenderMartBaldingGuyText
        # 	text_far _LavenderMartBaldingGuyText

        # 	text_end

        # 

        # LABEL: LavenderMartCooltrainerMText
        # 	text_asm

        # 	CheckEvent EVENT_RESCUED_MR_FUJI

        # Jump to nz, .Nugget
        self.HL = .ReviveText
        # self.PrintText()
        # Jump to .done
        # .Nugget

        self.HL = .NuggetText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # .ReviveText

        # 	text_far _LavenderMartCooltrainerMReviveText

        # 	text_end

        # 

        # .NuggetText

        # 	text_far _LavenderMartCooltrainerMNuggetText

        # 	text_end


