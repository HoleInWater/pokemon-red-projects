class Z80_scripts_BluesHouse:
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
        # LABEL: BluesHouse_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = BluesHouse_ScriptPointers
        self.A = [wBluesHouseCurScript]
        # Jump to CallFunctionInTable
        # 

        # LABEL: BluesHouse_ScriptPointers
        # 	def_script_pointers

        # 	dw_const BluesHouseDefaultScript, SCRIPT_BLUESHOUSE_DEFAULT

        # 	dw_const BluesHouseNoopScript,    SCRIPT_BLUESHOUSE_NOOP

        # 

        # LABEL: BluesHouseDefaultScript
        # 	SetEvent EVENT_ENTERED_BLUES_HOUSE

        self.A = SCRIPT_BLUESHOUSE_NOOP
        # 	ld [wBluesHouseCurScript], a

        return
        # 

        # LABEL: BluesHouseNoopScript
        return
        # 

        # LABEL: BluesHouse_TextPointers
        # 	def_text_pointers

        # 	dw_const BluesHouseDaisySittingText, TEXT_BLUESHOUSE_DAISY_SITTING

        # 	dw_const BluesHouseDaisyWalkingText, TEXT_BLUESHOUSE_DAISY_WALKING

        # 	dw_const BluesHouseTownMapText,      TEXT_BLUESHOUSE_TOWN_MAP

        # 

        # LABEL: BluesHouseDaisySittingText
        # 	text_asm

        # 	CheckEvent EVENT_GOT_TOWN_MAP

        # Jump to nz, .got_town_map
        # 	CheckEvent EVENT_GOT_POKEDEX

        # Jump to nz, .give_town_map
        self.HL = BluesHouseDaisyRivalAtLabText
        # self.PrintText()
        # Jump to .done
        # 

        # .give_town_map

        self.HL = BluesHouseDaisyOfferMapText
        # self.PrintText()
        # 	lb bc, TOWN_MAP, 1

        # self.GiveItem()
        # Jump to nc, .bag_full
        self.A = HS_TOWN_MAP
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.HL = GotMapText
        # self.PrintText()
        # 	SetEvent EVENT_GOT_TOWN_MAP

        # Jump to .done
        # 

        # .got_town_map

        self.HL = BluesHouseDaisyUseMapText
        # self.PrintText()
        # Jump to .done
        # 

        # .bag_full

        self.HL = BluesHouseDaisyBagFullText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: BluesHouseDaisyRivalAtLabText
        # 	text_far _BluesHouseDaisyRivalAtLabText

        # 	text_end

        # 

        # LABEL: BluesHouseDaisyOfferMapText
        # 	text_far _BluesHouseDaisyOfferMapText

        # 	text_end

        # 

        # LABEL: GotMapText
        # 	text_far _GotMapText

        # 	sound_get_key_item

        # 	text_end

        # 

        # LABEL: BluesHouseDaisyBagFullText
        # 	text_far _BluesHouseDaisyBagFullText

        # 	text_end

        # 

        # LABEL: BluesHouseDaisyUseMapText
        # 	text_far _BluesHouseDaisyUseMapText

        # 	text_end

        # 

        # LABEL: BluesHouseDaisyWalkingText
        # 	text_far _BluesHouseDaisyWalkingText

        # 	text_end

        # 

        # LABEL: BluesHouseTownMapText
        # 	text_far _BluesHouseTownMapText

        # 	text_end


