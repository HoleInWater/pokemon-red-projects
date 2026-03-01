class Z80_scripts_ViridianMart:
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
        # LABEL: ViridianMart_Script
        # self.ViridianMartCheckParcelDeliveredScript()
        # self.EnableAutoTextBoxDrawing()
        self.HL = ViridianMart_ScriptPointers
        self.A = [wViridianMartCurScript]
        # Jump to CallFunctionInTable
        # 

        # LABEL: ViridianMartCheckParcelDeliveredScript
        # 	CheckEvent EVENT_OAK_GOT_PARCEL

        # Jump to nz, .delivered_parcel
        self.HL = ViridianMart_TextPointers
        # Jump to .done
        # .delivered_parcel

        self.HL = ViridianMart_TextPointers2
        # .done

        self.A = self.L
        # 	ld [wCurMapTextPtr], a

        self.A = self.H
        # 	ld [wCurMapTextPtr+1], a

        return
        # 

        # LABEL: ViridianMart_ScriptPointers
        # 	def_script_pointers

        # 	dw_const ViridianMartDefaultScript,    SCRIPT_VIRIDIANMART_DEFAULT

        # 	dw_const ViridianMartOaksParcelScript, SCRIPT_VIRIDIANMART_OAKS_PARCEL

        # 	dw_const ViridianMartNoopScript,       SCRIPT_VIRIDIANMART_NOOP

        # 

        # LABEL: ViridianMartDefaultScript
        # self.UpdateSprites()
        self.A = TEXT_VIRIDIANMART_CLERK_YOU_CAME_FROM_PALLET_TOWN
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.HL = wSimulatedJoypadStatesEnd
        self.DE = .PlayerMovement
        # self.DecodeRLEList()
        self.A = (self.A - 1) & 0xFF
        # 	ld [wSimulatedJoypadStatesIndex], a

        # self.StartSimulatingJoypadStates()
        self.A = SCRIPT_VIRIDIANMART_OAKS_PARCEL
        # 	ld [wViridianMartCurScript], a

        return
        # 

        # LABEL: .PlayerMovement
        # 	db PAD_LEFT, 1

        # 	db PAD_UP, 2

        # 	db -1 ; end

        # 

        # LABEL: ViridianMartOaksParcelScript
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        # self.Delay3()
        self.A = TEXT_VIRIDIANMART_CLERK_PARCEL_QUEST
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # 	lb bc, OAKS_PARCEL, 1

        # self.GiveItem()
        # 	SetEvent EVENT_GOT_OAKS_PARCEL

        self.A = SCRIPT_VIRIDIANMART_NOOP
        # 	ld [wViridianMartCurScript], a

        # 	; fallthrough

        # LABEL: ViridianMartNoopScript
        return
        # 

        # LABEL: ViridianMart_TextPointers
        # 	dw ViridianMartClerkSayHiToOakText

        # 	dw ViridianMartYoungsterText

        # 	dw ViridianMartCooltrainerMText

        # 	const_def 4

        # 	dw_const ViridianMartClerkYouCameFromPalletTownText, TEXT_VIRIDIANMART_CLERK_YOU_CAME_FROM_PALLET_TOWN

        # 	dw_const ViridianMartClerkParcelQuestText,           TEXT_VIRIDIANMART_CLERK_PARCEL_QUEST

        # 

        # LABEL: ViridianMart_TextPointers2
        # 	; This becomes the primary text pointers table when Oak's parcel has been delivered.

        # 	def_text_pointers

        # 	dw_const ViridianMartClerkText,        TEXT_VIRIDIANMART_CLERK

        # 	dw_const ViridianMartYoungsterText,    TEXT_VIRIDIANMART_YOUNGSTER

        # 	dw_const ViridianMartCooltrainerMText, TEXT_VIRIDIANMART_COOLTRAINER_M

        # 

        # LABEL: ViridianMartClerkSayHiToOakText
        # 	text_far _ViridianMartClerkSayHiToOakText

        # 	text_end

        # 

        # LABEL: ViridianMartClerkYouCameFromPalletTownText
        # 	text_far _ViridianMartClerkYouCameFromPalletTownText

        # 	text_end

        # 

        # LABEL: ViridianMartClerkParcelQuestText
        # 	text_far _ViridianMartClerkParcelQuestText

        # 	sound_get_key_item

        # 	text_end

        # 

        # LABEL: ViridianMartYoungsterText
        # 	text_far _ViridianMartYoungsterText

        # 	text_end

        # 

        # LABEL: ViridianMartCooltrainerMText
        # 	text_far _ViridianMartCooltrainerMText

        # 	text_end


