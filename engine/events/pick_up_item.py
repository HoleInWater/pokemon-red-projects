class Z80_engine_events_pick_up_item:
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
        # LABEL: PickUpItem
        # self.EnableAutoTextBoxDrawing()
        # 

        # 	ldh a, [hSpriteIndex]

        self.B = self.A
        self.HL = wMissableObjectList
        # .missableObjectsListLoop

        self.A = [hli]
        # Compare A with $ff
        # 	ret z

        # Compare A with b
        # Jump to z, .isMissable
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .missableObjectsListLoop
        # 

        # .isMissable

        self.A = [hl]
        # 	ldh [hMissableObjectIndex], a

        # 

        self.HL = wMapSpriteExtraData
        # 	ldh a, [hSpriteIndex]

        self.A = (self.A - 1) & 0xFF
        # 	add a

        self.D = 0
        self.E = self.A
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hl]
        self.B = self.A  #  item
        self.C = 1  #  quantity
        # self.GiveItem()
        # Jump to nc, .BagFull
        # 

        # 	ldh a, [hMissableObjectIndex]

        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.A = 1
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        self.HL = FoundItemText
        # Jump to .print
        # 

        # .BagFull

        self.HL = NoMoreRoomForItemText
        # .print

        # self.PrintText()
        return
        # 

        # LABEL: FoundItemText
        # 	text_far _FoundItemText

        # 	sound_get_item_1

        # 	text_end

        # 

        # LABEL: NoMoreRoomForItemText
        # 	text_far _NoMoreRoomForItemText

        # 	text_end


