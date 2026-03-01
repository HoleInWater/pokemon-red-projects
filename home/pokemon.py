class Z80_home_pokemon:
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
        # LABEL: DrawHPBar:
        # ; Draw an HP bar d tiles long, and fill it to e pixels.

        # ; If c is nonzero, show at least a sliver regardless.

        # ; The right end of the bar changes with [wHPBarType].

        # 

        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        # 

        # 	; Left

        self.A = 0x71  #  "HP:"
        # 	ld [hli], a

        self.A = 0x62
        # 	ld [hli], a

        # 

        # Stack operation: push hl
        # 

        # 	; Middle

        self.A = 0x63  #  empty
        # .draw

        # 	ld [hli], a

        self.D = (self.D - 1) & 0xFF
        # Jump to nz, .draw
        # 

        # 	; Right

        self.A = [wHPBarType]
        self.A = (self.A - 1) & 0xFF
        self.A = 0x6d  #  status screen and battle
        # Jump to z, .ok
        self.A = (self.A - 1) & 0xFF  #  pokemon menu
        # .ok

        # 	ld [hl], a

        # 

        # Stack operation: pop hl
        # 

        self.A = self.E
        self.A = self.A & self.A
        # Jump to nz, .fill
        # 

        # 	; If c is nonzero, draw a pixel anyway.

        self.A = self.C
        self.A = self.A & self.A
        # Jump to z, .done
        self.E = 1
        # 

        # .fill

        self.A = self.E
        self.A = (self.A - 8) & 0xFF
        # Jump to c, .partial
        self.E = self.A
        self.A = 0x6b  #  full
        # 	ld [hli], a

        self.A = self.E
        self.A = self.A & self.A
        # Jump to z, .done
        # Jump to .fill
        # 

        # .partial

        # 	; Fill remaining pixels at the end if necessary.

        self.A = 0x63  #  empty
        # 	add e

        # 	ld [hl], a

        # .done

        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        return
        # 

        # 

        # ; loads pokemon data from one of multiple sources to wLoadedMon

        # ; loads base stats to wMonHeader

        # ; INPUT:

        # ; [wWhichPokemon] = index of pokemon within party/box

        # ; [wMonDataLocation] = source

        # ; 00: player's party

        # ; 01: enemy's party

        # ; 02: current box

        # ; 03: daycare

        # ; OUTPUT:

        # ; [wCurPartySpecies] = pokemon ID

        # ; wLoadedMon = base address of pokemon data

        # ; wMonHeader = base address of base stats

        # LABEL: LoadMonData:
        # 	jpfar LoadMonData_

        # 

        # LABEL: OverwritewMoves:
        # ; Write c to [wMoves + b]. Unused.

        self.HL = wMoves
        self.E = self.B
        self.D = 0
        self.HL = (self.HL + DE) & 0xFF
        self.A = self.C
        # 	ld [hl], a

        return
        # 

        # LABEL: LoadFlippedFrontSpriteByMonIndex:
        self.A = 1
        # 	ld [wSpriteFlipped], a

        # 

        # LABEL: LoadFrontSpriteByMonIndex:
        # Stack operation: push hl
        self.A = [wPokedexNum]
        # Stack operation: push af
        self.A = [wCurPartySpecies]
        # 	ld [wPokedexNum], a

        # 	predef IndexToPokedex

        self.HL = wPokedexNum
        self.A = [hl]
        # Stack operation: pop bc
        # 	ld [hl], b

        self.A = self.A & self.A
        # Stack operation: pop hl
        # Jump to z, .invalidDexNumber  #  dex #0 invalid
        # Compare A with NUM_POKEMON + 1
        # Jump to c, .validDexNumber  #  dex >#151 invalid
        # .invalidDexNumber

        # 	; This is the so-called "Rhydon trap" or "Rhydon glitch"

        # 	; to fail-safe invalid dex numbers

        # 	; (see https://glitchcity.wiki/wiki/Rhydon_trap

        # 	; or https://bulbapedia.bulbagarden.net/wiki/Rhydon_glitch)

        self.A = RHYDON
        # 	ld [wCurPartySpecies], a

        return
        # .validDexNumber

        # Stack operation: push hl
        self.DE = vFrontPic
        # self.LoadMonFrontSprite()
        # Stack operation: pop hl
        # 	ldh a, [hLoadedROMBank]

        # Stack operation: push af
        self.A = BANK(CopyUncompressedPicToHL)
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        self.A = 0
        # 	ldh [hStartTileID], a

        # self.CopyUncompressedPicToHL()
        self.A = 0
        # 	ld [wSpriteFlipped], a

        # Stack operation: pop af
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        return
        # 

        # 

        # LABEL: PlayCry:
        # ; Play monster a's cry.

        # self.GetCryData()
        # self.PlaySound()
        # Jump to WaitForSoundToFinish
        # 

        # LABEL: GetCryData:
        # ; Load cry data for monster a.

        self.A = (self.A - 1) & 0xFF
        self.C = self.A
        self.B = 0
        self.HL = CryData
        self.HL = (self.HL + BC) & 0xFF
        self.HL = (self.HL + BC) & 0xFF
        self.HL = (self.HL + BC) & 0xFF
        # 

        self.A = BANK(CryData)
        # self.BankswitchHome()
        self.A = [hli]
        self.B = self.A  #  cry id
        self.A = [hli]
        # 	ld [wFrequencyModifier], a

        self.A = [hl]
        # 	ld [wTempoModifier], a

        # self.BankswitchBack()
        # 

        # 	; Cry headers have 3 channels,

        # 	; and start from index CRY_SFX_START,

        # 	; so add 3 times the cry id.

        self.A = self.B
        self.C = CRY_SFX_START
        # 	rlca ; * 2

        # 	add b

        # 	add c

        return
        # 

        # LABEL: DisplayPartyMenu:
        # 	ldh a, [hTileAnimations]

        # Stack operation: push af
        self.A = 0
        # 	ldh [hTileAnimations], a

        # self.GBPalWhiteOutWithDelay3()
        # self.ClearSprites()
        # self.PartyMenuInit()
        # self.DrawPartyMenu()
        # Jump to HandlePartyMenuInput
        # 

        # LABEL: GoBackToPartyMenu:
        # 	ldh a, [hTileAnimations]

        # Stack operation: push af
        self.A = 0
        # 	ldh [hTileAnimations], a

        # self.PartyMenuInit()
        # self.RedrawPartyMenu()
        # Jump to HandlePartyMenuInput
        # 

        # LABEL: PartyMenuInit:
        self.A = 1  #  hardcoded bank
        # self.BankswitchHome()
        # self.LoadHpBarAndStatusTilePatterns()
        self.HL = wStatusFlags5
        # 	set BIT_NO_TEXT_DELAY, [hl]

        self.A = 0  #  PLAYER_PARTY_DATA
        # 	ld [wMonDataLocation], a

        # 	ld [wMenuWatchMovingOutOfBounds], a

        self.HL = wTopMenuItemY
        self.A = (self.A + 1) & 0xFF
        # 	ld [hli], a ; top menu item Y

        self.A = 0
        # 	ld [hli], a ; top menu item X

        self.A = [wPartyAndBillsPCSavedMenuItem]
        # Stack operation: push af
        # 	ld [hli], a ; current menu item ID

        self.HL = (self.HL + 1) & 0xFF
        self.A = [wPartyCount]
        self.A = self.A & self.A  #  are there more than 0 pokemon in the party?
        # Jump to z, .storeMaxMenuItemID
        self.A = (self.A - 1) & 0xFF
        # ; if party is not empty, the max menu item ID is ([wPartyCount] - 1)

        # ; otherwise, it is 0

        # .storeMaxMenuItemID

        # 	ld [hli], a ; max menu item ID

        self.A = [wForcePlayerToChooseMon]
        self.A = self.A & self.A
        self.A = PAD_A | PAD_B
        # Jump to z, .next
        self.A = 0
        # 	ld [wForcePlayerToChooseMon], a

        self.A = (self.A + 1) & 0xFF  #  a = PAD_A
        # .next

        # 	ld [hli], a ; menu watched keys

        # Stack operation: pop af
        # 	ld [hl], a ; old menu item ID

        return
        # 

        # LABEL: HandlePartyMenuInput:
        self.A = 1
        # 	ld [wMenuWrappingEnabled], a

        self.A = 0x40
        # 	ld [wPartyMenuAnimMonEnabled], a

        # self.HandleMenuInput_()
        # self.PlaceUnfilledArrowMenuCursor()
        self.B = self.A
        self.A = 0
        # 	ld [wPartyMenuAnimMonEnabled], a

        self.A = [wCurrentMenuItem]
        # 	ld [wPartyAndBillsPCSavedMenuItem], a

        self.HL = wStatusFlags5
        # 	res BIT_NO_TEXT_DELAY, [hl]

        self.A = [wMenuItemToSwap]
        self.A = self.A & self.A
        # Jump to nz, .swappingPokemon
        # Stack operation: pop af
        # 	ldh [hTileAnimations], a

        # 	bit B_PAD_B, b

        # Jump to nz, .noPokemonChosen
        self.A = [wPartyCount]
        self.A = self.A & self.A
        # Jump to z, .noPokemonChosen
        self.A = [wCurrentMenuItem]
        # 	ld [wWhichPokemon], a

        self.HL = wPartySpecies
        self.B = 0
        self.C = self.A
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # 	ld [wCurPartySpecies], a

        # 	ld [wBattleMonSpecies2], a

        # self.BankswitchBack()
        self.A = self.A & self.A
        return
        # .noPokemonChosen

        # self.BankswitchBack()
        # 	scf

        return
        # .swappingPokemon

        # 	bit B_PAD_B, b

        # Jump to z, .handleSwap  #  if not, handle swapping the pokemon
        # .cancelSwap ; if the B button was pressed

        # 	farcall ErasePartyMenuCursors

        self.A = 0
        # 	ld [wMenuItemToSwap], a

        # 	ld [wPartyMenuTypeOrMessageID], a

        # self.RedrawPartyMenu()
        # Jump to HandlePartyMenuInput
        # .handleSwap

        self.A = [wCurrentMenuItem]
        # 	ld [wWhichPokemon], a

        # 	farcall SwitchPartyMon

        # Jump to HandlePartyMenuInput
        # 

        # LABEL: DrawPartyMenu:
        self.HL = DrawPartyMenu_
        # Jump to DrawPartyMenuCommon
        # 

        # LABEL: RedrawPartyMenu:
        self.HL = RedrawPartyMenu_
        # 

        # LABEL: DrawPartyMenuCommon:
        self.B = BANK(RedrawPartyMenu_)
        # Jump to Bankswitch
        # 

        # ; prints a pokemon's status condition

        # ; INPUT:

        # ; de = address of status condition

        # ; hl = destination address

        # LABEL: PrintStatusCondition:
        # Stack operation: push de
        self.DE = (self.DE - 1) & 0xFF
        self.DE = (self.DE - 1) & 0xFF  #  de = address of current HP
        self.A = [de]
        self.B = self.A
        self.DE = (self.DE - 1) & 0xFF
        self.A = [de]
        self.A = self.A | self.B  #  is the pokemon's HP zero?
        # Stack operation: pop de
        # Jump to nz, PrintStatusConditionNotFainted
        # ; if the pokemon's HP is 0, print "FNT"

        self.A = "F"
        # 	ld [hli], a

        self.A = "N"
        # 	ld [hli], a

        # 	ld [hl], "T"

        self.A = self.A & self.A
        return
        # 

        # LABEL: PrintStatusConditionNotFainted:
        # 	homecall_sf PrintStatusAilment

        return
        # 

        # ; function to print pokemon level, leaving off the ":L" if the level is at least 100

        # ; INPUT:

        # ; hl = destination address

        # ; [wLoadedMonLevel] = level

        # LABEL: PrintLevel:
        self.A = "<LV>"  #  ":L" tile ID
        # 	ld [hli], a

        self.C = 2  #  number of digits
        self.A = [wLoadedMonLevel]  #  level
        # Compare A with 100
        # Jump to c, PrintLevelCommon
        # ; if level at least 100, write over the ":L" tile

        self.HL = (self.HL - 1) & 0xFF
        self.C = (self.C + 1) & 0xFF  #  increment number of digits to 3
        # Jump to PrintLevelCommon
        # 

        # ; prints the level without leaving off ":L" regardless of level

        # ; INPUT:

        # ; hl = destination address

        # ; [wLoadedMonLevel] = level

        # LABEL: PrintLevelFull:
        self.A = "<LV>"  #  ":L" tile ID
        # 	ld [hli], a

        self.C = 3  #  number of digits
        self.A = [wLoadedMonLevel]  #  level
        # 

        # LABEL: PrintLevelCommon:
        # 	ld [wTempByteValue], a

        self.DE = wTempByteValue
        self.B = LEFT_ALIGN | 1  #  1 byte
        # Jump to PrintNumber
        # 

        # LABEL: GetwMoves:
        # ; Unused. Returns the move at index a from wMoves in a

        self.HL = wMoves
        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        return
        # 

        # ; copies the base stat data of a pokemon to wMonHeader

        # ; INPUT:

        # ; [wCurSpecies] = pokemon ID

        # LABEL: GetMonHeader:
        # 	ldh a, [hLoadedROMBank]

        # Stack operation: push af
        self.A = BANK(BaseStats)
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # Stack operation: push bc
        # Stack operation: push de
        # Stack operation: push hl
        self.A = [wPokedexNum]
        # Stack operation: push af
        self.A = [wCurSpecies]
        # 	ld [wPokedexNum], a

        self.DE = FossilKabutopsPic
        self.B = 0x66  #  size of Kabutops fossil and Ghost sprites
        # Compare A with FOSSIL_KABUTOPS  #  Kabutops fossil
        # Jump to z, .specialID
        self.DE = GhostPic
        # Compare A with MON_GHOST  #  Ghost
        # Jump to z, .specialID
        self.DE = FossilAerodactylPic
        self.B = 0x77  #  size of Aerodactyl fossil sprite
        # Compare A with FOSSIL_AERODACTYL  #  Aerodactyl fossil
        # Jump to z, .specialID
        # Compare A with MEW
        # Jump to z, .mew
        # 	predef IndexToPokedex

        self.A = [wPokedexNum]
        self.A = (self.A - 1) & 0xFF
        self.BC = BASE_DATA_SIZE
        self.HL = BaseStats
        # self.AddNTimes()
        self.DE = wMonHeader
        self.BC = BASE_DATA_SIZE
        # self.CopyData()
        # Jump to .done
        # .specialID

        self.HL = wMonHSpriteDim
        # 	ld [hl], b ; write sprite dimensions

        self.HL = (self.HL + 1) & 0xFF
        # 	ld [hl], e ; write front sprite pointer

        self.HL = (self.HL + 1) & 0xFF
        # 	ld [hl], d

        # Jump to .done
        # .mew

        self.HL = MewBaseStats
        self.DE = wMonHeader
        self.BC = BASE_DATA_SIZE
        self.A = BANK(MewBaseStats)
        # self.FarCopyData()
        # .done

        self.A = [wCurSpecies]
        # 	ld [wMonHIndex], a

        # Stack operation: pop af
        # 	ld [wPokedexNum], a

        # Stack operation: pop hl
        # Stack operation: pop de
        # Stack operation: pop bc
        # Stack operation: pop af
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        return
        # 

        # ; copy party pokemon's name to wNameBuffer

        # LABEL: GetPartyMonName2:
        self.A = [wWhichPokemon]  #  index within party
        self.HL = wPartyMonNicks
        # 

        # ; this is called more often

        # LABEL: GetPartyMonName:
        # Stack operation: push hl
        # Stack operation: push bc
        # self.SkipFixedLengthTextEntries()  #  add NAME_LENGTH to hl, a times
        self.DE = wNameBuffer
        # Stack operation: push de
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        # Stack operation: pop de
        # Stack operation: pop bc
        # Stack operation: pop hl
        return

