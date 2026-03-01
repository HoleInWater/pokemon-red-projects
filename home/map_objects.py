class Z80_home_map_objects:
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
        # ; checks if the player's coordinates match an arrow movement tile's coordinates

        # ; and if so, decodes the RLE movement data

        # ; b = player Y

        # ; c = player X

        # LABEL: DecodeArrowMovementRLE:
        self.A = [hli]
        # Compare A with $ff
        # 	ret z ; no match in the list

        # Compare A with b
        # Jump to nz, .nextArrowMovementTileEntry1
        self.A = [hli]
        # Compare A with c
        # Jump to nz, .nextArrowMovementTileEntry2
        self.A = [hli]
        self.D = [hl]
        self.E = self.A
        self.HL = wSimulatedJoypadStatesEnd
        # self.DecodeRLEList()
        self.A = (self.A - 1) & 0xFF
        # 	ld [wSimulatedJoypadStatesIndex], a

        return
        # .nextArrowMovementTileEntry1

        self.HL = (self.HL + 1) & 0xFF
        # .nextArrowMovementTileEntry2

        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # Jump to DecodeArrowMovementRLE
        # 

        # LABEL: TextScript_ItemStoragePC:
        # self.SaveScreenTilesToBuffer2()
        self.B = BANK(PlayerPC)
        self.HL = PlayerPC
        # Jump to BankswitchAndContinue
        # 

        # LABEL: TextScript_BillsPC:
        # self.SaveScreenTilesToBuffer2()
        self.B = BANK(BillsPC_)
        self.HL = BillsPC_
        # Jump to BankswitchAndContinue
        # 

        # LABEL: TextScript_GameCornerPrizeMenu:
        self.B = BANK(CeladonPrizeMenu)
        self.HL = CeladonPrizeMenu
        # LABEL: BankswitchAndContinue:
        # self.Bankswitch()
        # Jump to HoldTextDisplayOpen  #  continue to main text-engine function
        # 

        # LABEL: TextScript_PokemonCenterPC:
        self.B = BANK(ActivatePC)
        self.HL = ActivatePC
        # Jump to BankswitchAndContinue
        # 

        # LABEL: StartSimulatingJoypadStates:
        self.A = 0
        # 	ld [wOverrideSimulatedJoypadStatesMask], a

        # 	ld [wSpritePlayerStateData2MovementByte1], a

        self.HL = wStatusFlags5
        # 	set BIT_SCRIPTED_MOVEMENT_STATE, [hl]

        return
        # 

        # LABEL: IsItemInBag:
        # ; given an item_id in b

        # ; set zero flag if item isn't in player's bag

        # ; else reset zero flag

        # ; related to Pokémon Tower and ghosts

        # 	predef GetQuantityOfItemInBag

        self.A = self.B
        self.A = self.A & self.A
        return
        # 

        # LABEL: DisplayPokedex:
        # 	ld [wPokedexNum], a

        # 	farjp _DisplayPokedex

        # 

        # LABEL: SetSpriteFacingDirectionAndDelay:
        # self.SetSpriteFacingDirection()
        self.C = 6
        # Jump to DelayFrames
        # 

        # LABEL: SetSpriteFacingDirection:
        self.A = SPRITESTATEDATA1_FACINGDIRECTION
        # 	ldh [hSpriteDataOffset], a

        # self.GetPointerWithinSpriteStateData1()
        # 	ldh a, [hSpriteFacingDirection]

        # 	ld [hl], a

        return
        # 

        # LABEL: SetSpriteImageIndexAfterSettingFacingDirection:
        self.DE = SPRITESTATEDATA1_IMAGEINDEX - SPRITESTATEDATA1_FACINGDIRECTION
        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], a

        return
        # 

        # ; tests if the player's coordinates are in a specified array

        # ; INPUT:

        # ; hl = address of array

        # ; OUTPUT:

        # ; [wCoordIndex] = if there is match, the matching array index

        # ; sets carry if the coordinates are in the array, clears carry if not

        # LABEL: ArePlayerCoordsInArray:
        self.A = [wYCoord]
        self.B = self.A
        self.A = [wXCoord]
        self.C = self.A
        # 	; fallthrough

        # 

        # LABEL: CheckCoords:
        self.A = 0
        # 	ld [wCoordIndex], a

        # .loop

        self.A = [hli]
        # Compare A with $ff  #  reached terminator?
        # Jump to z, .notInArray
        # Stack operation: push hl
        self.HL = wCoordIndex
        # 	inc [hl]

        # Stack operation: pop hl
        # .compareYCoord

        # Compare A with b
        # Jump to z, .compareXCoord
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .loop
        # .compareXCoord

        self.A = [hli]
        # Compare A with c
        # Jump to nz, .loop
        # .inArray

        # 	scf

        return
        # .notInArray

        self.A = self.A & self.A
        return
        # 

        # ; tests if a boulder's coordinates are in a specified array

        # ; INPUT:

        # ; hl = address of array

        # ; [hSpriteIndex] = index of boulder sprite

        # ; OUTPUT:

        # ; [wCoordIndex] = if there is match, the matching array index

        # ; sets carry if the coordinates are in the array, clears carry if not

        # LABEL: CheckBoulderCoords:
        # Stack operation: push hl
        self.HL = wSpritePlayerStateData2MapY
        # 	ldh a, [hSpriteIndex]

        # 	swap a

        self.D = 0x0
        self.E = self.A
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]
        self.A = (self.A - $4) & 0xFF  #  because sprite coordinates are offset by 4
        self.B = self.A
        self.A = [hl]
        self.A = (self.A - $4) & 0xFF  #  because sprite coordinates are offset by 4
        self.C = self.A
        # Stack operation: pop hl
        # Jump to CheckCoords
        # 

        # LABEL: GetPointerWithinSpriteStateData1:
        self.H = HIGH(wSpriteStateData1)
        # Jump to _GetPointerWithinSpriteStateData
        # 

        # LABEL: GetPointerWithinSpriteStateData2:
        self.H = HIGH(wSpriteStateData2)
        # 

        # LABEL: _GetPointerWithinSpriteStateData
        # 	ldh a, [hSpriteDataOffset]

        self.B = self.A
        # 	ldh a, [hSpriteIndex]

        # 	swap a

        # 	add b

        self.L = self.A
        return
        # 

        # ; decodes a $ff-terminated RLEncoded list

        # ; each entry is a pair of bytes <byte value> <repetitions>

        # ; the final $ff will be replicated in the output list and a contains the number of bytes written

        # ; de: input list

        # ; hl: output list

        # LABEL: DecodeRLEList:
        self.A = 0
        # 	ld [wRLEByteCount], a     ; count written bytes here

        # .listLoop

        self.A = [de]
        # Compare A with $ff
        # Jump to z, .endOfList
        # 	ldh [hRLEByteValue], a ; store byte value to be written

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        self.B = 0x0
        self.C = self.A  #  number of bytes to be written
        self.A = [wRLEByteCount]
        # 	add c

        # 	ld [wRLEByteCount], a     ; update total number of written bytes

        # 	ldh a, [hRLEByteValue]

        # self.FillMemory()  #  write a c-times to output
        self.DE = (self.DE + 1) & 0xFF
        # Jump to .listLoop
        # .endOfList

        self.A = 0xff
        # 	ld [hl], a                   ; write final $ff

        self.A = [wRLEByteCount]
        self.A = (self.A + 1) & 0xFF  #  include sentinel in counting
        return
        # 

        # ; sets movement byte 1 for sprite [hSpriteIndex] to $FE and byte 2 to [hSpriteMovementByte2]

        # LABEL: SetSpriteMovementBytesToFE:
        # Stack operation: push hl
        # self.GetSpriteMovementByte1Pointer()
        # 	ld [hl], $fe

        # self.GetSpriteMovementByte2Pointer()
        # 	ldh a, [hSpriteMovementByte2]

        # 	ld [hl], a

        # Stack operation: pop hl
        return
        # 

        # ; sets both movement bytes for sprite [hSpriteIndex] to $FF

        # LABEL: SetSpriteMovementBytesToFF:
        # Stack operation: push hl
        # self.GetSpriteMovementByte1Pointer()
        # 	ld [hl], STAY

        # self.GetSpriteMovementByte2Pointer()
        # 	ld [hl], NONE

        # Stack operation: pop hl
        return
        # 

        # ; returns the sprite movement byte 1 pointer for sprite [hSpriteIndex] in hl

        # LABEL: GetSpriteMovementByte1Pointer:
        self.H = HIGH(wSpriteStateData2)
        # 	ldh a, [hSpriteIndex]

        # 	swap a

        # 	add 6

        self.L = self.A
        return
        # 

        # ; returns the sprite movement byte 2 pointer for sprite [hSpriteIndex] in hl

        # LABEL: GetSpriteMovementByte2Pointer:
        # Stack operation: push de
        self.HL = wMapSpriteData
        # 	ldh a, [hSpriteIndex]

        self.A = (self.A - 1) & 0xFF
        # 	add a

        self.D = 0
        self.E = self.A
        self.HL = (self.HL + DE) & 0xFF
        # Stack operation: pop de
        return

