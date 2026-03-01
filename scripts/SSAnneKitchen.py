class Z80_scripts_SSAnneKitchen:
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
        # LABEL: SSAnneKitchen_Script
        # self.EnableAutoTextBoxDrawing()
        return
        # 

        # LABEL: SSAnneKitchen_TextPointers
        # 	def_text_pointers

        # 	dw_const SSAnneKitchenCook1Text, TEXT_SSANNEKITCHEN_COOK1

        # 	dw_const SSAnneKitchenCook2Text, TEXT_SSANNEKITCHEN_COOK2

        # 	dw_const SSAnneKitchenCook3Text, TEXT_SSANNEKITCHEN_COOK3

        # 	dw_const SSAnneKitchenCook4Text, TEXT_SSANNEKITCHEN_COOK4

        # 	dw_const SSAnneKitchenCook5Text, TEXT_SSANNEKITCHEN_COOK5

        # 	dw_const SSAnneKitchenCook6Text, TEXT_SSANNEKITCHEN_COOK6

        # 	dw_const SSAnneKitchenCook7Text, TEXT_SSANNEKITCHEN_COOK7

        # 

        # LABEL: SSAnneKitchenCook1Text
        # 	text_far _SSAnneKitchenCook1Text

        # 	text_end

        # 

        # LABEL: SSAnneKitchenCook2Text
        # 	text_far _SSAnneKitchenCook2Text

        # 	text_end

        # 

        # LABEL: SSAnneKitchenCook3Text
        # 	text_far _SSAnneKitchenCook3Text

        # 	text_end

        # 

        # LABEL: SSAnneKitchenCook4Text
        # 	text_far _SSAnneKitchenCook4Text

        # 	text_end

        # 

        # LABEL: SSAnneKitchenCook5Text
        # 	text_far _SSAnneKitchenCook5Text

        # 	text_end

        # 

        # LABEL: SSAnneKitchenCook6Text
        # 	text_far _SSAnneKitchenCook6Text

        # 	text_end

        # 

        # LABEL: SSAnneKitchenCook7Text
        # 	text_asm

        self.HL = .MainCourseIsText
        # self.PrintText()
        # 	ldh a, [hRandomAdd]

        # 	bit 7, a

        # Jump to z, .not_dialog_1
        self.HL = .SalmonDuSaladText
        # Jump to .done
        # .not_dialog_1

        # 	bit 4, a

        # Jump to z, .not_dialog_2
        self.HL = .EelsAuBarbecueText
        # Jump to .done
        # .not_dialog_2

        self.HL = .PrimeBeefSteakText
        # .done

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .MainCourseIsText
        # 	text_far _SSAnneKitchenCook7MainCourseIsText

        # 	text_end

        # 

        # LABEL: .SalmonDuSaladText
        # 	text_far SSAnneKitchenCook7SalmonDuSaladText

        # 	text_end

        # 

        # LABEL: .EelsAuBarbecueText
        # 	text_far SSAnneKitchenCook7EelsAuBarbecueText

        # 	text_end

        # 

        # LABEL: .PrimeBeefSteakText
        # 	text_far SSAnneKitchenCook7PrimeBeefSteakText

        # 	text_end


