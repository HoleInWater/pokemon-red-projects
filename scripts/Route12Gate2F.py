class Z80_scripts_Route12Gate2F:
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
        # LABEL: Route12Gate2F_Script
        # Jump to DisableAutoTextBoxDrawing
        # 

        # LABEL: Route12Gate2F_TextPointers
        # 	def_text_pointers

        # 	dw_const Route12Gate2FBrunetteGirlText,    TEXT_ROUTE12GATE2F_BRUNETTE_GIRL

        # 	dw_const Route12Gate2FLeftBinocularsText,  TEXT_ROUTE12GATE2F_LEFT_BINOCULARS

        # 	dw_const Route12Gate2FRightBinocularsText, TEXT_ROUTE12GATE2F_RIGHT_BINOCULARS

        # 

        # LABEL: Route12Gate2FBrunetteGirlText
        # 	text_asm

        # 	CheckEvent EVENT_GOT_TM39, 1

        # Jump to c, .got_item
        self.HL = .YouCanHaveThisText
        # self.PrintText()
        # 	lb bc, TM_SWIFT, 1

        # self.GiveItem()
        # Jump to nc, .bag_full
        self.HL = .ReceivedTM39Text
        # self.PrintText()
        # 	SetEvent EVENT_GOT_TM39

        # Jump to .done
        # .bag_full

        self.HL = .TM39NoRoomText
        # self.PrintText()
        # Jump to .done
        # .got_item

        self.HL = .TM39ExplanationText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .YouCanHaveThisText
        # 	text_far _Route12Gate2FBrunetteGirlYouCanHaveThisText

        # 	text_end

        # 

        # LABEL: .ReceivedTM39Text
        # 	text_far _Route12Gate2FBrunetteGirlReceivedTM39Text

        # 	sound_get_item_1

        # 	text_end

        # 

        # LABEL: .TM39ExplanationText
        # 	text_far _Route12Gate2FBrunetteGirlTM39ExplanationText

        # 	text_end

        # 

        # LABEL: .TM39NoRoomText
        # 	text_far _Route12Gate2FBrunetteGirlTM39NoRoomText

        # 	text_end

        # 

        # LABEL: Route12Gate2FLeftBinocularsText
        # 	text_asm

        self.HL = .Text
        # Jump to GateUpstairsScript_PrintIfFacingUp
        # 

        # LABEL: .Text
        # 	text_far _Route12Gate2FLeftBinocularsText

        # 	text_end

        # 

        # LABEL: Route12Gate2FRightBinocularsText
        # 	text_asm

        self.HL = .Text
        # Jump to GateUpstairsScript_PrintIfFacingUp
        # 

        # LABEL: .Text
        # 	text_far _Route12Gate2FRightBinocularsText

        # 	text_end

        # 

        # LABEL: GateUpstairsScript_PrintIfFacingUp
        self.A = [wSpritePlayerStateData1FacingDirection]
        # Compare A with SPRITE_FACING_UP
        # Jump to z, .up
        self.A = TRUE
        # Jump to .done
        # .up

        # self.PrintText()
        self.A = 0
        # .done

        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        # Jump to TextScriptEnd

