class Z80_engine_overworld_map_sprites:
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
        # ; Loads tile patterns for map's sprites.

        # ; For outside maps, it loads one of several fixed sets of sprites.

        # ; For inside maps, it loads each sprite picture ID used in the map header.

        # ; This is also called after displaying text because loading

        # ; text tile patterns overwrites half of the sprite tile pattern data.

        # ; Note on notation:

        # ; x#SPRITESTATEDATA1_* and x#SPRITESTATEDATA2_* are used to denote wSpriteStateData1 and

        # ; wSpriteStateData2 sprite slot, respectively, within loops. The X is the loop index.

        # ; If there is an inner loop, Y is the inner loop index, i.e. y#SPRITESTATEDATA1_* and

        # ; y#SPRITESTATEDATA2_* denote fields of the sprite slots iterated over in the inner loop.

        # LABEL: InitMapSprites:
        # self.InitOutsideMapSprites()
        # 	ret c ; return if the map is an outside map (already handled by above call)

        # ; if the map is an inside map (i.e. mapID >= FIRST_INDOOR_MAP)

        self.HL = wSpritePlayerStateData1PictureID
        self.DE = wSpritePlayerStateData2PictureID
        # ; Loop to copy picture IDs from [x#SPRITESTATEDATA1_PICTUREID]

        # ; to [x#SPRITESTATEDATA2_PICTUREID] for LoadMapSpriteTilePatterns.

        # .copyPictureIDLoop

        self.A = [hl]  #  a = [x#SPRITESTATEDATA1_PICTUREID]
        # 	ld [de], a ; [x#SPRITESTATEDATA2_PICTUREID] = a

        self.A = 0xSPRITESTATEDATA1_LENGT
        # 	add e

        self.E = self.A
        self.A = 0xSPRITESTATEDATA1_LENGT
        # 	add l

        self.L = self.A
        # Jump to nz, .copyPictureIDLoop
        # 

        # ; This is used for both inside and outside maps, since it is called by

        # ; InitOutsideMapSprites.

        # ; Loads tile pattern data for sprites into VRAM.

        # LABEL: LoadMapSpriteTilePatterns
        self.A = [wNumSprites]
        self.A = self.A & self.A  #  are there any sprites?
        # Jump to nz, .spritesExist
        return
        # .spritesExist

        self.C = self.A  #  c = [wNumSprites]
        self.B = NUM_SPRITESTATEDATA_STRUCTS
        self.HL = wSpritePlayerStateData2PictureID
        self.A = 0
        # 	ldh [hFourTileSpriteCount], a

        # ; Loop to copy picture IDs from [x#SPRITESTATEDATA2_PICTUREID]

        # ; to [x#SPRITESTATEDATA2_IMAGEBASEOFFSET].

        # .copyPictureIDLoop

        self.A = [hli]  #  a = [x#SPRITESTATEDATA2_PICTUREID]
        # 	ld [hld], a ; [x#SPRITESTATEDATA2_IMAGEBASEOFFSET] = a

        self.A = self.L
        # 	add SPRITESTATEDATA1_LENGTH

        self.L = self.A
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .copyPictureIDLoop
        self.HL = wSprite01StateData2ImageBaseOffset
        # .loadTilePatternLoop

        self.DE = wSprite01StateData2PictureID
        # ; Check if the current picture ID has already had its tile patterns loaded.

        # ; This done by looping through the previous sprite slots and seeing if any of

        # ; their picture ID's match that of the current sprite slot.

        # .checkIfAlreadyLoadedLoop

        self.A = self.E
        self.A = self.A & $F0
        self.B = self.A  #  b = offset of the wSpriteStateData2 sprite slot being checked against
        self.A = self.L
        self.A = self.A & $F0  #  a = offset of current wSpriteStateData2 sprite slot
        # Compare A with b  #  done checking all previous sprite slots?
        # Jump to z, .notAlreadyLoaded
        self.A = [de]  #  picture ID of the wSpriteStateData2 sprite slot being checked against
        # Compare A with [hl]  #  do the picture ID's match?
        # Jump to z, .alreadyLoaded
        self.A = self.E
        # 	add SPRITESTATEDATA1_LENGTH

        self.E = self.A
        # Jump to .checkIfAlreadyLoadedLoop
        # .notAlreadyLoaded

        self.DE = wSpritePlayerStateData2ImageBaseOffset
        self.B = 1
        # ; loop to find the highest tile pattern VRAM slot (among the first 10 slots) used by a previous sprite slot

        # ; this is done in order to find the first free VRAM slot available

        # .findNextVRAMSlotLoop

        self.A = self.E
        # 	add SPRITESTATEDATA1_LENGTH

        self.E = self.A
        self.A = self.L
        # Compare A with e  #  reached current slot?
        # Jump to z, .foundNextVRAMSlot
        self.A = [de]  #  y#SPRITESTATEDATA2_IMAGEBASEOFFSET
        # Compare A with 11  #  is it one of the first 10 slots?
        # Jump to nc, .findNextVRAMSlotLoop
        # Compare A with b  #  compare the slot being checked to the current max
        # Jump to c, .findNextVRAMSlotLoop  #  if the slot being checked is less than the current max
        # ; if the slot being checked is greater than or equal to the current max

        self.B = self.A  #  store new max VRAM slot
        # Jump to .findNextVRAMSlotLoop
        # .foundNextVRAMSlot

        self.B = (self.B + 1) & 0xFF  #  increment previous max value to get next VRAM tile pattern slot
        self.A = self.B  #  a = next VRAM tile pattern slot
        # Stack operation: push af
        self.A = [hl]  #  [x#SPRITESTATEDATA2_IMAGEBASEOFFSET]
        self.B = self.A  #  b = current sprite picture ID
        # Compare A with FIRST_STILL_SPRITE  #  is it a 4-tile sprite?
        # Jump to c, .notFourTileSprite
        # Stack operation: pop af
        # 	ldh a, [hFourTileSpriteCount]

        # 	add 11

        # Jump to .storeVRAMSlot
        # .notFourTileSprite

        # Stack operation: pop af
        # .storeVRAMSlot

        # 	ld [hl], a ; store VRAM slot at [x#SPRITESTATEDATA2_IMAGEBASEOFFSET]

        # 	ldh [hVRAMSlot], a ; used to determine if it's 4-tile sprite later

        self.A = self.B  #  a = current sprite picture ID
        self.A = (self.A - 1) & 0xFF
        # 	add a

        # 	add a

        # Stack operation: push bc
        # Stack operation: push hl
        self.HL = SpriteSheetPointerTable
        # Jump to nc, .noCarry
        self.H = (self.H + 1) & 0xFF
        # .noCarry

        # 	add l

        self.L = self.A
        # Jump to nc, .noCarry2
        self.H = (self.H + 1) & 0xFF
        # .noCarry2

        # Stack operation: push hl
        # self.ReadSpriteSheetData()
        # Stack operation: push af
        # Stack operation: push de
        # Stack operation: push bc
        self.HL = vNPCSprites  #  VRAM base address
        self.BC = 12 tiles  #  number of bytes per VRAM slot
        # 	ldh a, [hVRAMSlot]

        # Compare A with 11  #  is it a 4-tile sprite?
        # Jump to nc, .fourTileSpriteVRAMAddr
        self.D = self.A
        self.D = (self.D - 1) & 0xFF
        # ; hl = vSprites + [hVRAMSlot] * 12 tiles

        # .calculateVRAMAddrLoop

        self.HL = (self.HL + BC) & 0xFF
        self.D = (self.D - 1) & 0xFF
        # Jump to nz, .calculateVRAMAddrLoop
        # Jump to .loadStillTilePattern
        # .fourTileSpriteVRAMAddr

        self.HL = vSprites tile $7c  #  address for second 4-tile sprite
        # 	ldh a, [hFourTileSpriteCount]

        self.A = self.A & self.A
        # Jump to nz, .loadStillTilePattern
        # ; if it's the first 4-tile sprite

        self.HL = vSprites tile $78  #  address for first 4-tile sprite
        self.A = (self.A + 1) & 0xFF
        # 	ldh [hFourTileSpriteCount], a

        # .loadStillTilePattern

        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop af
        # Stack operation: push hl
        # Stack operation: push hl
        self.H = self.D
        self.L = self.E
        # Stack operation: pop de
        self.B = self.A
        self.A = [wFontLoaded]
        # 	bit BIT_FONT_LOADED, a ; reloading upper half of tile patterns after displaying text?

        # Jump to nz, .skipFirstLoad  #  if so, skip loading data into the lower half
        self.A = self.B
        self.B = 0
        # self.FarCopyData2()  #  load tile pattern data for sprite when standing still
        # .skipFirstLoad

        # Stack operation: pop de
        # Stack operation: pop hl
        # 	ldh a, [hVRAMSlot]

        # Compare A with 11  #  is it a 4-tile sprite?
        # Jump to nc, .skipSecondLoad  #  if so, there is no second block
        # Stack operation: push de
        # self.ReadSpriteSheetData()
        # Stack operation: push af
        self.A = 0xc0
        # 	add e

        self.E = self.A
        # Jump to nc, .noCarry3
        self.D = (self.D + 1) & 0xFF
        # .noCarry3

        self.A = [wFontLoaded]
        # 	bit BIT_FONT_LOADED, a ; reloading upper half of tile patterns after displaying text?

        # Jump to nz, .loadWhileLCDOn
        # Stack operation: pop af
        # Stack operation: pop hl
        # 	set 3, h ; add $800 ($80 tiles) to hl (1 << 3 == $8)

        # Stack operation: push hl
        self.H = self.D
        self.L = self.E
        # Stack operation: pop de
        # self.FarCopyData2()  #  load tile pattern data for sprite when walking
        # Jump to .skipSecondLoad
        # ; When reloading the upper half of tile patterns after displaying text, the LCD

        # ; will be on, so CopyVideoData (which writes to VRAM only during V-blank) must

        # ; be used instead of FarCopyData2.

        # .loadWhileLCDOn

        # Stack operation: pop af
        # Stack operation: pop hl
        # 	set 3, h ; add $800 ($80 tiles) to hl (1 << 3 == $8)

        self.B = self.A
        # 	swap c

        # self.CopyVideoData()  #  load tile pattern data for sprite when walking
        # .skipSecondLoad

        # Stack operation: pop hl
        # Stack operation: pop bc
        # Jump to .nextSpriteSlot
        # .alreadyLoaded ; if the current picture ID has already had its tile patterns loaded

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]  #  a = [y#SPRITESTATEDATA2_IMAGEBASEOFFSET]
        # 	ld [hl], a ; [x#SPRITESTATEDATA2_IMAGEBASEOFFSET] = a

        # .nextSpriteSlot

        self.A = self.L
        # 	add SPRITESTATEDATA2_LENGTH

        self.L = self.A
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loadTilePatternLoop
        self.HL = wSpritePlayerStateData2PictureID
        self.B = NUM_SPRITESTATEDATA_STRUCTS
        # ; the pictures IDs stored at [x#SPRITESTATEDATA2_PICTUREID] are no longer needed,

        # ; so zero them

        # .zeroStoredPictureIDLoop

        self.A = 0
        # 	ld [hl], a ; [x#SPRITESTATEDATA2_PICTUREID]

        self.A = 0xSPRITESTATEDATA2_LENGT
        # 	add l

        self.L = self.A
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .zeroStoredPictureIDLoop
        return
        # 

        # ; reads data from SpriteSheetPointerTable

        # ; INPUT:

        # ; hl = address of sprite sheet entry

        # ; OUTPUT:

        # ; de = pointer to sprite sheet

        # ; bc = length in bytes

        # ; a = ROM bank

        # LABEL: ReadSpriteSheetData
        self.A = [hli]
        self.E = self.A
        self.A = [hli]
        self.D = self.A
        self.A = [hli]
        self.C = self.A
        self.A = 0
        self.B = self.A
        self.A = [hli]
        return
        # 

        # ; Loads sprite set for outside maps (cities and routes) and sets VRAM slots.

        # ; sets carry if the map is a city or route, unsets carry if not

        # LABEL: InitOutsideMapSprites
        self.A = [wCurMap]
        # Compare A with FIRST_INDOOR_MAP  #  is the map a city or a route?
        # 	ret nc ; if not, return

        self.HL = MapSpriteSets
        # 	add l

        self.L = self.A
        # Jump to nc, .noCarry
        self.H = (self.H + 1) & 0xFF
        # .noCarry

        self.A = [hl]  #  a = spriteSetID
        # Compare A with FIRST_SPLIT_SET - 1  #  does the map have 2 sprite sets?
        # self.nc, GetSplitMapSpriteSetID()  #  if so, choose the appropriate one
        self.B = self.A  #  b = spriteSetID
        self.A = [wFontLoaded]
        # 	bit BIT_FONT_LOADED, a ; reloading upper half of tile patterns after displaying text?

        # Jump to nz, .loadSpriteSet  #  if so, forcibly reload the sprite set
        self.A = [wSpriteSetID]
        # Compare A with b  #  has the sprite set ID changed?
        # Jump to z, .skipLoadingSpriteSet  #  if not, don't load it again
        # .loadSpriteSet

        self.A = self.B
        # 	ld [wSpriteSetID], a

        self.A = (self.A - 1) & 0xFF
        self.B = self.A
        # 	sla a

        self.C = self.A
        # 	sla a

        # 	sla a

        # 	add c

        # 	add b ; a = (spriteSetID - 1) * SPRITE_SET_LENGTH

        self.DE = SpriteSets
        # ; add a to de to get offset of sprite set

        # 	add e

        self.E = self.A
        # Jump to nc, .noCarry2
        self.D = (self.D + 1) & 0xFF
        # .noCarry2

        self.HL = wSpritePlayerStateData2PictureID
        self.A = SPRITE_RED
        # 	ld [hl], a

        self.BC = wSpriteSet
        # ; Load the sprite set into RAM.

        # ; This loop also fills [x#SPRITESTATEDATA2_PICTUREID] where X is from $0 to $A

        # ; with picture IDs. This is done so that LoadMapSpriteTilePatterns will

        # ; load tile patterns for all sprite pictures in the sprite set.

        # .loadSpriteSetLoop

        self.A = 0xSPRITESTATEDATA2_LENGT
        # 	add l

        self.L = self.A
        self.A = [de]  #  sprite picture ID from sprite set
        # 	ld [hl], a ; [x#SPRITESTATEDATA2_PICTUREID]

        # 	ld [bc], a

        self.DE = (self.DE + 1) & 0xFF
        self.BC = (self.BC + 1) & 0xFF
        self.A = self.L
        # Compare A with 11 * SPRITESTATEDATA2_LENGTH + SPRITESTATEDATA2_PICTUREID  #  reached 11th sprite slot?
        # Jump to nz, .loadSpriteSetLoop
        self.B = 4  #  4 remaining sprite slots
        # .zeroRemainingSlotsLoop ; loop to zero the picture ID's of the remaining sprite slots

        self.A = 0xSPRITESTATEDATA2_LENGT
        # 	add l

        self.L = self.A
        self.A = 0
        # 	ld [hl], a ; [x#SPRITESTATEDATA2_PICTUREID]

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .zeroRemainingSlotsLoop
        self.A = [wNumSprites]
        # Stack operation: push af  #  save number of sprites
        self.A = 0xSPRITE_SET_LENGT  #  11 sprites in sprite set
        # 	ld [wNumSprites], a

        # self.LoadMapSpriteTilePatterns()
        # Stack operation: pop af
        # 	ld [wNumSprites], a ; restore number of sprites

        self.HL = wSprite01StateData2ImageBaseOffset
        self.B = NUM_SPRITESTATEDATA_STRUCTS - 1
        # ; The VRAM tile pattern slots that LoadMapSpriteTilePatterns set are in the

        # ; order of the map's sprite set, not the order of the actual sprites loaded

        # ; for the current map. So, they are not needed and are zeroed by this loop.

        # .zeroVRAMSlotsLoop

        self.A = 0
        # 	ld [hl], a ; [x#SPRITESTATEDATA2_IMAGEBASEOFFSET]

        self.A = 0xSPRITESTATEDATA2_LENGT
        # 	add l

        self.L = self.A
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .zeroVRAMSlotsLoop
        # .skipLoadingSpriteSet

        self.HL = wSprite01StateData1
        # ; This loop stores the correct VRAM tile pattern slots according the sprite

        # ; data from the map's header. Since the VRAM tile pattern slots are filled in

        # ; the order of the sprite set, in order to find the VRAM tile pattern slot

        # ; for a sprite slot, the picture ID for the sprite is looked up within the

        # ; sprite set. The index of the picture ID within the sprite set plus one

        # ; (since the Red sprite always has the first VRAM tile pattern slot) is the

        # ; VRAM tile pattern slot.

        # .storeVRAMSlotsLoop

        self.C = 0
        self.A = [hl]  #  [x#SPRITESTATEDATA1_PICTUREID] (zero if sprite slot is not used)
        self.A = self.A & self.A  #  is the sprite slot used?
        # Jump to z, .skipGettingPictureIndex  #  if the sprite slot is not used
        self.B = self.A  #  b = picture ID
        self.DE = wSpriteSet
        # ; Loop to find the index of the sprite's picture ID within the sprite set.

        # .getPictureIndexLoop

        self.C = (self.C + 1) & 0xFF
        self.A = [de]
        self.DE = (self.DE + 1) & 0xFF
        # Compare A with b  #  does the picture ID match?
        # Jump to nz, .getPictureIndexLoop
        self.C = (self.C + 1) & 0xFF
        # .skipGettingPictureIndex

        # Stack operation: push hl
        self.H = (self.H + 1) & 0xFF  #  HIGH(wSpriteStateData2)
        self.A = SPRITESTATEDATA2_IMAGEBASEOFFSET - SPRITESTATEDATA1_PICTUREID
        # 	add l

        self.L = self.A
        self.A = self.C  #  a = VRAM slot (zero if sprite slot is not used)
        # 	ld [hl], a ; [x#SPRITESTATEDATA2_IMAGEBASEOFFSET]

        # Stack operation: pop hl
        self.A = 0xSPRITESTATEDATA1_LENGT
        # 	add l

        self.L = self.A
        self.A = self.A & self.A
        # Jump to nz, .storeVRAMSlotsLoop
        # 	scf

        return
        # 

        # ; Chooses the correct sprite set ID depending on the player's position within

        # ; the map for maps with two sprite sets.

        # LABEL: GetSplitMapSpriteSetID
        # Compare A with SPLITSET_ROUTE_20
        # Jump to z, .route20
        self.HL = SplitMapSpriteSets
        self.A = self.A & $0F
        self.A = (self.A - 1) & 0xFF
        # 	sla a

        # 	sla a

        # 	add l

        self.L = self.A
        # Jump to nc, .noCarry
        self.H = (self.H + 1) & 0xFF
        # .noCarry

        self.A = [hli]  #  whether the map is split EAST_WEST or NORTH_SOUTH
        # Compare A with EAST_WEST
        self.A = [hli]  #  position of dividing line
        self.B = self.A
        # Jump to z, .eastWestDivide
        # .northSouthDivide

        self.A = [wYCoord]
        # Jump to .compareCoord
        # .eastWestDivide

        self.A = [wXCoord]
        # .compareCoord

        # Compare A with b
        # Jump to c, .loadSpriteSetID
        # ; if in the east side or south side

        self.HL = (self.HL + 1) & 0xFF
        # .loadSpriteSetID

        self.A = [hl]
        return
        # ; Uses sprite set SPRITESET_PALLET_VIRIDIAN for west side and SPRITESET_FUCHSIA for east side.

        # ; Route 20 is a special case because the two map sections have a more complex

        # ; shape instead of the map simply being split horizontally or vertically.

        # .route20

        self.HL = wXCoord
        # 	; Use SPRITESET_PALLET_VIRIDIAN if X < 43

        self.A = [hl]
        # Compare A with 43
        self.A = SPRITESET_PALLET_VIRIDIAN
        # 	ret c

        # 	; Use SPRITESET_FUCHSIA if X >= 62.

        self.A = [hl]
        # Compare A with 62
        self.A = SPRITESET_FUCHSIA
        # 	ret nc

        # 	; If 55 <= X < 62, split Y at 8; else 43 <= X < 55, so split Y at 13

        self.A = [hl]
        # Compare A with 55
        self.B = 8
        # Jump to nc, .next
        self.B = 13
        # .next

        # 	; Use SPRITESET_FUCHSIA if Y < split; else use SPRITESET_PALLET_VIRIDIAN

        self.A = [wYCoord]
        # Compare A with b
        self.A = SPRITESET_FUCHSIA
        # 	ret c

        self.A = SPRITESET_PALLET_VIRIDIAN
        return
        # 

        # INCLUDE "data/maps/sprite_sets.asm"

        # 

        # INCLUDE "data/sprites/sprites.asm"


