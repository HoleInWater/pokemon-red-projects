class Z80_scripts_CopycatsHouse2F:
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
        # LABEL: CopycatsHouse2F_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: CopycatsHouse2F_TextPointers
        # 	def_text_pointers

        # 	dw_const CopycatsHouse2FCopycatText,      TEXT_COPYCATSHOUSE2F_COPYCAT

        # 	dw_const CopycatsHouse2FDoduoText,        TEXT_COPYCATSHOUSE2F_DODUO

        # 	dw_const CopycatsHouse2FRareDollText,     TEXT_COPYCATSHOUSE2F_MONSTER

        # 	dw_const CopycatsHouse2FRareDollText,     TEXT_COPYCATSHOUSE2F_BIRD

        # 	dw_const CopycatsHouse2FRareDollText,     TEXT_COPYCATSHOUSE2F_FAIRY

        # 	dw_const CopycatsHouse2FSNESText,         TEXT_COPYCATSHOUSE2F_SNES

        # 	dw_const CopycatsHouse2FPCText,           TEXT_COPYCATSHOUSE2F_PC

        # 

        # LABEL: CopycatsHouse2FCopycatText
        # 	text_asm

        # 	CheckEvent EVENT_GOT_TM31

        # Jump to nz, .got_item
        self.A = TRUE
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        self.HL = .DoYouLikePokemonText
        # self.PrintText()
        self.B = POKE_DOLL
        # self.IsItemInBag()
        # Jump to z, .done
        self.HL = .TM31PreReceiveText
        # self.PrintText()
        # 	lb bc, TM_MIMIC, 1

        # self.GiveItem()
        # Jump to nc, .bag_full
        self.HL = .ReceivedTM31Text
        # self.PrintText()
        self.A = POKE_DOLL
        # 	ldh [hItemToRemoveID], a

        # 	farcall RemoveItemByID

        # 	SetEvent EVENT_GOT_TM31

        # Jump to .done
        # .bag_full

        self.HL = .TM31NoRoomText
        # self.PrintText()
        # Jump to .done
        # .got_item

        self.HL = .TM31Explanation2Text
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .DoYouLikePokemonText
        # 	text_far _CopycatsHouse2FCopycatDoYouLikePokemonText

        # 	text_end

        # 

        # LABEL: .TM31PreReceiveText
        # 	text_far _CopycatsHouse2FCopycatTM31PreReceiveText

        # 	text_end

        # 

        # LABEL: .ReceivedTM31Text
        # 	text_far _CopycatsHouse2FCopycatReceivedTM31Text

        # 	sound_get_item_1

        # LABEL: .TM31Explanation1Text
        # 	text_far _CopycatsHouse2FCopycatTM31Explanation1Text

        # 	text_waitbutton

        # 	text_end

        # 

        # LABEL: .TM31Explanation2Text
        # 	text_far _CopycatsHouse2FCopycatTM31Explanation2Text

        # 	text_end

        # 

        # LABEL: .TM31NoRoomText
        # 	text_far _CopycatsHouse2FCopycatTM31NoRoomText

        # 	text_waitbutton

        # 	text_end

        # 

        # LABEL: CopycatsHouse2FDoduoText
        # 	text_far _CopycatsHouse2FDoduoText

        # 	text_end

        # 

        # LABEL: CopycatsHouse2FRareDollText
        # 	text_far _CopycatsHouse2FRareDollText

        # 	text_end

        # 

        # LABEL: CopycatsHouse2FSNESText
        # 	text_far _CopycatsHouse2FSNESText

        # 	text_end

        # 

        # LABEL: CopycatsHouse2FPCText
        # 	text_asm

        self.A = [wSpritePlayerStateData1FacingDirection]
        # Compare A with SPRITE_FACING_UP
        self.HL = .CantSeeText
        # Jump to nz, .notUp
        self.HL = .MySecretsText
        # .notUp

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .MySecretsText
        # 	text_far _CopycatsHouse2FPCMySecretsText

        # 	text_end

        # 

        # LABEL: .CantSeeText
        # 	text_far _CopycatsHouse2FPCCantSeeText

        # 	text_end


