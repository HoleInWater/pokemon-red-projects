class Z80_scripts_Route1:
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
        # LABEL: Route1_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: Route1_TextPointers
        # 	def_text_pointers

        # 	dw_const Route1Youngster1Text, TEXT_ROUTE1_YOUNGSTER1

        # 	dw_const Route1Youngster2Text, TEXT_ROUTE1_YOUNGSTER2

        # 	dw_const Route1SignText,       TEXT_ROUTE1_SIGN

        # 

        # LABEL: Route1Youngster1Text
        # 	text_asm

        # 	CheckAndSetEvent EVENT_GOT_POTION_SAMPLE

        # Jump to nz, .got_item
        self.HL = .MartSampleText
        # self.PrintText()
        # 	lb bc, POTION, 1

        # self.GiveItem()
        # Jump to nc, .bag_full
        self.HL = .GotPotionText
        # Jump to .done
        # .bag_full

        self.HL = .NoRoomText
        # Jump to .done
        # .got_item

        self.HL = .AlsoGotPokeballsText
        # .done

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .MartSampleText
        # 	text_far _Route1Youngster1MartSampleText

        # 	text_end

        # 

        # LABEL: .GotPotionText
        # 	text_far _Route1Youngster1GotPotionText

        # 	sound_get_item_1

        # 	text_end

        # 

        # LABEL: .AlsoGotPokeballsText
        # 	text_far _Route1Youngster1AlsoGotPokeballsText

        # 	text_end

        # 

        # LABEL: .NoRoomText
        # 	text_far _Route1Youngster1NoRoomText

        # 	text_end

        # 

        # LABEL: Route1Youngster2Text
        # 	text_far _Route1Youngster2Text

        # 	text_end

        # 

        # LABEL: Route1SignText
        # 	text_far _Route1SignText

        # 	text_end


