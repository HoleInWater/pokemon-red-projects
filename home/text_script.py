class Z80_home_text_script:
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
        # ; this function is used to display sign messages, sprite dialog, etc.

        # ; INPUT: [hSpriteIndex] = sprite ID or [hTextID] = text ID

        # LABEL: DisplayTextID:
        # 	ASSERT hSpriteIndex == hTextID ; these are at the same memory location

        # 	ldh a, [hLoadedROMBank]

        # Stack operation: push af
        # 	farcall DisplayTextIDInit ; initialization

        self.HL = wTextPredefFlag
        # 	bit BIT_TEXT_PREDEF, [hl]

        # 	res BIT_TEXT_PREDEF, [hl]

        # Jump to nz, .skipSwitchToMapBank
        self.A = [wCurMap]
        # self.SwitchToMapRomBank()
        # .skipSwitchToMapBank

        self.A = 30  #  half a second
        # 	ldh [hFrameCounter], a ; used as joypad poll timer

        self.HL = wCurMapTextPtr
        self.A = [hli]
        self.H = [hl]
        self.L = self.A  #  hl = map text pointer
        self.D = 0x00
        # 	ldh a, [hTextID]

        # 	ld [wSpriteIndex], a

        # 

        # 	dict TEXT_START_MENU,       DisplayStartMenu

        # 	dict TEXT_SAFARI_GAME_OVER, DisplaySafariGameOverText

        # 	dict TEXT_MON_FAINTED,      DisplayPokemonFaintedText

        # 	dict TEXT_BLACKED_OUT,      DisplayPlayerBlackedOutText

        # 	dict TEXT_REPEL_WORE_OFF,   DisplayRepelWoreOffText

        # 

        self.A = [wNumSprites]
        self.E = self.A
        # 	ldh a, [hSpriteIndex] ; sprite ID

        # Compare A with e
        # Jump to z, .spriteHandling
        # Jump to nc, .skipSpriteHandling
        # .spriteHandling

        # ; get the text ID of the sprite

        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        # 	farcall UpdateSpriteFacingOffsetAndDelayMovement ; update the graphics of the sprite the player is talking to (to face the right direction)

        # Stack operation: pop bc
        # Stack operation: pop de
        self.HL = wMapSpriteData  #  NPC text entries
        # 	ldh a, [hSpriteIndex]

        self.A = (self.A - 1) & 0xFF
        # 	add a

        # 	add l

        self.L = self.A
        # Jump to nc, .noCarry
        self.H = (self.H + 1) & 0xFF
        # .noCarry

        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]  #  a = text ID of the sprite
        # Stack operation: pop hl
        # .skipSpriteHandling

        # ; look up the address of the text in the map's text entries

        self.A = (self.A - 1) & 0xFF
        self.E = self.A
        # 	sla e

        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A  #  hl = address of the text
        self.A = [hl]  #  a = first byte of text
        # 

        # ; check first byte of text for special cases

        # 

        # MACRO dict2

        # Compare A with \1
        # Jump to nz, .not\@
        # 	\2

        # Jump to AfterDisplayingTextID
        # .not\@

        # ENDM

        # 

        # 	dict  TX_SCRIPT_MART,                    DisplayPokemartDialogue

        # 	dict  TX_SCRIPT_POKECENTER_NURSE,        DisplayPokemonCenterDialogue

        # 	dict  TX_SCRIPT_PLAYERS_PC,              TextScript_ItemStoragePC

        # 	dict  TX_SCRIPT_BILLS_PC,                TextScript_BillsPC

        # 	dict  TX_SCRIPT_POKECENTER_PC,           TextScript_PokemonCenterPC

        # 	dict2 TX_SCRIPT_VENDING_MACHINE,         farcall VendingMachineMenu

        # 	dict  TX_SCRIPT_PRIZE_VENDOR,            TextScript_GameCornerPrizeMenu

        # 	dict2 TX_SCRIPT_CABLE_CLUB_RECEPTIONIST, callfar CableClubNPC

        # 

        # self.PrintText_NoCreatingTextBox()
        self.A = [wDoNotWaitForButtonPressAfterDisplayingText]
        self.A = self.A & self.A
        # Jump to nz, HoldTextDisplayOpen
        # 

        # LABEL: AfterDisplayingTextID:
        self.A = [wEnteringCableClub]
        self.A = self.A & self.A
        # Jump to nz, HoldTextDisplayOpen
        # self.WaitForTextScrollButtonPress()
        # 

        # ; loop to hold the dialogue box open as long as the player keeps holding down the A button

        # LABEL: HoldTextDisplayOpen:
        # self.Joypad()
        # 	ldh a, [hJoyHeld]

        # 	bit B_PAD_A, a

        # Jump to nz, HoldTextDisplayOpen
        # 

        # LABEL: CloseTextDisplay:
        self.A = [wCurMap]
        # self.SwitchToMapRomBank()
        self.A = 0x90
        # 	ldh [hWY], a ; move the window off the screen

        # self.DelayFrame()
        # self.LoadGBPal()
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a ; disable continuous WRAM to VRAM transfer each V-blank

        # ; loop to make sprites face the directions they originally faced before the dialogue

        self.HL = wSprite01StateData2OrigFacingDirection
        self.C = 0x0f
        self.DE = 0x10
        # .restoreSpriteFacingDirectionLoop

        self.A = [hl]  #  x#SPRITESTATEDATA2_ORIGFACINGDIRECTION
        self.H = (self.H - 1) & 0xFF
        # 	ld [hl], a ; [x#SPRITESTATEDATA1_FACINGDIRECTION]

        self.H = (self.H + 1) & 0xFF
        self.HL = (self.HL + DE) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .restoreSpriteFacingDirectionLoop
        self.A = BANK(InitMapSprites)
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # self.InitMapSprites()  #  reload sprite tile pattern data (since it was partially overwritten by text tile patterns)
        self.HL = wFontLoaded
        # 	res BIT_FONT_LOADED, [hl]

        self.A = [wStatusFlags6]
        # 	bit BIT_FLY_WARP, a

        # self.z, LoadPlayerSpriteGraphics()
        # self.LoadCurrentMapView()
        # Stack operation: pop af
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # Jump to UpdateSprites
        # 

        # LABEL: DisplayPokemartDialogue:
        # Stack operation: push hl
        self.HL = PokemartGreetingText
        # self.PrintText()
        # Stack operation: pop hl
        self.HL = (self.HL + 1) & 0xFF
        # self.LoadItemList()
        self.A = PRICEDITEMLISTMENU
        # 	ld [wListMenuID], a

        # 	homecall DisplayPokemartDialogue_

        # Jump to AfterDisplayingTextID
        # 

        # LABEL: PokemartGreetingText:
        # 	text_far _PokemartGreetingText

        # 	text_end

        # 

        # LABEL: LoadItemList:
        self.A = 1
        # 	ld [wUpdateSpritesEnabled], a

        self.A = self.H
        # 	ld [wItemListPointer], a

        self.A = self.L
        # 	ld [wItemListPointer + 1], a

        self.DE = wItemList
        # .loop

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # Compare A with $ff
        # Jump to nz, .loop
        return
        # 

        # LABEL: DisplayPokemonCenterDialogue:
        # ; zeroing these doesn't appear to serve any purpose

        self.A = 0
        # 	ldh [hItemPrice], a

        # 	ldh [hItemPrice + 1], a

        # 	ldh [hItemPrice + 2], a

        # 

        self.HL = (self.HL + 1) & 0xFF
        # 	homecall DisplayPokemonCenterDialogue_

        # Jump to AfterDisplayingTextID
        # 

        # LABEL: DisplaySafariGameOverText:
        # 	callfar PrintSafariGameOverText

        # Jump to AfterDisplayingTextID
        # 

        # LABEL: DisplayPokemonFaintedText:
        self.HL = PokemonFaintedText
        # self.PrintText()
        # Jump to AfterDisplayingTextID
        # 

        # LABEL: PokemonFaintedText:
        # 	text_far _PokemonFaintedText

        # 	text_end

        # 

        # LABEL: DisplayPlayerBlackedOutText:
        self.HL = PlayerBlackedOutText
        # self.PrintText()
        self.A = [wStatusFlags6]
        # 	res BIT_ALWAYS_ON_BIKE, a

        # 	ld [wStatusFlags6], a

        # Jump to HoldTextDisplayOpen
        # 

        # LABEL: PlayerBlackedOutText:
        # 	text_far _PlayerBlackedOutText

        # 	text_end

        # 

        # LABEL: DisplayRepelWoreOffText:
        self.HL = RepelWoreOffText
        # self.PrintText()
        # Jump to AfterDisplayingTextID
        # 

        # LABEL: RepelWoreOffText:
        # 	text_far _RepelWoreOffText

        # 	text_end


