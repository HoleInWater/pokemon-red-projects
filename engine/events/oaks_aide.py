class Z80_engine_events_oaks_aide:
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
        # LABEL: OaksAideScript
        self.HL = OaksAideHiText
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .choseNo
        self.HL = wPokedexOwned
        self.B = wPokedexOwnedEnd - wPokedexOwned
        # self.CountSetBits()
        self.A = [wNumSetBits]
        # 	ldh [hOaksAideNumMonsOwned], a

        self.B = self.A
        # 	ldh a, [hOaksAideRequirement]

        # Compare A with b
        # Jump to z, .giveItem
        # Jump to nc, .notEnoughOwnedMons
        # .giveItem

        self.HL = OaksAideHereYouGoText
        # self.PrintText()
        # 	ldh a, [hOaksAideRewardItem]

        self.B = self.A
        self.C = 1
        # self.GiveItem()
        # Jump to nc, .bagFull
        self.HL = OaksAideGotItemText
        # self.PrintText()
        self.A = OAKS_AIDE_GOT_ITEM
        # Jump to .done
        # .bagFull

        self.HL = OaksAideNoRoomText
        # self.PrintText()
        self.A = 0  #  OAKS_AIDE_BAG_FULL
        # Jump to .done
        # .notEnoughOwnedMons

        self.HL = OaksAideUhOhText
        # self.PrintText()
        self.A = OAKS_AIDE_NOT_ENOUGH_MONS
        # Jump to .done
        # .choseNo

        self.HL = OaksAideComeBackText
        # self.PrintText()
        self.A = OAKS_AIDE_REFUSED
        # .done

        # 	ldh [hOaksAideResult], a

        return
        # 

        # LABEL: OaksAideHiText
        # 	text_far _OaksAideHiText

        # 	text_end

        # 

        # LABEL: OaksAideUhOhText
        # 	text_far _OaksAideUhOhText

        # 	text_end

        # 

        # LABEL: OaksAideComeBackText
        # 	text_far _OaksAideComeBackText

        # 	text_end

        # 

        # LABEL: OaksAideHereYouGoText
        # 	text_far _OaksAideHereYouGoText

        # 	text_end

        # 

        # LABEL: OaksAideGotItemText
        # 	text_far _OaksAideGotItemText

        # 	sound_get_item_1

        # 	text_end

        # 

        # LABEL: OaksAideNoRoomText
        # 	text_far _OaksAideNoRoomText

        # 	text_end


