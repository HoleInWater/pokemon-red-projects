class Z80_scripts_WardensHouse:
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
        # LABEL: WardensHouse_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: WardensHouse_TextPointers
        # 	def_text_pointers

        # 	dw_const WardensHouseWardenText,  TEXT_WARDENSHOUSE_WARDEN

        # 	dw_const PickUpItemText,          TEXT_WARDENSHOUSE_RARE_CANDY

        # 	dw_const BoulderText,             TEXT_WARDENSHOUSE_BOULDER

        # 	dw_const WardensHouseDisplayText, TEXT_WARDENSHOUSE_DISPLAY_LEFT

        # 	dw_const WardensHouseDisplayText, TEXT_WARDENSHOUSE_DISPLAY_RIGHT

        # 

        # LABEL: WardensHouseWardenText
        # 	text_asm

        # 	CheckEvent EVENT_GOT_HM04

        # Jump to nz, .got_item
        self.B = 0xGOLD_TEET
        # self.IsItemInBag()
        # Jump to nz, .have_gold_teeth
        # 	CheckEvent EVENT_GAVE_GOLD_TEETH

        # Jump to nz, .gave_gold_teeth
        self.HL = .Gibberish1Text
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        self.HL = .Gibberish3Text
        # Jump to nz, .refused
        self.HL = .Gibberish2Text
        # .refused

        # self.PrintText()
        # Jump to .done
        # .have_gold_teeth

        self.HL = .GaveTheGoldTeethText
        # self.PrintText()
        self.A = 0xGOLD_TEET
        # 	ldh [hItemToRemoveID], a

        # 	farcall RemoveItemByID

        # 	SetEvent EVENT_GAVE_GOLD_TEETH

        # .gave_gold_teeth

        self.HL = .ThanksText
        # self.PrintText()
        # 	lb bc, HM_STRENGTH, 1

        # self.GiveItem()
        # Jump to nc, .bag_full
        self.HL = .ReceivedHM04Text
        # self.PrintText()
        # 	SetEvent EVENT_GOT_HM04

        # Jump to .done
        # .got_item

        self.HL = .HM04ExplanationText
        # self.PrintText()
        # Jump to .done
        # .bag_full

        self.HL = .HM04NoRoomText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .Gibberish1Text
        # 	text_far _WardensHouseWardenGibberish1Text

        # 	text_end

        # 

        # LABEL: .Gibberish2Text
        # 	text_far _WardensHouseWardenGibberish2Text

        # 	text_end

        # 

        # LABEL: .Gibberish3Text
        # 	text_far _WardensHouseWardenGibberish3Text

        # 	text_end

        # 

        # LABEL: .GaveTheGoldTeethText
        # 	text_far _WardensHouseWardenGaveTheGoldTeethText

        # 	sound_get_item_1

        # 

        # LABEL: .PoppedInHisTeethText
        # 	text_far _WardensHouseWardenTeethPoppedInHisTeethText

        # 	text_end

        # 

        # LABEL: .ThanksText
        # 	text_far _WardensHouseWardenThanksText

        # 	text_end

        # 

        # LABEL: .ReceivedHM04Text
        # 	text_far _WardensHouseWardenReceivedHM04Text

        # 	sound_get_item_1

        # 	text_end

        # 

        # LABEL: .HM04ExplanationText
        # 	text_far _WardensHouseWardenHM04ExplanationText

        # 	text_end

        # 

        # LABEL: .HM04NoRoomText
        # 	text_far _WardensHouseWardenHM04NoRoomText

        # 	text_end

        # 

        # LABEL: WardensHouseDisplayText
        # 	text_asm

        # 	ldh a, [hTextID]

        # Compare A with TEXT_WARDENSHOUSE_DISPLAY_LEFT
        self.HL = .MerchandiseText
        # Jump to nz, .print_text
        self.HL = .PhotosAndFossilsText
        # .print_text

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .PhotosAndFossilsText
        # 	text_far _WardensHouseDisplayPhotosAndFossilsText

        # 	text_end

        # 

        # LABEL: .MerchandiseText
        # 	text_far _WardensHouseDisplayMerchandiseText

        # 	text_end


