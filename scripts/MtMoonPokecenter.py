class Z80_scripts_MtMoonPokecenter:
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
        # LABEL: MtMoonPokecenter_Script
        # self.Serial_TryEstablishingExternallyClockedConnection()
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: MtMoonPokecenter_TextPointers
        # 	def_text_pointers

        # 	dw_const MtMoonPokecenterNurseText,            TEXT_MTMOONPOKECENTER_NURSE

        # 	dw_const MtMoonPokecenterYoungsterText,        TEXT_MTMOONPOKECENTER_YOUNGSTER

        # 	dw_const MtMoonPokecenterGentlemanText,        TEXT_MTMOONPOKECENTER_GENTLEMAN

        # 	dw_const MtMoonPokecenterMagikarpSalesmanText, TEXT_MTMOONPOKECENTER_MAGIKARP_SALESMAN

        # 	dw_const MtMoonPokecenterClipboardText,        TEXT_MTMOONPOKECENTER_CLIPBOARD

        # 	dw_const MtMoonPokecenterLinkReceptionistText, TEXT_MTMOONPOKECENTER_LINK_RECEPTIONIST

        # 

        # LABEL: MtMoonPokecenterNurseText
        # 	script_pokecenter_nurse

        # 

        # LABEL: MtMoonPokecenterYoungsterText
        # 	text_far _MtMoonPokecenterYoungsterText

        # 	text_end

        # 

        # LABEL: MtMoonPokecenterGentlemanText
        # 	text_far _MtMoonPokecenterGentlemanText

        # 	text_end

        # 

        # LABEL: MtMoonPokecenterMagikarpSalesmanText
        # 	text_asm

        # 	CheckEvent EVENT_BOUGHT_MAGIKARP, 1

        # Jump to c, .alreadyBoughtMagikarp
        self.HL = .IGotADealText
        # self.PrintText()
        self.A = MONEY_BOX
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .choseNo
        # 	ldh [hMoney], a

        # 	ldh [hMoney + 2], a

        self.A = 0x5
        # 	ldh [hMoney + 1], a

        # self.HasEnoughMoney()
        # Jump to nc, .enoughMoney
        self.HL = .NoMoneyText
        # Jump to .printText
        # .enoughMoney

        # 	lb bc, MAGIKARP, 5

        # self.GivePokemon()
        # Jump to nc, .done
        self.A = 0
        # 	ld [wPriceTemp], a

        # 	ld [wPriceTemp + 2], a

        self.A = 0x5
        # 	ld [wPriceTemp + 1], a

        self.HL = wPriceTemp + 2
        self.DE = wPlayerMoney + 2
        self.C = 0x3
        # 	predef SubBCDPredef

        self.A = MONEY_BOX
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        # 	SetEvent EVENT_BOUGHT_MAGIKARP

        # Jump to .done
        # .choseNo

        self.HL = .NoText
        # Jump to .printText
        # .alreadyBoughtMagikarp

        self.HL = .NoRefundsText
        # .printText

        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # .IGotADealText

        # 	text_far _MtMoonPokecenterMagikarpSalesmanIGotADealText

        # 	text_end

        # 

        # .NoText

        # 	text_far _MtMoonPokecenterMagikarpSalesmanNoText

        # 	text_end

        # 

        # .NoMoneyText

        # 	text_far _MtMoonPokecenterMagikarpSalesmanNoMoneyText

        # 	text_end

        # 

        # .NoRefundsText

        # 	text_far _MtMoonPokecenterMagikarpSalesmanNoRefundsText

        # 	text_end

        # 

        # LABEL: MtMoonPokecenterClipboardText
        # 	text_far _MtMoonPokecenterClipboardText

        # 	text_end

        # 

        # LABEL: MtMoonPokecenterLinkReceptionistText
        # 	script_cable_club_receptionist


