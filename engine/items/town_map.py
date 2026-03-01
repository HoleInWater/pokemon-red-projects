class Z80_engine_items_town_map:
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
        # DEF NOT_VISITED EQU $fe

        # 

        # DEF BIRD_BASE_TILE EQU $04

        # 

        # LABEL: DisplayTownMap
        # self.LoadTownMap()
        self.HL = wUpdateSpritesEnabled
        self.A = [hl]
        # Stack operation: push af
        # 	ld [hl], $ff

        # Stack operation: push hl
        self.A = 0x1
        # 	ldh [hJoy7], a

        self.A = [wCurMap]
        # Stack operation: push af
        self.B = 0x0
        # self.DrawPlayerOrBirdSprite()
        # 	hlcoord 1, 0

        self.DE = wNameBuffer
        # self.PlaceString()
        self.HL = wShadowOAMSprite00
        self.DE = wShadowOAMBackupSprite00
        self.BC = 4 * 4
        # self.CopyData()
        self.HL = vSprites tile BIRD_BASE_TILE
        self.DE = TownMapCursor
        # 	lb bc, BANK(TownMapCursor), (TownMapCursorEnd - TownMapCursor) / $8

        # self.CopyVideoDataDouble()
        self.A = 0
        # 	ld [wWhichTownMapLocation], a

        # Stack operation: pop af
        # Jump to .enterLoop
        # 

        # .townMapLoop

        # 	hlcoord 0, 0

        # 	lb bc, 1, 20

        # self.ClearScreenArea()
        self.HL = TownMapOrder
        self.A = [wWhichTownMapLocation]
        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # .enterLoop

        self.DE = wTownMapCoords
        # self.LoadTownMapEntry()
        self.A = [de]
        # Stack operation: push hl
        # self.TownMapCoordsToOAMCoords()
        self.A = 0x4
        # 	ld [wOAMBaseTile], a

        self.HL = wShadowOAMSprite04
        # self.WriteTownMapSpriteOAM()  #  town map cursor sprite
        # Stack operation: pop hl
        self.DE = wNameBuffer
        # .copyMapName

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # Compare A with "@"
        # Jump to nz, .copyMapName
        # 	hlcoord 1, 0

        self.DE = wNameBuffer
        # self.PlaceString()
        self.HL = wShadowOAMSprite04
        self.DE = wShadowOAMBackupSprite04
        self.BC = 4 * 4
        # self.CopyData()
        # .inputLoop

        # self.TownMapSpriteBlinkingAnimation()
        # self.JoypadLowSensitivity()
        # 	ldh a, [hJoy5]

        self.B = self.A
        self.A = self.A & PAD_A | PAD_B | PAD_UP | PAD_DOWN
        # Jump to z, .inputLoop
        self.A = SFX_TINK
        # self.PlaySound()
        # 	bit B_PAD_UP, b

        # Jump to nz, .pressedUp
        # 	bit B_PAD_DOWN, b

        # Jump to nz, .pressedDown
        self.A = 0
        # 	ld [wTownMapSpriteBlinkingEnabled], a

        # 	ldh [hJoy7], a

        # 	ld [wAnimCounter], a

        # self.ExitTownMap()
        # Stack operation: pop hl
        # Stack operation: pop af
        # 	ld [hl], a

        return
        # .pressedUp

        self.A = [wWhichTownMapLocation]
        self.A = (self.A + 1) & 0xFF
        # Compare A with TownMapOrderEnd - TownMapOrder  #  number of list items + 1
        # Jump to nz, .noOverflow
        self.A = 0
        # .noOverflow

        # 	ld [wWhichTownMapLocation], a

        # Jump to .townMapLoop
        # .pressedDown

        self.A = [wWhichTownMapLocation]
        self.A = (self.A - 1) & 0xFF
        # Compare A with -1
        # Jump to nz, .noUnderflow
        self.A = TownMapOrderEnd - TownMapOrder - 1  #  number of list items
        # .noUnderflow

        # 	ld [wWhichTownMapLocation], a

        # Jump to .townMapLoop
        # 

        # INCLUDE "data/maps/town_map_order.asm"

        # 

        # LABEL: TownMapCursor
        # 	INCBIN "gfx/town_map/town_map_cursor.1bpp"

        # LABEL: TownMapCursorEnd
        # 

        # LABEL: LoadTownMap_Nest
        # self.LoadTownMap()
        self.HL = wUpdateSpritesEnabled
        self.A = [hl]
        # Stack operation: push af
        # 	ld [hl], $ff

        # Stack operation: push hl
        # self.DisplayWildLocations()
        # self.GetMonName()
        # 	hlcoord 1, 0

        # self.PlaceString()
        self.H = self.B
        self.L = self.C
        self.DE = MonsNestText
        # self.PlaceString()
        # self.WaitForTextScrollButtonPress()
        # self.ExitTownMap()
        # Stack operation: pop hl
        # Stack operation: pop af
        # 	ld [hl], a

        return
        # 

        # LABEL: MonsNestText
        # 	db "'s NEST@"

        # 

        # LABEL: LoadTownMap_Fly:
        # self.ClearSprites()
        # self.LoadTownMap()
        # self.LoadPlayerSpriteGraphics()
        # self.LoadFontTilePatterns()
        self.DE = BirdSprite
        self.HL = vSprites tile BIRD_BASE_TILE
        # 	lb bc, BANK(BirdSprite), 12

        # self.CopyVideoData()
        self.DE = TownMapUpArrow
        self.HL = vChars1 tile $6d
        # 	lb bc, BANK(TownMapUpArrow), (TownMapUpArrowEnd - TownMapUpArrow) / $8

        # self.CopyVideoDataDouble()
        # self.BuildFlyLocationsList()
        self.HL = wUpdateSpritesEnabled
        self.A = [hl]
        # Stack operation: push af
        # 	ld [hl], $ff

        # Stack operation: push hl
        # 	hlcoord 0, 0

        self.DE = ToText
        # self.PlaceString()
        self.A = [wCurMap]
        self.B = 0x0
        # self.DrawPlayerOrBirdSprite()
        self.HL = wFlyLocationsList
        # 	decoord 18, 0

        # .townMapFlyLoop

        self.A = " "
        # 	ld [de], a

        # Stack operation: push hl
        # Stack operation: push hl
        # 	hlcoord 3, 0

        # 	lb bc, 1, 15

        # self.ClearScreenArea()
        # Stack operation: pop hl
        self.A = [hl]
        self.B = BIRD_BASE_TILE
        # self.DrawPlayerOrBirdSprite()
        # 	hlcoord 3, 0

        self.DE = wNameBuffer
        # self.PlaceString()
        self.C = 15
        # self.DelayFrames()
        # 	hlcoord 18, 0

        # 	ld [hl], "▲"

        # 	hlcoord 19, 0

        # 	ld [hl], "▼"

        # Stack operation: pop hl
        # .inputLoop

        # Stack operation: push hl
        # self.DelayFrame()
        # self.JoypadLowSensitivity()
        # 	ldh a, [hJoy5]

        self.B = self.A
        # Stack operation: pop hl
        self.A = self.A & PAD_A | PAD_B | PAD_UP | PAD_DOWN
        # Jump to z, .inputLoop
        # 	bit B_PAD_A, b

        # Jump to nz, .pressedA
        self.A = SFX_TINK
        # self.PlaySound()
        # 	bit B_PAD_UP, b

        # Jump to nz, .pressedUp
        # 	bit B_PAD_DOWN, b

        # Jump to nz, .pressedDown
        # Jump to .pressedB
        # .pressedA

        self.A = SFX_HEAL_AILMENT
        # self.PlaySound()
        self.A = [hl]
        # 	ld [wDestinationMap], a

        self.HL = wStatusFlags6
        # 	set BIT_FLY_WARP, [hl]

        # 	ASSERT wStatusFlags6 + 1 == wStatusFlags7

        self.HL = (self.HL + 1) & 0xFF
        # 	set BIT_USED_FLY, [hl]

        # .pressedB

        self.A = 0
        # 	ld [wTownMapSpriteBlinkingEnabled], a

        # self.GBPalWhiteOutWithDelay3()
        # Stack operation: pop hl
        # Stack operation: pop af
        # 	ld [hl], a

        return
        # .pressedUp

        # 	decoord 18, 0

        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]
        # Compare A with $ff
        # Jump to z, .wrapToStartOfList
        # Compare A with NOT_VISITED
        # Jump to z, .pressedUp  #  skip past unvisited towns
        # Jump to .townMapFlyLoop
        # .wrapToStartOfList

        self.HL = wFlyLocationsList
        # Jump to .townMapFlyLoop
        # .pressedDown

        # 	decoord 19, 0

        self.HL = (self.HL - 1) & 0xFF
        self.A = [hl]
        # Compare A with $ff
        # Jump to z, .wrapToEndOfList
        # Compare A with NOT_VISITED
        # Jump to z, .pressedDown  #  skip past unvisited towns
        # Jump to .townMapFlyLoop
        # .wrapToEndOfList

        self.HL = wFlyLocationsList + NUM_CITY_MAPS
        # Jump to .pressedDown
        # 

        # LABEL: ToText
        # 	db "To@"

        # 

        # LABEL: BuildFlyLocationsList
        self.HL = wFlyAnimUsingCoordList
        # 	ld [hl], $ff

        self.HL = (self.HL + 1) & 0xFF
        self.A = [wTownVisitedFlag]
        self.E = self.A
        self.A = [wTownVisitedFlag + 1]
        self.D = self.A
        # 	lb bc, 0, NUM_CITY_MAPS

        # .loop

        # 	srl d

        # 	rr e

        self.A = NOT_VISITED
        # Jump to nc, .notVisited
        self.A = self.B  #  store the map number of the town if it has been visited
        # .notVisited

        # 	ld [hl], a

        self.HL = (self.HL + 1) & 0xFF
        self.B = (self.B + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        # 	ld [hl], $ff

        return
        # 

        # LABEL: TownMapUpArrow
        # 	INCBIN "gfx/town_map/up_arrow.1bpp"

        # LABEL: TownMapUpArrowEnd
        # 

        # LABEL: LoadTownMap
        # self.GBPalWhiteOutWithDelay3()
        # self.ClearScreen()
        # self.UpdateSprites()
        # 	hlcoord 0, 0

        self.B = 0x12
        self.C = 0x12
        # self.TextBoxBorder()
        # self.DisableLCD()
        self.HL = WorldMapTileGraphics
        self.DE = vChars2 tile $60
        self.BC = WorldMapTileGraphicsEnd - WorldMapTileGraphics
        self.A = BANK(WorldMapTileGraphics)
        # self.FarCopyData2()
        self.HL = MonNestIcon
        self.DE = vSprites tile $04
        self.BC = MonNestIconEnd - MonNestIcon
        self.A = BANK(MonNestIcon)
        # self.FarCopyDataDouble()
        # 	hlcoord 0, 0

        self.DE = CompressedMap
        # .nextTile

        self.A = [de]
        self.A = self.A & self.A
        # Jump to z, .done
        self.B = self.A
        self.A = self.A & $F
        self.C = self.A
        self.A = self.B
        # 	swap a

        self.A = self.A & $F
        # 	add $60

        # .writeRunLoop

        # 	ld [hli], a

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .writeRunLoop
        self.DE = (self.DE + 1) & 0xFF
        # Jump to .nextTile
        # .done

        # self.EnableLCD()
        self.B = SET_PAL_TOWN_MAP
        # self.RunPaletteCommand()
        # self.Delay3()
        # self.GBPalNormal()
        self.A = 0
        # 	ld [wAnimCounter], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [wTownMapSpriteBlinkingEnabled], a

        return
        # 

        # LABEL: CompressedMap
        # 	INCBIN "gfx/town_map/town_map.rle"

        # 

        # LABEL: ExitTownMap
        # ; clear town map graphics data and load usual graphics data

        self.A = 0
        # 	ld [wTownMapSpriteBlinkingEnabled], a

        # self.GBPalWhiteOut()
        # self.ClearScreen()
        # self.ClearSprites()
        # self.LoadPlayerSpriteGraphics()
        # self.LoadFontTilePatterns()
        # self.UpdateSprites()
        # Jump to RunDefaultPaletteCommand
        # 

        # LABEL: DrawPlayerOrBirdSprite
        # ; a = map number

        # ; b = OAM base tile

        # Stack operation: push af
        self.A = self.B
        # 	ld [wOAMBaseTile], a

        # Stack operation: pop af
        self.DE = wTownMapCoords
        # self.LoadTownMapEntry()
        self.A = [de]
        # Stack operation: push hl
        # self.TownMapCoordsToOAMCoords()
        # self.WritePlayerOrBirdSpriteOAM()
        # Stack operation: pop hl
        self.DE = wNameBuffer
        # .loop

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # Compare A with "@"
        # Jump to nz, .loop
        self.HL = wShadowOAM
        self.DE = wShadowOAMBackup
        self.BC = OAM_COUNT * 4
        # Jump to CopyData
        # 

        # LABEL: DisplayWildLocations
        # 	farcall FindWildLocationsOfMon

        # self.ZeroOutDuplicatesInList()
        self.HL = wShadowOAM
        self.DE = wTownMapCoords
        # .loop

        self.A = [de]
        # Compare A with $ff
        # Jump to z, .exitLoop
        self.A = self.A & self.A
        # Jump to z, .nextEntry
        # Stack operation: push hl
        # self.LoadTownMapEntry()
        # Stack operation: pop hl
        self.A = [de]
        # Compare A with $19  #  Cerulean Cave's coordinates
        # Jump to z, .nextEntry  #  skip Cerulean Cave
        # self.TownMapCoordsToOAMCoords()
        self.A = 0x4  #  nest icon tile no.
        # 	ld [hli], a

        self.A = 0
        # 	ld [hli], a

        # .nextEntry

        self.DE = (self.DE + 1) & 0xFF
        # Jump to .loop
        # .exitLoop

        self.A = self.L
        self.A = self.A & self.A  #  were any OAM entries written?
        # Jump to nz, .drawPlayerSprite
        # ; if no OAM entries were written, print area unknown text

        # 	hlcoord 1, 7

        self.B = 2
        self.C = 15
        # self.TextBoxBorder()
        # 	hlcoord 2, 9

        self.DE = AreaUnknownText
        # self.PlaceString()
        # Jump to .done
        # .drawPlayerSprite

        self.A = [wCurMap]
        self.B = 0x0
        # self.DrawPlayerOrBirdSprite()
        # .done

        self.HL = wShadowOAM
        self.DE = wShadowOAMBackup
        self.BC = OAM_COUNT * 4
        # Jump to CopyData
        # 

        # LABEL: AreaUnknownText
        # 	db " AREA UNKNOWN@"

        # 

        # LABEL: TownMapCoordsToOAMCoords
        # ; in: lower nybble of a = x, upper nybble of a = y

        # ; out: b and [hl] = (y * 8) + 24, c and [hl+1] = (x * 8) + 24

        # Stack operation: push af
        self.A = self.A & $F0
        # 	srl a

        # 	add 24

        self.B = self.A
        # 	ld [hli], a

        # Stack operation: pop af
        self.A = self.A & $F
        # 	swap a

        # 	srl a

        # 	add 24

        self.C = self.A
        # 	ld [hli], a

        return
        # 

        # LABEL: WritePlayerOrBirdSpriteOAM
        self.A = [wOAMBaseTile]
        self.A = self.A & self.A
        self.HL = wShadowOAMSprite36  #  for player sprite
        # Jump to z, WriteTownMapSpriteOAM
        self.HL = wShadowOAMSprite32  #  for bird sprite
        # 

        # LABEL: WriteTownMapSpriteOAM
        # Stack operation: push hl
        # 

        # ; Subtract 4 from c (X coord) and 4 from b (Y coord). However, the carry from c

        # ; is added to b, so the net result is that only 3 is subtracted from b.

        # 	lb hl, -4, -4

        self.HL = (self.HL + BC) & 0xFF
        # 

        self.B = self.H
        self.C = self.L
        # Stack operation: pop hl
        # 

        # LABEL: WriteAsymmetricMonPartySpriteOAM
        # ; Writes 4 OAM blocks for a helix mon party sprite, since it does not have

        # ; a vertical line of symmetry.

        # 	lb de, 2, 2

        # .loop

        # Stack operation: push de
        # Stack operation: push bc
        # .innerLoop

        self.A = self.B
        # 	ld [hli], a

        self.A = self.C
        # 	ld [hli], a

        self.A = [wOAMBaseTile]
        # 	ld [hli], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [wOAMBaseTile], a

        self.A = 0
        # 	ld [hli], a

        self.D = (self.D + 1) & 0xFF
        self.A = 8
        # 	add c

        self.C = self.A
        self.E = (self.E - 1) & 0xFF
        # Jump to nz, .innerLoop
        # Stack operation: pop bc
        # Stack operation: pop de
        self.A = 8
        # 	add b

        self.B = self.A
        self.D = (self.D - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: WriteSymmetricMonPartySpriteOAM
        # ; Writes 4 OAM blocks for a mon party sprite other than a helix. All the

        # ; sprites other than the helix one have a vertical line of symmetry which allows

        # ; the X-flip OAM bit to be used so that only 2 rather than 4 tile patterns are

        # ; needed.

        self.A = 0
        # 	ld [wSymmetricSpriteOAMAttributes], a

        # 	lb de, 2, 2

        # .loop

        # Stack operation: push de
        # Stack operation: push bc
        # .innerLoop

        self.A = self.B
        # 	ld [hli], a ; Y

        self.A = self.C
        # 	ld [hli], a ; X

        self.A = [wOAMBaseTile]
        # 	ld [hli], a ; tile

        self.A = [wSymmetricSpriteOAMAttributes]
        # 	ld [hli], a ; attributes

        # 	xor OAM_XFLIP

        # 	ld [wSymmetricSpriteOAMAttributes], a

        self.D = (self.D + 1) & 0xFF
        self.A = 8
        # 	add c

        self.C = self.A
        self.E = (self.E - 1) & 0xFF
        # Jump to nz, .innerLoop
        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: push hl
        self.HL = wOAMBaseTile
        # 	inc [hl]

        # 	inc [hl]

        # Stack operation: pop hl
        self.A = 8
        # 	add b

        self.B = self.A
        self.D = (self.D - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: ZeroOutDuplicatesInList
        # ; replace duplicate bytes in the list of wild pokemon locations with 0

        self.DE = wBuffer
        # .loop

        self.A = [de]
        self.DE = (self.DE + 1) & 0xFF
        # Compare A with $ff
        # 	ret z

        self.C = self.A
        self.L = self.E
        self.H = self.D
        # .zeroDuplicatesLoop

        self.A = [hl]
        # Compare A with $ff
        # Jump to z, .loop
        # Compare A with c
        # Jump to nz, .skipZeroing
        self.A = 0
        # 	ld [hl], a

        # .skipZeroing

        self.HL = (self.HL + 1) & 0xFF
        # Jump to .zeroDuplicatesLoop
        # 

        # LABEL: LoadTownMapEntry
        # ; in: a = map number

        # ; out: lower nybble of [de] = x, upper nybble of [de] = y, hl = address of name

        # Compare A with FIRST_INDOOR_MAP
        # Jump to c, .external
        self.BC = 4
        self.HL = InternalMapEntries
        # .loop

        # Compare A with [hl]
        # Jump to c, .foundEntry
        self.HL = (self.HL + BC) & 0xFF
        # Jump to .loop
        # .foundEntry

        self.HL = (self.HL + 1) & 0xFF
        # Jump to .readEntry
        # .external

        self.HL = ExternalMapEntries
        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.HL = (self.HL + BC) & 0xFF
        self.HL = (self.HL + BC) & 0xFF
        # .readEntry

        self.A = [hli]
        # 	ld [de], a

        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        return
        # 

        # INCLUDE "data/maps/town_map_entries.asm"

        # 

        # INCLUDE "data/maps/names.asm"

        # 

        # LABEL: MonNestIcon
        # 	INCBIN "gfx/town_map/mon_nest_icon.1bpp"

        # LABEL: MonNestIconEnd
        # 

        # LABEL: TownMapSpriteBlinkingAnimation:
        self.A = [wAnimCounter]
        self.A = (self.A + 1) & 0xFF
        # Compare A with 25
        # Jump to z, .hideSprites
        # Compare A with 50
        # Jump to nz, .done
        # ; show sprites when the counter reaches 50

        self.HL = wShadowOAMBackup
        self.DE = wShadowOAM
        self.BC = (OAM_COUNT - 4) * 4
        # self.CopyData()
        self.A = 0
        # Jump to .done
        # .hideSprites

        self.HL = wShadowOAM
        self.B = OAM_COUNT - 4
        self.DE = 0x4
        # .hideSpritesLoop

        # 	ld [hl], $a0

        self.HL = (self.HL + DE) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .hideSpritesLoop
        self.A = 25
        # .done

        # 	ld [wAnimCounter], a

        # Jump to DelayFrame

