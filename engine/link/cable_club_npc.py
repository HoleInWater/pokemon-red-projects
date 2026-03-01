class Z80_engine_link_cable_club_npc:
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
        # LABEL: CableClubNPC:
        self.HL = CableClubNPCWelcomeText
        # self.PrintText()
        # 	CheckEvent EVENT_GOT_POKEDEX

        # Jump to nz, .receivedPokedex
        # ; if the player hasn't received the pokedex

        self.C = 60
        # self.DelayFrames()
        self.HL = CableClubNPCMakingPreparationsText
        # self.PrintText()
        # Jump to .didNotConnect
        # .receivedPokedex

        self.A = 0x1
        # 	ld [wMenuJoypadPollCount], a

        self.A = 90
        # 	ld [wLinkTimeoutCounter], a

        # .establishConnectionLoop

        # 	ldh a, [hSerialConnectionStatus]

        # Compare A with USING_INTERNAL_CLOCK
        # Jump to z, .establishedConnection
        # Compare A with USING_EXTERNAL_CLOCK
        # Jump to z, .establishedConnection
        self.A = CONNECTION_NOT_ESTABLISHED
        # 	ldh [hSerialConnectionStatus], a

        self.A = ESTABLISH_CONNECTION_WITH_EXTERNAL_CLOCK
        # 	ldh [rSB], a

        self.A = 0
        # 	ldh [hSerialReceiveData], a

        self.A = SC_START | SC_EXTERNAL
        # ; This vc_hook causes the Virtual Console to set [hSerialConnectionStatus] to

        # ; USING_INTERNAL_CLOCK, which allows the player to proceed past the link

        # ; receptionist's "Please wait." It assumes that hSerialConnectionStatus is at

        # ; its original address.

        # 	vc_hook Link_fake_connection_status

        # 	vc_assert hSerialConnectionStatus == $ffaa, \

        # 		"hSerialConnectionStatus is no longer located at 00:ffaa"

        # 	vc_assert USING_INTERNAL_CLOCK == $02, \

        # 		"USING_INTERNAL_CLOCK is no longer equal to $02."

        # 	ldh [rSC], a

        self.A = [wLinkTimeoutCounter]
        self.A = (self.A - 1) & 0xFF
        # 	ld [wLinkTimeoutCounter], a

        # Jump to z, .failedToEstablishConnection
        self.A = ESTABLISH_CONNECTION_WITH_INTERNAL_CLOCK
        # 	ldh [rSB], a

        self.A = SC_START | SC_INTERNAL
        # 	ldh [rSC], a

        # self.DelayFrame()
        # Jump to .establishConnectionLoop
        # .establishedConnection

        # self.Serial_SendZeroByte()
        # self.DelayFrame()
        # self.Serial_SendZeroByte()
        self.C = 50
        # self.DelayFrames()
        self.HL = CableClubNPCPleaseApplyHereHaveToSaveText
        # self.PrintText()
        self.A = 0
        # 	ld [wMenuJoypadPollCount], a

        # self.YesNoChoice()
        self.A = 0x1
        # 	ld [wMenuJoypadPollCount], a

        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .choseNo
        # 	vc_hook Wireless_TryQuickSave_block_input

        # 	callfar SaveGameData

        # self.WaitForSoundToFinish()
        self.A = SFX_SAVE
        # self.PlaySoundWaitForCurrent()
        self.HL = CableClubNPCPleaseWaitText
        # self.PrintText()
        self.HL = wUnknownSerialCounter
        self.A = 0x3
        # 	ld [hli], a

        self.A = 0
        # 	ld [hl], a

        # 	ldh [hSerialReceivedNewData], a

        # 	vc_hook Wireless_prompt

        # 	ld [wSerialExchangeNybbleSendData], a

        # self.Serial_SyncAndExchangeNybble()
        # 	vc_hook Wireless_net_recheck

        self.HL = wUnknownSerialCounter
        self.A = [hli]
        self.A = (self.A + 1) & 0xFF
        # Jump to nz, .connected
        self.A = [hl]
        self.A = (self.A + 1) & 0xFF
        # Jump to nz, .connected
        self.B = 10
        # .syncLoop

        # self.DelayFrame()
        # self.Serial_SendZeroByte()
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .syncLoop
        # self.CloseLinkConnection()
        self.HL = CableClubNPCLinkClosedBecauseOfInactivityText
        # self.PrintText()
        # Jump to .didNotConnect
        # .failedToEstablishConnection

        self.HL = CableClubNPCAreaReservedFor2FriendsLinkedByCableText
        # self.PrintText()
        # Jump to .didNotConnect
        # .choseNo

        # self.CloseLinkConnection()
        self.HL = CableClubNPCPleaseComeAgainText
        # self.PrintText()
        # .didNotConnect

        self.A = 0
        self.HL = wUnknownSerialCounter
        # 	ld [hli], a

        # 	ld [hl], a

        self.HL = wStatusFlags4
        # 	res BIT_LINK_CONNECTED, [hl]

        self.A = 0
        # 	ld [wMenuJoypadPollCount], a

        return
        # .connected

        self.A = 0
        # 	ld [hld], a

        # 	ld [hl], a

        # 	jpfar LinkMenu

        # 

        # LABEL: CableClubNPCAreaReservedFor2FriendsLinkedByCableText
        # 	text_far _CableClubNPCAreaReservedFor2FriendsLinkedByCableText

        # 	text_end

        # 

        # LABEL: CableClubNPCWelcomeText
        # 	text_far _CableClubNPCWelcomeText

        # 	text_end

        # 

        # LABEL: CableClubNPCPleaseApplyHereHaveToSaveText
        # 	text_far _CableClubNPCPleaseApplyHereHaveToSaveText

        # 	text_end

        # 

        # LABEL: CableClubNPCPleaseWaitText
        # 	text_far _CableClubNPCPleaseWaitText

        # 	text_pause

        # 	text_end

        # 

        # LABEL: CableClubNPCLinkClosedBecauseOfInactivityText
        # 	text_far _CableClubNPCLinkClosedBecauseOfInactivityText

        # 	text_end

        # 

        # LABEL: CableClubNPCPleaseComeAgainText
        # 	text_far _CableClubNPCPleaseComeAgainText

        # 	text_end

        # 

        # LABEL: CableClubNPCMakingPreparationsText
        # 	text_far _CableClubNPCMakingPreparationsText

        # 	text_end

        # 

        # LABEL: CloseLinkConnection
        # self.Delay3()
        self.A = CONNECTION_NOT_ESTABLISHED
        # 	ldh [hSerialConnectionStatus], a

        self.A = ESTABLISH_CONNECTION_WITH_EXTERNAL_CLOCK
        # 	ldh [rSB], a

        self.A = 0
        # 	ldh [hSerialReceiveData], a

        self.A = SC_START | SC_EXTERNAL
        # 	ldh [rSC], a

        return

