class Z80_home_serial:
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
        # LABEL: Serial:
        # Stack operation: push af
        # Stack operation: push bc
        # Stack operation: push de
        # Stack operation: push hl
        # 	ldh a, [hSerialConnectionStatus]

        self.A = (self.A + 1) & 0xFF
        # Jump to z, .connectionNotYetEstablished
        # 	ldh a, [rSB]

        # 	ldh [hSerialReceiveData], a

        # 	ldh a, [hSerialSendData]

        # 	ldh [rSB], a

        # 	ldh a, [hSerialConnectionStatus]

        # Compare A with USING_INTERNAL_CLOCK
        # Jump to z, .done
        # ; using external clock

        self.A = SC_START | SC_EXTERNAL
        # 	ldh [rSC], a

        # Jump to .done
        # .connectionNotYetEstablished

        # 	ldh a, [rSB]

        # 	ldh [hSerialReceiveData], a

        # 	ldh [hSerialConnectionStatus], a

        # Compare A with USING_INTERNAL_CLOCK
        # Jump to z, .usingInternalClock
        # ; using external clock

        self.A = 0
        # 	ldh [rSB], a

        self.A = 0x3
        # 	ldh [rDIV], a

        # .waitLoop

        # 	ldh a, [rDIV]

        # 	bit 7, a ; wait until rDIV has incremented from $3 to $80 or more

        # Jump to nz, .waitLoop
        self.A = SC_START | SC_EXTERNAL
        # 	ldh [rSC], a

        # Jump to .done
        # .usingInternalClock

        self.A = 0
        # 	ldh [rSB], a

        # .done

        self.A = 0x1
        # 	ldh [hSerialReceivedNewData], a

        self.A = SERIAL_NO_DATA_BYTE
        # 	ldh [hSerialSendData], a

        # Stack operation: pop hl
        # Stack operation: pop de
        # Stack operation: pop bc
        # Stack operation: pop af
        # 	reti

        # 

        # ; hl = send data

        # ; de = receive data

        # ; bc = length of data

        # LABEL: Serial_ExchangeBytes:
        self.A = 1
        # 	ldh [hSerialIgnoringInitialData], a

        # .loop

        self.A = [hl]
        # 	ldh [hSerialSendData], a

        # self.Serial_ExchangeByte()
        # Stack operation: push bc
        self.B = self.A
        self.HL = (self.HL + 1) & 0xFF
        self.A = 48
        # .waitLoop

        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .waitLoop
        # 	ldh a, [hSerialIgnoringInitialData]

        self.A = self.A & self.A
        self.A = self.B
        # Stack operation: pop bc
        # Jump to z, .storeReceivedByte
        self.HL = (self.HL - 1) & 0xFF
        # Compare A with SERIAL_PREAMBLE_BYTE
        # Jump to nz, .loop
        self.A = 0
        # 	ldh [hSerialIgnoringInitialData], a

        # Jump to .loop
        # .storeReceivedByte

        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.BC = (self.BC - 1) & 0xFF
        self.A = self.B
        self.A = self.A | self.C
        # Jump to nz, .loop
        return
        # 

        # LABEL: Serial_ExchangeByte:
        self.A = 0
        # 	ldh [hSerialReceivedNewData], a

        # 	ldh a, [hSerialConnectionStatus]

        # Compare A with USING_INTERNAL_CLOCK
        # Jump to nz, .loop
        self.A = SC_START | SC_INTERNAL
        # 	ldh [rSC], a

        # .loop

        # 	ldh a, [hSerialReceivedNewData]

        self.A = self.A & self.A
        # Jump to nz, .ok
        # 	ldh a, [hSerialConnectionStatus]

        # Compare A with USING_EXTERNAL_CLOCK
        # Jump to nz, .doNotIncrementUnknownCounter
        # self.IsUnknownCounterZero()
        # Jump to z, .doNotIncrementUnknownCounter
        # self.WaitLoop_15Iterations()
        # Stack operation: push hl
        self.HL = wUnknownSerialCounter + 1
        # 	inc [hl]

        # Jump to nz, .noCarry
        self.HL = (self.HL - 1) & 0xFF
        # 	inc [hl]

        # .noCarry

        # Stack operation: pop hl
        # self.IsUnknownCounterZero()
        # Jump to nz, .loop
        # Jump to SetUnknownCounterToFFFF
        # .doNotIncrementUnknownCounter

        # 	ldh a, [rIE]

        self.A = self.A & IE_SERIAL | IE_TIMER | IE_STAT | IE_VBLANK
        # Compare A with IE_SERIAL
        # Jump to nz, .loop
        self.A = [wUnknownSerialCounter2]
        self.A = (self.A - 1) & 0xFF
        # 	ld [wUnknownSerialCounter2], a

        # Jump to nz, .loop
        self.A = [wUnknownSerialCounter2 + 1]
        self.A = (self.A - 1) & 0xFF
        # 	ld [wUnknownSerialCounter2 + 1], a

        # Jump to nz, .loop
        # 	ldh a, [hSerialConnectionStatus]

        # Compare A with USING_EXTERNAL_CLOCK
        # Jump to z, .ok
        self.A = 255
        # .waitLoop

        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .waitLoop
        # .ok

        self.A = 0
        # 	ldh [hSerialReceivedNewData], a

        # 	ldh a, [rIE]

        self.A = self.A & IE_SERIAL | IE_TIMER | IE_STAT | IE_VBLANK
        self.A = (self.A - IE_SERIAL) & 0xFF
        # Jump to nz, .skipReloadingUnknownCounter2
        # 	ld [wUnknownSerialCounter2], a

        self.A = 0x50
        # 	ld [wUnknownSerialCounter2 + 1], a

        # .skipReloadingUnknownCounter2

        # 	ldh a, [hSerialReceiveData]

        # Compare A with SERIAL_NO_DATA_BYTE
        # 	ret nz

        # self.IsUnknownCounterZero()
        # Jump to z, .done
        # Stack operation: push hl
        self.HL = wUnknownSerialCounter + 1
        self.A = [hl]
        self.A = (self.A - 1) & 0xFF
        # 	ld [hld], a

        self.A = (self.A + 1) & 0xFF
        # Jump to nz, .noBorrow
        # 	dec [hl]

        # .noBorrow

        # Stack operation: pop hl
        # self.IsUnknownCounterZero()
        # Jump to z, SetUnknownCounterToFFFF
        # .done

        # 	ldh a, [rIE]

        self.A = self.A & IE_SERIAL | IE_TIMER | IE_STAT | IE_VBLANK
        # Compare A with IE_SERIAL
        self.A = SERIAL_NO_DATA_BYTE
        # 	ret z

        self.A = [hl]
        # 	ldh [hSerialSendData], a

        # self.DelayFrame()
        # Jump to Serial_ExchangeByte
        # 

        # LABEL: WaitLoop_15Iterations:
        self.A = 15
        # .waitLoop

        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .waitLoop
        return
        # 

        # LABEL: IsUnknownCounterZero:
        # Stack operation: push hl
        self.HL = wUnknownSerialCounter
        self.A = [hli]
        self.A = self.A | [HL]
        # Stack operation: pop hl
        return
        # 

        # ; a is always 0 when this is called

        # LABEL: SetUnknownCounterToFFFF:
        self.A = (self.A - 1) & 0xFF
        # 	ld [wUnknownSerialCounter], a

        # 	ld [wUnknownSerialCounter + 1], a

        return
        # 

        # ; This is used to exchange the button press and selected menu item on the link menu.

        # ; The data is sent thrice and read twice to increase reliability.

        # LABEL: Serial_ExchangeLinkMenuSelection:
        self.HL = wLinkMenuSelectionSendBuffer
        self.DE = wLinkMenuSelectionReceiveBuffer
        self.C = 2  #  number of bytes to save
        self.A = 1
        # 	ldh [hSerialIgnoringInitialData], a

        # .loop

        # self.DelayFrame()
        self.A = [hl]
        # 	ldh [hSerialSendData], a

        # self.Serial_ExchangeByte()
        self.B = self.A
        self.HL = (self.HL + 1) & 0xFF
        # 	ldh a, [hSerialIgnoringInitialData]

        self.A = self.A & self.A
        self.A = 0
        # 	ldh [hSerialIgnoringInitialData], a

        # Jump to nz, .loop
        self.A = self.B
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: Serial_PrintWaitingTextAndSyncAndExchangeNybble:
        # self.SaveScreenTilesToBuffer1()
        # 	callfar PrintWaitingText

        # self.Serial_SyncAndExchangeNybble()
        # Jump to LoadScreenTilesFromBuffer1
        # 

        # LABEL: Serial_SyncAndExchangeNybble:
        # 	vc_hook Wireless_WaitLinkTransfer

        self.A = 0xff
        # 	ld [wSerialExchangeNybbleReceiveData], a

        # .loop1

        # self.Serial_ExchangeNybble()
        # self.DelayFrame()
        # self.IsUnknownCounterZero()
        # Jump to z, .next1
        # Stack operation: push hl
        self.HL = wUnknownSerialCounter + 1
        # 	dec [hl]

        # Jump to nz, .next2
        self.HL = (self.HL - 1) & 0xFF
        # 	dec [hl]

        # Jump to nz, .next2
        # Stack operation: pop hl
        self.A = 0
        # Jump to SetUnknownCounterToFFFF
        # .next2

        # Stack operation: pop hl
        # .next1

        self.A = [wSerialExchangeNybbleReceiveData]
        self.A = (self.A + 1) & 0xFF
        # Jump to z, .loop1
        # 	vc_patch Wireless_net_delay_3

        # IF DEF(_RED_VC) || DEF(_BLUE_VC)

        self.B = 26
        # ELSE

        self.B = 10
        # ENDC

        # 	vc_patch_end

        # .loop2

        # self.DelayFrame()
        # self.Serial_ExchangeNybble()
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop2
        # 	vc_patch Wireless_net_delay_4

        # IF DEF(_RED_VC) || DEF(_BLUE_VC)

        self.B = 26
        # ELSE

        self.B = 10
        # ENDC

        # 	vc_patch_end

        # .loop3

        # self.DelayFrame()
        # self.Serial_SendZeroByte()
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop3
        self.A = [wSerialExchangeNybbleReceiveData]
        # 	ld [wSerialSyncAndExchangeNybbleReceiveData], a

        # 	vc_hook Wireless_WaitLinkTransfer_ret

        return
        # 

        # LABEL: Serial_ExchangeNybble:
        # self..doExchange()
        self.A = [wSerialExchangeNybbleSendData]
        # 	add $60

        # 	ldh [hSerialSendData], a

        # 	ldh a, [hSerialConnectionStatus]

        # Compare A with USING_INTERNAL_CLOCK
        # Jump to nz, .doExchange
        self.A = SC_START | SC_INTERNAL
        # 	ldh [rSC], a

        # .doExchange

        # 	ldh a, [hSerialReceiveData]

        # 	ld [wSerialExchangeNybbleTempReceiveData], a

        self.A = self.A & $F0
        # Compare A with $60
        # 	ret nz

        self.A = 0
        # 	ldh [hSerialReceiveData], a

        self.A = [wSerialExchangeNybbleTempReceiveData]
        self.A = self.A & $F
        # 	ld [wSerialExchangeNybbleReceiveData], a

        return
        # 

        # LABEL: Serial_SendZeroByte:
        self.A = 0
        # 	ldh [hSerialSendData], a

        # 	ldh a, [hSerialConnectionStatus]

        # Compare A with USING_INTERNAL_CLOCK
        # 	ret nz

        self.A = SC_START | SC_INTERNAL
        # 	ldh [rSC], a

        return
        # 

        # LABEL: Serial_TryEstablishingExternallyClockedConnection:
        self.A = ESTABLISH_CONNECTION_WITH_EXTERNAL_CLOCK
        # 	ldh [rSB], a

        self.A = 0
        # 	ldh [hSerialReceiveData], a

        self.A = SC_START | SC_EXTERNAL
        # 	ldh [rSC], a

        return

