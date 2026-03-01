class Z80_engine_menus_save:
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
        # LABEL: TryLoadSaveFile
        # self.ClearScreen()
        # self.LoadFontTilePatterns()
        # self.LoadTextBoxTilePatterns()
        # self.LoadMainData()
        # Jump to c, .badsum
        # self.LoadCurrentBoxData()
        # Jump to c, .badsum
        # self.LoadPartyAndDexData()
        # Jump to c, .badsum
        self.A = 0x2  #  good checksum
        # Jump to .done
        # .badsum

        self.HL = wStatusFlags5
        # Stack operation: push hl
        # 	set BIT_NO_TEXT_DELAY, [hl]

        self.HL = FileDataDestroyedText
        # self.PrintText()
        self.C = 100
        # self.DelayFrames()
        # Stack operation: pop hl
        # 	res BIT_NO_TEXT_DELAY, [hl]

        self.A = 0x1  #  bad checksum
        # .done

        # 	ld [wSaveFileStatus], a

        return
        # 

        # LABEL: FileDataDestroyedText
        # 	text_far _FileDataDestroyedText

        # 	text_end

        # 

        # LABEL: LoadMainData
        self.A = RAMG_SRAM_ENABLE
        # 	ld [rRAMG], a

        self.A = BMODE_ADVANCED
        # 	ld [rBMODE], a

        # 	ASSERT BANK("Save Data") == BMODE_ADVANCED

        # 	ld [rRAMB], a

        # ; This vc_hook does not have to be in any particular location.

        # ; It is defined here because it refers to the same labels as the two lines below.

        # 	vc_hook Unknown_save_limit

        self.HL = sGameData
        self.BC = sGameDataEnd - sGameData
        # self.CalcCheckSum()
        self.C = self.A
        self.A = [sMainDataCheckSum]
        # Compare A with c
        # Jump to z, .checkSumMatched
        # 

        # ; If the computed checksum didn't match the saved on, try again.

        self.HL = sGameData
        self.BC = sGameDataEnd - sGameData
        # self.CalcCheckSum()
        self.C = self.A
        self.A = [sMainDataCheckSum]
        # Compare A with c
        # Jump to nz, CheckSumFailed
        # 

        # .checkSumMatched

        self.HL = sPlayerName
        self.DE = wPlayerName
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        self.HL = sMainData
        self.DE = wMainDataStart
        self.BC = wMainDataEnd - wMainDataStart
        # self.CopyData()
        self.HL = wCurMapTileset
        # 	set BIT_NO_PREVIOUS_MAP, [hl]

        self.HL = sSpriteData
        self.DE = wSpriteDataStart
        self.BC = wSpriteDataEnd - wSpriteDataStart
        # self.CopyData()
        self.A = [sTileAnimations]
        # 	ldh [hTileAnimations], a

        # 

        # ; this part is redundant, LoadCurrentBoxData is always called next

        self.HL = sCurBoxData
        self.DE = wBoxDataStart
        self.BC = wBoxDataEnd - wBoxDataStart
        # self.CopyData()
        # 

        self.A = self.A & self.A
        # Jump to GoodCheckSum
        # 

        # LABEL: LoadCurrentBoxData
        self.A = RAMG_SRAM_ENABLE
        # 	ld [rRAMG], a

        self.A = BMODE_ADVANCED
        # 	ld [rBMODE], a

        # 	ASSERT BANK("Save Data") == BMODE_ADVANCED

        # 	ld [rRAMB], a

        self.HL = sGameData
        self.BC = sGameDataEnd - sGameData
        # self.CalcCheckSum()
        self.C = self.A
        self.A = [sMainDataCheckSum]
        # Compare A with c
        # Jump to nz, CheckSumFailed
        self.HL = sCurBoxData
        self.DE = wBoxDataStart
        self.BC = wBoxDataEnd - wBoxDataStart
        # self.CopyData()
        self.A = self.A & self.A
        # Jump to GoodCheckSum
        # 

        # LABEL: LoadPartyAndDexData
        self.A = RAMG_SRAM_ENABLE
        # 	ld [rRAMG], a

        self.A = BMODE_ADVANCED
        # 	ld [rBMODE], a

        # 	ASSERT BANK("Save Data") == BMODE_ADVANCED

        # 	ld [rRAMB], a

        self.HL = sGameData
        self.BC = sGameDataEnd - sGameData
        # self.CalcCheckSum()
        self.C = self.A
        self.A = [sMainDataCheckSum]
        # Compare A with c
        # Jump to nz, CheckSumFailed
        self.HL = sPartyData
        self.DE = wPartyDataStart
        self.BC = wPartyDataEnd - wPartyDataStart
        # self.CopyData()
        self.HL = sMainData
        self.DE = wPokedexOwned
        self.BC = wPokedexSeenEnd - wPokedexOwned
        # self.CopyData()
        self.A = self.A & self.A
        # Jump to GoodCheckSum
        # 

        # LABEL: CheckSumFailed
        # 	scf

        # 	; fallthrough

        # 

        # LABEL: GoodCheckSum
        self.A = BMODE_SIMPLE  #  preserve flags
        # 	ld [rBMODE], a

        # 	ASSERT RAMG_SRAM_DISABLE == BMODE_SIMPLE

        # 	ld [rRAMG], a

        return
        # 

        # LABEL: TryLoadSaveFileIgnoreChecksum
        # ; don't update wSaveFileStatus upon success or failure

        # ; don't display warning in case of failed checksum

        # self.LoadMainData()
        # self.LoadCurrentBoxData()
        # Jump to LoadPartyAndDexData
        # 

        # LABEL: SaveMenu
        # 	farcall PrintSaveScreenText

        self.HL = WouldYouLikeToSaveText
        # self.SaveTheGame_YesOrNo()
        self.A = self.A & self.A  # |0 = Yes|1 = No|
        # 	ret nz

        self.A = [wSaveFileStatus]
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .save
        # self.CheckPreviousSaveFile()
        # Jump to z, .save
        self.HL = OlderFileWillBeErasedText
        # self.SaveTheGame_YesOrNo()
        self.A = self.A & self.A
        # 	ret nz

        # .save

        # self.SaveGameData()
        # 	hlcoord 1, 13

        # 	lb bc, 4, 18

        # self.ClearScreenArea()
        # 	hlcoord 1, 14

        self.DE = NowSavingString
        # self.PlaceString()
        self.C = 120
        # self.DelayFrames()
        self.HL = GameSavedText
        # self.PrintText()
        self.A = SFX_SAVE
        # self.PlaySoundWaitForCurrent()
        # self.WaitForSoundToFinish()
        self.C = 30
        # Jump to DelayFrames
        # 

        # LABEL: NowSavingString
        # 	db "Now saving...@"

        # 

        # LABEL: SaveTheGame_YesOrNo
        # self.PrintText()
        # 	hlcoord 0, 7

        # 	lb bc, 8, 1

        self.A = TWO_OPTION_MENU
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        self.A = [wCurrentMenuItem]
        return
        # 

        # LABEL: WouldYouLikeToSaveText
        # 	text_far _WouldYouLikeToSaveText

        # 	text_end

        # 

        # LABEL: GameSavedText
        # 	text_far _GameSavedText

        # 	text_end

        # 

        # LABEL: OlderFileWillBeErasedText
        # 	text_far _OlderFileWillBeErasedText

        # 	text_end

        # 

        # LABEL: SaveMainData
        self.A = RAMG_SRAM_ENABLE
        # 	ld [rRAMG], a

        self.A = BMODE_ADVANCED
        # 	ld [rBMODE], a

        # 	ASSERT BANK("Save Data") == BMODE_ADVANCED

        # 	ld [rRAMB], a

        # 

        self.HL = wPlayerName
        self.DE = sPlayerName
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        self.HL = wMainDataStart
        self.DE = sMainData
        self.BC = wMainDataEnd - wMainDataStart
        # self.CopyData()
        self.HL = wSpriteDataStart
        self.DE = sSpriteData
        self.BC = wSpriteDataEnd - wSpriteDataStart
        # self.CopyData()
        self.HL = wBoxDataStart
        # 

        # ; this part is redundant, SaveCurrentBoxData is always called next

        self.DE = sCurBoxData
        self.BC = wBoxDataEnd - wBoxDataStart
        # self.CopyData()
        # 	ldh a, [hTileAnimations]

        # 	ld [sTileAnimations], a

        # 

        self.HL = sGameData
        self.BC = sGameDataEnd - sGameData
        # self.CalcCheckSum()
        # 	ld [sMainDataCheckSum], a

        self.A = 0
        # 	ld [rBMODE], a

        # 	ld [rRAMG], a

        return
        # 

        # LABEL: SaveCurrentBoxData
        self.A = RAMG_SRAM_ENABLE
        # 	ld [rRAMG], a

        self.A = BMODE_ADVANCED
        # 	ld [rBMODE], a

        # 	ASSERT BANK("Save Data") == BMODE_ADVANCED

        # 	ld [rRAMB], a

        self.HL = wBoxDataStart
        self.DE = sCurBoxData
        self.BC = wBoxDataEnd - wBoxDataStart
        # self.CopyData()
        self.HL = sGameData
        self.BC = sGameDataEnd - sGameData
        # self.CalcCheckSum()
        # 	ld [sMainDataCheckSum], a

        self.A = 0
        # 	ld [rBMODE], a

        # 	ld [rRAMG], a

        return
        # 

        # LABEL: SavePartyAndDexData
        self.A = RAMG_SRAM_ENABLE
        # 	ld [rRAMG], a

        self.A = BMODE_ADVANCED
        # 	ld [rBMODE], a

        # 	ASSERT BANK("Save Data") == BMODE_ADVANCED

        # 	ld [rRAMB], a

        self.HL = wPartyDataStart
        self.DE = sPartyData
        self.BC = wPartyDataEnd - wPartyDataStart
        # self.CopyData()
        self.HL = wPokedexOwned  #  pokédex only
        self.DE = sMainData
        self.BC = wPokedexSeenEnd - wPokedexOwned
        # self.CopyData()
        self.HL = sGameData
        self.BC = sGameDataEnd - sGameData
        # self.CalcCheckSum()
        # 	ld [sMainDataCheckSum], a

        self.A = 0
        # 	ld [rBMODE], a

        # 	ld [rRAMG], a

        return
        # 

        # LABEL: SaveGameData:
        self.A = 0x2
        # 	ld [wSaveFileStatus], a

        # self.SaveMainData()
        # self.SaveCurrentBoxData()
        # Jump to SavePartyAndDexData
        # 

        # LABEL: CalcCheckSum
        # ;Check Sum (result[1 byte] is complemented)

        self.D = 0
        # .loop

        self.A = [hli]
        # 	add d

        self.D = self.A
        self.BC = (self.BC - 1) & 0xFF
        self.A = self.B
        self.A = self.A | self.C
        # Jump to nz, .loop
        self.A = self.D
        # 	cpl

        return
        # 

        # LABEL: CalcIndividualBoxCheckSums
        self.HL = sBox1  #  sBox7
        self.DE = sBank2IndividualBoxChecksums  #  sBank3IndividualBoxChecksums
        self.B = NUM_BOXES / 2
        # .loop

        # Stack operation: push bc
        # Stack operation: push de
        self.BC = wBoxDataEnd - wBoxDataStart
        # self.CalcCheckSum()
        # Stack operation: pop de
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # Stack operation: pop bc
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: GetBoxSRAMLocation
        # ; in: a = box num

        # ; out: b = box SRAM bank, hl = pointer to start of box

        self.HL = BoxSRAMPointerTable
        self.A = [wCurrentBoxNum]
        self.A = self.A & BOX_NUM_MASK
        # Compare A with NUM_BOXES / 2
        self.B = 2
        # Jump to c, .next
        self.B = (self.B + 1) & 0xFF
        self.A = (self.A - NUM_BOXES / 2) & 0xFF
        # .next

        self.E = self.A
        self.D = 0
        self.HL = (self.HL + DE) & 0xFF
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        return
        # 

        # LABEL: BoxSRAMPointerTable
        # 	dw sBox1 ; sBox7

        # 	dw sBox2 ; sBox8

        # 	dw sBox3 ; sBox9

        # 	dw sBox4 ; sBox10

        # 	dw sBox5 ; sBox11

        # 	dw sBox6 ; sBox12

        # 

        # LABEL: ChangeBox:
        self.HL = WhenYouChangeBoxText
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # 	ret nz ; return if No was chosen

        self.HL = wCurrentBoxNum
        # 	bit BIT_HAS_CHANGED_BOXES, [hl] ; is it the first time player is changing the box?

        # self.z, EmptyAllSRAMBoxes()  #  if so, empty all boxes in SRAM
        # self.DisplayChangeBoxMenu()
        # self.UpdateSprites()
        self.HL = hUILayoutFlags
        # 	set BIT_DOUBLE_SPACED_MENU, [hl]

        # self.HandleMenuInput()
        self.HL = hUILayoutFlags
        # 	res BIT_DOUBLE_SPACED_MENU, [hl]

        # 	bit B_PAD_B, a

        # 	ret nz

        # self.GetBoxSRAMLocation()
        self.E = self.L
        self.D = self.H
        self.HL = wBoxDataStart
        # self.CopyBoxToOrFromSRAM()  #  copy old box from WRAM to SRAM
        self.A = [wCurrentMenuItem]
        # 	set BIT_HAS_CHANGED_BOXES, a

        # 	ld [wCurrentBoxNum], a

        # self.GetBoxSRAMLocation()
        self.DE = wBoxDataStart
        # self.CopyBoxToOrFromSRAM()  #  copy new box from SRAM to WRAM
        self.HL = wCurMapTextPtr
        self.DE = wChangeBoxSavedMapTextPointer
        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hl]
        # 	ld [de], a

        # self.RestoreMapTextPointer()
        # self.SaveGameData()
        self.HL = wChangeBoxSavedMapTextPointer
        # self.SetMapTextPointer()
        self.A = SFX_SAVE
        # self.PlaySoundWaitForCurrent()
        # self.WaitForSoundToFinish()
        return
        # 

        # LABEL: WhenYouChangeBoxText
        # 	text_far _WhenYouChangeBoxText

        # 	text_end

        # 

        # LABEL: CopyBoxToOrFromSRAM
        # ; copy an entire box from hl to de with b as the SRAM bank

        # Stack operation: push hl
        self.A = RAMG_SRAM_ENABLE
        # 	ld [rRAMG], a

        self.A = BMODE_ADVANCED
        # 	ld [rBMODE], a

        self.A = self.B
        # 	ld [rRAMB], a

        self.BC = wBoxDataEnd - wBoxDataStart
        # self.CopyData()
        # Stack operation: pop hl
        # 

        # ; mark the source box as an empty box

        self.A = 0
        # 	ld [hli], a

        self.A = (self.A - 1) & 0xFF
        # 	ld [hl], a

        # 

        self.HL = sBox1  #  sBox7
        self.BC = sBank2AllBoxesChecksum - sBox1
        # self.CalcCheckSum()
        # 	ld [sBank2AllBoxesChecksum], a ; sBank3AllBoxesChecksum

        # self.CalcIndividualBoxCheckSums()
        self.A = 0
        # 	ld [rBMODE], a

        # 	ld [rRAMG], a

        return
        # 

        # LABEL: DisplayChangeBoxMenu
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        self.A = PAD_A | PAD_B
        # 	ld [wMenuWatchedKeys], a

        self.A = 11
        # 	ld [wMaxMenuItem], a

        self.A = 1
        # 	ld [wTopMenuItemY], a

        self.A = 12
        # 	ld [wTopMenuItemX], a

        self.A = 0
        # 	ld [wMenuWatchMovingOutOfBounds], a

        self.A = [wCurrentBoxNum]
        self.A = self.A & BOX_NUM_MASK
        # 	ld [wCurrentMenuItem], a

        # 	ld [wLastMenuItem], a

        # 	hlcoord 0, 0

        self.B = 2
        self.C = 9
        # self.TextBoxBorder()
        self.HL = ChooseABoxText
        # self.PrintText()
        # 	hlcoord 11, 0

        self.B = 12
        self.C = 7
        # self.TextBoxBorder()
        self.HL = hUILayoutFlags
        # 	set BIT_SINGLE_SPACED_LINES, [hl]

        self.DE = BoxNames
        # 	hlcoord 13, 1

        # self.PlaceString()
        self.HL = hUILayoutFlags
        # 	res BIT_SINGLE_SPACED_LINES, [hl]

        self.A = [wCurrentBoxNum]
        self.A = self.A & BOX_NUM_MASK
        # Compare A with 9
        # Jump to c, .singleDigitBoxNum
        self.A = (self.A - 9) & 0xFF
        # 	hlcoord 8, 2

        # 	ld [hl], "1"

        # 	add "0"

        # Jump to .next
        # .singleDigitBoxNum

        # 	add "1"

        # .next

        # 	ldcoord_a 9, 2

        # 	hlcoord 1, 2

        self.DE = BoxNoText
        # self.PlaceString()
        # self.GetMonCountsForAllBoxes()
        # 	hlcoord 18, 1

        self.DE = wBoxMonCounts
        self.BC = 0xSCREEN_WIDT
        self.A = NUM_BOXES
        # .loop

        # Stack operation: push af
        self.A = [de]
        self.A = self.A & self.A  #  is the box empty?
        # Jump to z, .skipPlacingPokeball
        # 	ld [hl], $78 ; place pokeball tile next to box name if box not empty

        # .skipPlacingPokeball

        self.HL = (self.HL + BC) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        # Stack operation: pop af
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .loop
        self.A = 1
        # 	ldh [hAutoBGTransferEnabled], a

        return
        # 

        # LABEL: ChooseABoxText
        # 	text_far _ChooseABoxText

        # 	text_end

        # 

        # LABEL: BoxNames
        # 	db   "BOX 1"

        # 	next "BOX 2"

        # 	next "BOX 3"

        # 	next "BOX 4"

        # 	next "BOX 5"

        # 	next "BOX 6"

        # 	next "BOX 7"

        # 	next "BOX 8"

        # 	next "BOX 9"

        # 	next "BOX10"

        # 	next "BOX11"

        # 	next "BOX12@"

        # 

        # LABEL: BoxNoText
        # 	db "BOX No.@"

        # 

        # LABEL: EmptyAllSRAMBoxes
        # ; marks all boxes in SRAM as empty (initialisation for the first time the

        # ; player changes the box)

        self.A = RAMG_SRAM_ENABLE
        # 	ld [rRAMG], a

        self.A = BMODE_ADVANCED
        # 	ld [rBMODE], a

        self.A = BANK("Saved Boxes 1")
        # 	ld [rRAMB], a

        # self.EmptySRAMBoxesInBank()
        self.A = BANK("Saved Boxes 2")
        # 	ld [rRAMB], a

        # self.EmptySRAMBoxesInBank()
        self.A = 0
        # 	ld [rBMODE], a

        # 	ld [rRAMG], a

        return
        # 

        # LABEL: EmptySRAMBoxesInBank
        # ; marks every box in the current SRAM bank as empty

        self.HL = sBox1  #  sBox7
        # self.EmptySRAMBox()
        self.HL = sBox2  #  sBox8
        # self.EmptySRAMBox()
        self.HL = sBox3  #  sBox9
        # self.EmptySRAMBox()
        self.HL = sBox4  #  sBox10
        # self.EmptySRAMBox()
        self.HL = sBox5  #  sBox11
        # self.EmptySRAMBox()
        self.HL = sBox6  #  sBox12
        # self.EmptySRAMBox()
        self.HL = sBox1  #  sBox7
        self.BC = sBank2AllBoxesChecksum - sBox1
        # self.CalcCheckSum()
        # 	ld [sBank2AllBoxesChecksum], a ; sBank3AllBoxesChecksum

        # self.CalcIndividualBoxCheckSums()
        return
        # 

        # LABEL: EmptySRAMBox
        self.A = 0
        # 	ld [hli], a

        self.A = (self.A - 1) & 0xFF
        # 	ld [hl], a

        return
        # 

        # LABEL: GetMonCountsForAllBoxes
        self.HL = wBoxMonCounts
        # Stack operation: push hl
        self.A = RAMG_SRAM_ENABLE
        # 	ld [rRAMG], a

        self.A = BMODE_ADVANCED
        # 	ld [rBMODE], a

        self.A = BANK("Saved Boxes 1")
        # 	ld [rRAMB], a

        # self.GetMonCountsForBoxesInBank()
        self.A = BANK("Saved Boxes 2")
        # 	ld [rRAMB], a

        # self.GetMonCountsForBoxesInBank()
        self.A = 0
        # 	ld [rBMODE], a

        # 	ld [rRAMG], a

        # Stack operation: pop hl
        # 

        # ; copy the count for the current box from WRAM

        self.A = [wCurrentBoxNum]
        self.A = self.A & BOX_NUM_MASK
        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [wBoxCount]
        # 	ld [hl], a

        # 

        return
        # 

        # LABEL: GetMonCountsForBoxesInBank
        self.A = [sBox1]  #  sBox7
        # 	ld [hli], a

        self.A = [sBox2]  #  sBox8
        # 	ld [hli], a

        self.A = [sBox3]  #  sBox9
        # 	ld [hli], a

        self.A = [sBox4]  #  sBox10
        # 	ld [hli], a

        self.A = [sBox5]  #  sBox11
        # 	ld [hli], a

        self.A = [sBox6]  #  sBox12
        # 	ld [hli], a

        return
        # 

        # ; check if we're trying to save over a different playthrough

        # ; return result in zero flag

        # ; z set: a valid save file was found, and saved PlayerID is different from wPlayerID

        # LABEL: CheckPreviousSaveFile
        self.A = RAMG_SRAM_ENABLE
        # 	ld [rRAMG], a

        self.A = BMODE_ADVANCED
        # 	ld [rBMODE], a

        # 	ASSERT BANK("Save Data") == BMODE_ADVANCED

        # 	ld [rRAMB], a

        self.A = [sPlayerName]
        self.A = self.A & self.A
        # Jump to z, .next
        self.HL = sGameData
        self.BC = sGameDataEnd - sGameData
        # self.CalcCheckSum()
        self.C = self.A
        self.A = [sMainDataCheckSum]
        # Compare A with c
        # Jump to nz, .next  #  return z set if save data is corrupted
        self.HL = sMainData + (wPlayerID - wMainDataStart)  #  player ID
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        self.A = [wPlayerID]
        # Compare A with l
        # Jump to nz, .next
        self.A = [wPlayerID + 1]
        # Compare A with h
        # .next

        self.A = BMODE_SIMPLE
        # 	ld [rBMODE], a

        # 	ASSERT RAMG_SRAM_DISABLE == BMODE_SIMPLE

        # 	ld [rRAMG], a

        return
        # 

        # LABEL: SaveHallOfFameTeams
        self.A = [wNumHoFTeams]
        self.A = (self.A - 1) & 0xFF
        # Compare A with HOF_TEAM_CAPACITY
        # Jump to nc, .shiftHOFTeams
        self.HL = sHallOfFame
        self.BC = HOF_TEAM
        # self.AddNTimes()
        self.E = self.L
        self.D = self.H
        self.HL = wHallOfFame
        self.BC = HOF_TEAM
        # Jump to HallOfFame_Copy
        # 

        # .shiftHOFTeams

        # ; if the space designated for HOF teams is full, then shift all HOF teams to the next slot, making space for the new HOF team

        # ; this deletes the last HOF team though

        self.HL = sHallOfFame + HOF_TEAM
        self.DE = sHallOfFame
        self.BC = HOF_TEAM * (HOF_TEAM_CAPACITY - 1)
        # self.HallOfFame_Copy()
        self.HL = wHallOfFame
        self.DE = sHallOfFame + HOF_TEAM * (HOF_TEAM_CAPACITY - 1)
        self.BC = HOF_TEAM
        # Jump to HallOfFame_Copy
        # 

        # LABEL: LoadHallOfFameTeams
        self.HL = sHallOfFame
        self.BC = HOF_TEAM
        self.A = [wHoFTeamIndex]
        # self.AddNTimes()
        self.DE = wHallOfFame
        self.BC = HOF_TEAM
        # 	; fallthrough

        # 

        # LABEL: HallOfFame_Copy
        self.A = RAMG_SRAM_ENABLE
        # 	ld [rRAMG], a

        self.A = BMODE_ADVANCED
        # 	ld [rBMODE], a

        self.A = 0
        # 	ld [rRAMB], a

        # self.CopyData()
        self.A = 0
        # 	ld [rBMODE], a

        # 	ld [rRAMG], a

        return
        # 

        # ; Fill SRAM with $ff, erasing save data. Used by DoClearSaveDialogue

        # LABEL: ClearAllSRAMBanks
        self.A = RAMG_SRAM_ENABLE
        # 	ld [rRAMG], a

        self.A = BMODE_ADVANCED
        # 	ld [rBMODE], a

        self.A = 0
        # self..PadSRAM_FF()
        self.A = 1
        # self..PadSRAM_FF()
        self.A = 2
        # self..PadSRAM_FF()
        self.A = 3
        # self..PadSRAM_FF()
        self.A = 0
        # 	ld [rBMODE], a

        # 	ld [rRAMG], a

        return
        # 

        # .PadSRAM_FF

        # 	ld [rRAMB], a

        self.HL = STARTOF(SRAM)
        self.BC = SIZEOF(SRAM)
        self.A = 0xff
        # Jump to FillMemory

