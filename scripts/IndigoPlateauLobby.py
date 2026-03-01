class Z80_scripts_IndigoPlateauLobby:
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
        # LABEL: IndigoPlateauLobby_Script
        # self.Serial_TryEstablishingExternallyClockedConnection()
        # self.EnableAutoTextBoxDrawing()
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_2, [hl]

        # 	res BIT_CUR_MAP_LOADED_2, [hl]

        # 	ret z

        # 	ResetEvent EVENT_VICTORY_ROAD_1_BOULDER_ON_SWITCH

        # 	; Reset Elite Four events if the player started challenging them before

        self.HL = wElite4Flags
        # 	bit BIT_STARTED_ELITE_4, [hl]

        # 	res BIT_STARTED_ELITE_4, [hl]

        # 	ret z

        # 	ResetEventRange INDIGO_PLATEAU_EVENTS_START, EVENT_LANCES_ROOM_LOCK_DOOR

        return
        # 

        # LABEL: IndigoPlateauLobby_TextPointers
        # 	def_text_pointers

        # 	dw_const IndigoPlateauLobbyNurseText,            TEXT_INDIGOPLATEAULOBBY_NURSE

        # 	dw_const IndigoPlateauLobbyGymGuideText,         TEXT_INDIGOPLATEAULOBBY_GYM_GUIDE

        # 	dw_const IndigoPlateauLobbyCooltrainerFText,     TEXT_INDIGOPLATEAULOBBY_COOLTRAINER_F

        # 	dw_const IndigoPlateauLobbyClerkText,            TEXT_INDIGOPLATEAULOBBY_CLERK

        # 	dw_const IndigoPlateauLobbyLinkReceptionistText, TEXT_INDIGOPLATEAULOBBY_LINK_RECEPTIONIST

        # 

        # LABEL: IndigoPlateauLobbyNurseText
        # 	script_pokecenter_nurse

        # 

        # LABEL: IndigoPlateauLobbyGymGuideText
        # 	text_far _IndigoPlateauLobbyGymGuideText

        # 	text_end

        # 

        # LABEL: IndigoPlateauLobbyCooltrainerFText
        # 	text_far _IndigoPlateauLobbyCooltrainerFText

        # 	text_end

        # 

        # LABEL: IndigoPlateauLobbyLinkReceptionistText
        # 	script_cable_club_receptionist


