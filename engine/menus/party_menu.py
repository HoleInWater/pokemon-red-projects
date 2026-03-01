class Z80_engine_menus_party_menu:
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
        # LABEL: DrawPartyMenu_:
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # self.ClearScreen()
        # self.UpdateSprites()
        # 	farcall LoadMonPartySpriteGfxWithLCDDisabled ; load pokemon icon graphics

        # 

        # LABEL: RedrawPartyMenu_:
        self.A = [wPartyMenuTypeOrMessageID]
        # Compare A with SWAP_MONS_PARTY_MENU
        # Jump to z, .printMessage
        # self.ErasePartyMenuCursors()
        # 	farcall InitPartyMenuBlkPacket

        # 	hlcoord 3, 0

        self.DE = wPartySpecies
        self.A = 0
        self.C = self.A
        # 	ldh [hPartyMonIndex], a

        # 	ld [wWhichPartyMenuHPBar], a

        # .loop

        self.A = [de]
        # Compare A with $FF  #  reached the terminator?
        # Jump to z, .afterDrawingMonEntries
        # Stack operation: push bc
        # Stack operation: push de
        # Stack operation: push hl
        self.A = self.C
        # Stack operation: push hl
        self.HL = wPartyMonNicks
        # self.GetPartyMonName()
        # Stack operation: pop hl
        # self.PlaceString()  #  print the pokemon's name
        # 	farcall WriteMonPartySpriteOAMByPartyIndex ; place the appropriate pokemon icon

        # 	ldh a, [hPartyMonIndex]

        # 	ld [wWhichPokemon], a

        self.A = (self.A + 1) & 0xFF
        # 	ldh [hPartyMonIndex], a

        # self.LoadMonData()
        # Stack operation: pop hl
        # Stack operation: push hl
        self.A = [wMenuItemToSwap]
        self.A = self.A & self.A  #  is the player swapping pokemon positions?
        # Jump to z, .skipUnfilledRightArrow
        # ; if the player is swapping pokemon positions

        self.A = (self.A - 1) & 0xFF
        self.B = self.A
        self.A = [wWhichPokemon]
        # Compare A with b  #  is the player swapping the current pokemon in the list?
        # Jump to nz, .skipUnfilledRightArrow
        # ; the player is swapping the current pokemon in the list

        self.HL = (self.HL - 1) & 0xFF
        self.HL = (self.HL - 1) & 0xFF
        self.HL = (self.HL - 1) & 0xFF
        self.A = "▷"  #  unfilled right arrow menu cursor
        # 	ld [hli], a ; place the cursor

        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # .skipUnfilledRightArrow

        self.A = [wPartyMenuTypeOrMessageID]  #  menu type
        # Compare A with TMHM_PARTY_MENU
        # Jump to z, .teachMoveMenu
        # Compare A with EVO_STONE_PARTY_MENU
        # Jump to z, .evolutionStoneMenu
        # Stack operation: push hl
        self.BC = 14  #  14 columns to the right
        self.HL = (self.HL + BC) & 0xFF
        self.DE = wLoadedMonStatus
        # self.PrintStatusCondition()
        # Stack operation: pop hl
        # Stack operation: push hl
        self.BC = SCREEN_WIDTH + 1  #  down 1 row and right 1 column
        # 	ldh a, [hUILayoutFlags]

        # 	set BIT_PARTY_MENU_HP_BAR, a

        # 	ldh [hUILayoutFlags], a

        self.HL = (self.HL + BC) & 0xFF
        # 	predef DrawHP2 ; draw HP bar and prints current / max HP

        # 	ldh a, [hUILayoutFlags]

        # 	res BIT_PARTY_MENU_HP_BAR, a

        # 	ldh [hUILayoutFlags], a

        # self.SetPartyMenuHPBarColor()  #  color the HP bar (on SGB)
        # Stack operation: pop hl
        # Jump to .printLevel
        # .teachMoveMenu

        # Stack operation: push hl
        # 	predef CanLearnTM ; check if the pokemon can learn the move

        # Stack operation: pop hl
        self.DE = .ableToLearnMoveText
        self.A = self.C
        self.A = self.A & self.A
        # Jump to nz, .placeMoveLearnabilityString
        self.DE = .notAbleToLearnMoveText
        # .placeMoveLearnabilityString

        self.BC = 20 + 9  #  down 1 row and right 9 columns
        # Stack operation: push hl
        self.HL = (self.HL + BC) & 0xFF
        # self.PlaceString()
        # Stack operation: pop hl
        # .printLevel

        self.BC = 10  #  move 10 columns to the right
        self.HL = (self.HL + BC) & 0xFF
        # self.PrintLevel()
        # Stack operation: pop hl
        # Stack operation: pop de
        self.DE = (self.DE + 1) & 0xFF
        self.BC = 2 * 20
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop bc
        self.C = (self.C + 1) & 0xFF
        # Jump to .loop
        # .ableToLearnMoveText

        # 	db "ABLE@"

        # .notAbleToLearnMoveText

        # 	db "NOT ABLE@"

        # .evolutionStoneMenu

        # Stack operation: push hl
        self.HL = EvosMovesPointerTable
        self.B = 0
        self.A = [wLoadedMonSpecies]
        self.A = (self.A - 1) & 0xFF
        # 	add a

        # 	rl b

        self.C = self.A
        self.HL = (self.HL + BC) & 0xFF
        self.DE = wEvoDataBuffer
        self.A = BANK(EvosMovesPointerTable)
        self.BC = 2
        # self.FarCopyData()
        self.HL = wEvoDataBuffer
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        self.DE = wEvoDataBuffer
        self.A = BANK(EvosMovesPointerTable)
        self.BC = wEvoDataBufferEnd - wEvoDataBuffer
        # self.FarCopyData()
        self.HL = wEvoDataBuffer
        self.DE = .notAbleToEvolveText
        # ; loop through the pokemon's evolution entries

        # .checkEvolutionsLoop

        self.A = [hli]
        self.A = self.A & self.A  #  reached terminator?
        # Jump to z, .placeEvolutionStoneString  #  if so, place the "NOT ABLE" string
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # Compare A with EVOLVE_ITEM
        # Jump to nz, .checkEvolutionsLoop
        # ; if it's a stone evolution entry

        self.HL = (self.HL - 1) & 0xFF
        self.HL = (self.HL - 1) & 0xFF
        self.B = [hl]
        self.A = [wEvoStoneItemID]  #  the stone the player used
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # Compare A with b  #  does the player's stone match this evolution entry's stone?
        # Jump to nz, .checkEvolutionsLoop
        # ; if it does match

        self.DE = .ableToEvolveText
        # .placeEvolutionStoneString

        self.BC = 20 + 9  #  down 1 row and right 9 columns
        # Stack operation: pop hl
        # Stack operation: push hl
        self.HL = (self.HL + BC) & 0xFF
        # self.PlaceString()
        # Stack operation: pop hl
        # Jump to .printLevel
        # .ableToEvolveText

        # 	db "ABLE@"

        # .notAbleToEvolveText

        # 	db "NOT ABLE@"

        # .afterDrawingMonEntries

        self.B = SET_PAL_PARTY_MENU
        # self.RunPaletteCommand()
        # .printMessage

        self.HL = wStatusFlags5
        self.A = [hl]
        # Stack operation: push af
        # Stack operation: push hl
        # 	set BIT_NO_TEXT_DELAY, [hl]

        self.A = [wPartyMenuTypeOrMessageID]  #  message ID
        # Compare A with FIRST_PARTY_MENU_TEXT_ID
        # Jump to nc, .printItemUseMessage
        # 	add a

        self.HL = PartyMenuMessagePointers
        self.B = 0
        self.C = self.A
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # self.PrintText()
        # .done

        # Stack operation: pop hl
        # Stack operation: pop af
        # 	ld [hl], a

        self.A = 1
        # 	ldh [hAutoBGTransferEnabled], a

        # self.Delay3()
        # Jump to GBPalNormal
        # .printItemUseMessage

        self.A = self.A & $0F
        self.HL = PartyMenuItemUseMessagePointers
        # 	add a

        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # Stack operation: push hl
        self.A = [wUsedItemOnWhichPokemon]
        self.HL = wPartyMonNicks
        # self.GetPartyMonName()
        # Stack operation: pop hl
        # self.PrintText()
        # Jump to .done
        # 

        # LABEL: PartyMenuItemUseMessagePointers
        # 	dw AntidoteText

        # 	dw BurnHealText

        # 	dw IceHealText

        # 	dw AwakeningText

        # 	dw ParlyzHealText

        # 	dw PotionText

        # 	dw FullHealText

        # 	dw ReviveText

        # 	dw RareCandyText

        # 

        # LABEL: PartyMenuMessagePointers
        # 	dw PartyMenuNormalText

        # 	dw PartyMenuItemUseText

        # 	dw PartyMenuBattleText

        # 	dw PartyMenuUseTMText

        # 	dw PartyMenuSwapMonText

        # 	dw PartyMenuItemUseText

        # 

        # LABEL: PartyMenuNormalText
        # 	text_far _PartyMenuNormalText

        # 	text_end

        # 

        # LABEL: PartyMenuItemUseText
        # 	text_far _PartyMenuItemUseText

        # 	text_end

        # 

        # LABEL: PartyMenuBattleText
        # 	text_far _PartyMenuBattleText

        # 	text_end

        # 

        # LABEL: PartyMenuUseTMText
        # 	text_far _PartyMenuUseTMText

        # 	text_end

        # 

        # LABEL: PartyMenuSwapMonText
        # 	text_far _PartyMenuSwapMonText

        # 	text_end

        # 

        # LABEL: PotionText
        # 	text_far _PotionText

        # 	text_end

        # 

        # LABEL: AntidoteText
        # 	text_far _AntidoteText

        # 	text_end

        # 

        # LABEL: ParlyzHealText
        # 	text_far _ParlyzHealText

        # 	text_end

        # 

        # LABEL: BurnHealText
        # 	text_far _BurnHealText

        # 	text_end

        # 

        # LABEL: IceHealText
        # 	text_far _IceHealText

        # 	text_end

        # 

        # LABEL: AwakeningText
        # 	text_far _AwakeningText

        # 	text_end

        # 

        # LABEL: FullHealText
        # 	text_far _FullHealText

        # 	text_end

        # 

        # LABEL: ReviveText
        # 	text_far _ReviveText

        # 	text_end

        # 

        # LABEL: RareCandyText
        # 	text_far _RareCandyText

        # 	sound_get_item_1 ; probably supposed to play SFX_LEVEL_UP but the wrong music bank is loaded

        # 	text_promptbutton

        # 	text_end

        # 

        # LABEL: SetPartyMenuHPBarColor
        self.HL = wPartyMenuHPBarColors
        self.A = [wWhichPartyMenuHPBar]
        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        # self.GetHealthBarColor()
        self.B = SET_PAL_PARTY_MENU_HP_BARS
        # self.RunPaletteCommand()
        self.HL = wWhichPartyMenuHPBar
        # 	inc [hl]

        return

