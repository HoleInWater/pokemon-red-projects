class Z80_engine_gfx_palettes:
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
        # LABEL: _RunPaletteCommand
        # self.GetPredefRegisters()
        self.A = self.B
        # Compare A with SET_PAL_DEFAULT
        # Jump to nz, .not_default
        self.A = [wDefaultPaletteCommand]
        # .not_default

        # Compare A with SET_PAL_PARTY_MENU_HP_BARS
        # Jump to z, UpdatePartyMenuBlkPacket
        self.L = self.A
        self.H = 0
        self.HL = (self.HL + HL) & 0xFF
        self.DE = SetPalFunctions
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        self.DE = SendSGBPackets
        # Stack operation: push de
        # Jump to hl
        # 

        # LABEL: SetPal_BattleBlack
        self.HL = PalPacket_Black
        self.DE = BlkPacket_Battle
        return
        # 

        # ; uses PalPacket_Empty to build a packet based on mon IDs and health color

        # LABEL: SetPal_Battle
        self.HL = PalPacket_Empty
        self.DE = wPalPacket
        self.BC = 0x10
        # self.CopyData()
        self.A = [wPlayerBattleStatus3]
        self.HL = wBattleMonSpecies
        # self.DeterminePaletteID()
        self.B = self.A
        self.A = [wEnemyBattleStatus3]
        self.HL = wEnemyMonSpecies2
        # self.DeterminePaletteID()
        self.C = self.A
        self.HL = wPalPacket + 1
        self.A = [wPlayerHPBarColor]
        # 	add PAL_GREENBAR

        # 	ld [hli], a

        self.HL = (self.HL + 1) & 0xFF
        self.A = [wEnemyHPBarColor]
        # 	add PAL_GREENBAR

        # 	ld [hli], a

        self.HL = (self.HL + 1) & 0xFF
        self.A = self.B
        # 	ld [hli], a

        self.HL = (self.HL + 1) & 0xFF
        self.A = self.C
        # 	ld [hl], a

        self.HL = wPalPacket
        self.DE = BlkPacket_Battle
        self.A = SET_PAL_BATTLE
        # 	ld [wDefaultPaletteCommand], a

        return
        # 

        # LABEL: SetPal_TownMap
        self.HL = PalPacket_TownMap
        self.DE = BlkPacket_WholeScreen
        return
        # 

        # ; uses PalPacket_Empty to build a packet based the mon ID

        # LABEL: SetPal_StatusScreen
        self.HL = PalPacket_Empty
        self.DE = wPalPacket
        self.BC = 0x10
        # self.CopyData()
        self.A = [wCurPartySpecies]
        # Compare A with NUM_POKEMON_INDEXES + 1
        # Jump to c, .pokemon
        self.A = 0x1  #  not pokemon
        # .pokemon

        # self.DeterminePaletteIDOutOfBattle()
        # Stack operation: push af
        self.HL = wPalPacket + 1
        self.A = [wStatusScreenHPBarColor]
        # 	add PAL_GREENBAR

        # 	ld [hli], a

        self.HL = (self.HL + 1) & 0xFF
        # Stack operation: pop af
        # 	ld [hl], a

        self.HL = wPalPacket
        self.DE = BlkPacket_StatusScreen
        return
        # 

        # LABEL: SetPal_PartyMenu
        self.HL = PalPacket_PartyMenu
        self.DE = wPartyMenuBlkPacket
        return
        # 

        # LABEL: SetPal_Pokedex
        self.HL = PalPacket_Pokedex
        self.DE = wPalPacket
        self.BC = 0x10
        # self.CopyData()
        self.A = [wCurPartySpecies]
        # self.DeterminePaletteIDOutOfBattle()
        self.HL = wPalPacket + 3
        # 	ld [hl], a

        self.HL = wPalPacket
        self.DE = BlkPacket_Pokedex
        return
        # 

        # LABEL: SetPal_Slots
        self.HL = PalPacket_Slots
        self.DE = BlkPacket_Slots
        return
        # 

        # LABEL: SetPal_TitleScreen
        self.HL = PalPacket_Titlescreen
        self.DE = BlkPacket_Titlescreen
        return
        # 

        # ; used mostly for menus and the Oak intro

        # LABEL: SetPal_Generic
        self.HL = PalPacket_Generic
        self.DE = BlkPacket_WholeScreen
        return
        # 

        # LABEL: SetPal_NidorinoIntro
        self.HL = PalPacket_NidorinoIntro
        self.DE = BlkPacket_NidorinoIntro
        return
        # 

        # LABEL: SetPal_GameFreakIntro
        self.HL = PalPacket_GameFreakIntro
        self.DE = BlkPacket_GameFreakIntro
        self.A = SET_PAL_GENERIC
        # 	ld [wDefaultPaletteCommand], a

        return
        # 

        # ; uses PalPacket_Empty to build a packet based on the current map

        # LABEL: SetPal_Overworld
        self.HL = PalPacket_Empty
        self.DE = wPalPacket
        self.BC = 0x10
        # self.CopyData()
        self.A = [wCurMapTileset]
        # Compare A with CEMETERY
        # Jump to z, .PokemonTowerOrAgatha
        # Compare A with CAVERN
        # Jump to z, .caveOrBruno
        self.A = [wCurMap]
        # Compare A with FIRST_INDOOR_MAP
        # Jump to c, .townOrRoute
        # Compare A with CERULEAN_CAVE_2F
        # Jump to c, .normalDungeonOrBuilding
        # Compare A with CERULEAN_CAVE_1F + 1
        # Jump to c, .caveOrBruno
        # Compare A with LORELEIS_ROOM
        # Jump to z, .Lorelei
        # Compare A with BRUNOS_ROOM
        # Jump to z, .caveOrBruno
        # .normalDungeonOrBuilding

        self.A = [wLastMap]  #  town or route that current dungeon or building is located
        # .townOrRoute

        # Compare A with NUM_CITY_MAPS
        # Jump to c, .town
        self.A = PAL_ROUTE - 1
        # .town

        self.A = (self.A + 1) & 0xFF  #  a town's palette ID is its map ID + 1
        self.HL = wPalPacket + 1
        # 	ld [hld], a

        self.DE = BlkPacket_WholeScreen
        self.A = SET_PAL_OVERWORLD
        # 	ld [wDefaultPaletteCommand], a

        return
        # .PokemonTowerOrAgatha

        self.A = PAL_GRAYMON - 1
        # Jump to .town
        # .caveOrBruno

        self.A = PAL_CAVE - 1
        # Jump to .town
        # .Lorelei

        self.A = 0
        # Jump to .town
        # 

        # ; used when a Pokemon is the only thing on the screen

        # ; such as evolution, trading and the Hall of Fame

        # LABEL: SetPal_PokemonWholeScreen
        # Stack operation: push bc
        self.HL = PalPacket_Empty
        self.DE = wPalPacket
        self.BC = 0x10
        # self.CopyData()
        # Stack operation: pop bc
        self.A = self.C
        self.A = self.A & self.A
        self.A = PAL_BLACK
        # Jump to nz, .next
        self.A = [wWholeScreenPaletteMonSpecies]
        # self.DeterminePaletteIDOutOfBattle()
        # .next

        # 	ld [wPalPacket + 1], a

        self.HL = wPalPacket
        self.DE = BlkPacket_WholeScreen
        return
        # 

        # LABEL: SetPal_TrainerCard
        self.HL = BlkPacket_TrainerCard
        self.DE = wTrainerCardBlkPacket
        self.BC = 0x40
        # self.CopyData()
        self.DE = BadgeBlkDataLengths
        self.HL = wTrainerCardBlkPacket + 2
        self.A = [wObtainedBadges]
        self.C = NUM_BADGES
        # .badgeLoop

        # 	srl a

        # Stack operation: push af
        # Jump to c, .haveBadge
        # ; The player doesn't have the badge, so zero the badge's blk data.

        # Stack operation: push bc
        self.A = [de]
        self.C = self.A
        self.A = 0
        # .zeroBadgeDataLoop

        # 	ld [hli], a

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .zeroBadgeDataLoop
        # Stack operation: pop bc
        # Jump to .nextBadge
        # .haveBadge

        # ; The player does have the badge, so skip past the badge's blk data.

        self.A = [de]
        # .skipBadgeDataLoop

        self.HL = (self.HL + 1) & 0xFF
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .skipBadgeDataLoop
        # .nextBadge

        # Stack operation: pop af
        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .badgeLoop
        self.HL = PalPacket_TrainerCard
        self.DE = wTrainerCardBlkPacket
        return
        # 

        # LABEL: SetPalFunctions
        # ; entries correspond to SET_PAL_* constants

        # 	dw SetPal_BattleBlack

        # 	dw SetPal_Battle

        # 	dw SetPal_TownMap

        # 	dw SetPal_StatusScreen

        # 	dw SetPal_Pokedex

        # 	dw SetPal_Slots

        # 	dw SetPal_TitleScreen

        # 	dw SetPal_NidorinoIntro

        # 	dw SetPal_Generic

        # 	dw SetPal_Overworld

        # 	dw SetPal_PartyMenu

        # 	dw SetPal_PokemonWholeScreen

        # 	dw SetPal_GameFreakIntro

        # 	dw SetPal_TrainerCard

        # 

        # ; The length of the blk data of each badge on the Trainer Card.

        # ; The Rainbow Badge has 3 entries because of its many colors.

        # LABEL: BadgeBlkDataLengths
        # 	db 6     ; Boulder Badge

        # 	db 6     ; Cascade Badge

        # 	db 6     ; Thunder Badge

        # 	db 6 * 3 ; Rainbow Badge

        # 	db 6     ; Soul Badge

        # 	db 6     ; Marsh Badge

        # 	db 6     ; Volcano Badge

        # 	db 6     ; Earth Badge

        # 

        # LABEL: DeterminePaletteID
        # 	bit TRANSFORMED, a ; a is battle status 3

        self.A = PAL_GRAYMON  #  if the mon has used Transform, use Ditto's palette
        # 	ret nz

        self.A = [hl]
        # LABEL: DeterminePaletteIDOutOfBattle
        # 	ld [wPokedexNum], a

        self.A = self.A & self.A  #  is the mon index 0?
        # Jump to z, .skipDexNumConversion
        # Stack operation: push bc
        # 	predef IndexToPokedex

        # Stack operation: pop bc
        self.A = [wPokedexNum]
        # .skipDexNumConversion

        self.E = self.A
        self.D = 0
        self.HL = MonsterPalettes  #  not just for Pokemon, Trainers use it too
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hl]
        return
        # 

        # LABEL: InitPartyMenuBlkPacket
        self.HL = BlkPacket_PartyMenu
        self.DE = wPartyMenuBlkPacket
        self.BC = 0x30
        # Jump to CopyData
        # 

        # LABEL: UpdatePartyMenuBlkPacket
        # ; Update the blk packet with the palette of the HP bar that is

        # ; specified in [wWhichPartyMenuHPBar].

        self.HL = wPartyMenuHPBarColors
        self.A = [wWhichPartyMenuHPBar]
        self.E = self.A
        self.D = 0
        self.HL = (self.HL + DE) & 0xFF
        self.E = self.L
        self.D = self.H
        self.A = [de]
        self.A = self.A & self.A
        self.E = (1 << 2) | 1  #  green
        # Jump to z, .next
        self.A = (self.A - 1) & 0xFF
        self.E = (2 << 2) | 2  #  yellow
        # Jump to z, .next
        self.E = (3 << 2) | 3  #  red
        # .next

        # Stack operation: push de
        self.HL = wPartyMenuBlkPacket + 8 + 1
        self.BC = 6
        self.A = [wWhichPartyMenuHPBar]
        # self.AddNTimes()
        # Stack operation: pop de
        # 	ld [hl], e

        return
        # 

        # LABEL: SendSGBPacket
        # ;check number of packets

        self.A = [hl]
        self.A = self.A & $07
        # 	ret z

        # ; store number of packets in B

        self.B = self.A
        # .loop2

        # ; save B for later use

        # Stack operation: push bc
        # ; disable ReadJoypad to prevent it from interfering with sending the packet

        self.A = 1
        # 	ldh [hDisableJoypadPolling], a

        # ; send RESET signal (P14=LOW, P15=LOW)

        self.A = 0  #  JOYP_SGB_START
        # 	ldh [rJOYP], a

        # ; set P14=HIGH, P15=HIGH

        self.A = 0xJOYP_SGB_FINIS
        # 	ldh [rJOYP], a

        # ;load length of packets (16 bytes)

        self.B = 16
        # .nextByte

        # ;set bit counter (8 bits per byte)

        self.E = 8
        # ; get next byte in the packet

        self.A = [hli]
        self.D = self.A
        # .nextBit0

        # 	bit 0, d

        # ; if 0th bit is not zero set P14=HIGH, P15=LOW (send bit 1)

        self.A = JOYP_SGB_ONE
        # Jump to nz, .next0
        # ; else (if 0th bit is zero) set P14=LOW, P15=HIGH (send bit 0)

        self.A = JOYP_SGB_ZERO
        # .next0

        # 	ldh [rJOYP], a

        # ; must set P14=HIGH,P15=HIGH between each "pulse"

        self.A = 0xJOYP_SGB_FINIS
        # 	ldh [rJOYP], a

        # ; rotation will put next bit in 0th position (so  we can always use command

        # ; "bit 0, d" to fetch the bit that has to be sent)

        # 	rr d

        # ; decrease bit counter so we know when we have sent all 8 bits of current byte

        self.E = (self.E - 1) & 0xFF
        # Jump to nz, .nextBit0
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .nextByte
        # ; send bit 0 as a "stop bit" (end of parameter data)

        self.A = JOYP_SGB_ZERO
        # 	ldh [rJOYP], a

        # ; set P14=HIGH,P15=HIGH

        self.A = 0xJOYP_SGB_FINIS
        # 	ldh [rJOYP], a

        self.A = 0
        # 	ldh [hDisableJoypadPolling], a

        # ; wait for about 70000 cycles

        # self.Wait7000()
        # ; restore (previously pushed) number of packets

        # Stack operation: pop bc
        self.B = (self.B - 1) & 0xFF
        # ; return if there are no more packets

        # 	ret z

        # ; else send 16 more bytes

        # Jump to .loop2
        # 

        # LABEL: LoadSGB
        self.A = 0
        # 	ld [wOnSGB], a

        # self.CheckSGB()
        # 	ret nc

        self.A = 1
        # 	ld [wOnSGB], a

        self.A = [wOnCGB]
        self.A = self.A & self.A
        # Jump to z, .notCGB
        return
        # .notCGB

        # 	di

        # self.PrepareSuperNintendoVRAMTransfer()
        # 	ei

        self.A = 1
        # 	ld [wCopyingSGBTileData], a

        self.DE = ChrTrnPacket
        self.HL = SGBBorderGraphics
        # self.CopyGfxToSuperNintendoVRAM()
        self.A = 0
        # 	ld [wCopyingSGBTileData], a

        self.DE = PctTrnPacket
        self.HL = BorderPalettes
        # self.CopyGfxToSuperNintendoVRAM()
        self.A = 0
        # 	ld [wCopyingSGBTileData], a

        self.DE = PalTrnPacket
        self.HL = SuperPalettes
        # self.CopyGfxToSuperNintendoVRAM()
        # self.ClearVram()
        self.HL = MaskEnCancelPacket
        # Jump to SendSGBPacket
        # 

        # LABEL: PrepareSuperNintendoVRAMTransfer
        self.HL = .packetPointers
        self.C = 9
        # .loop

        # Stack operation: push bc
        self.A = [hli]
        # Stack operation: push hl
        self.H = [hl]
        self.L = self.A
        # self.SendSGBPacket()
        # Stack operation: pop hl
        self.HL = (self.HL + 1) & 0xFF
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # .packetPointers

        # ; Only the first packet is needed.

        # 	dw MaskEnFreezePacket

        # 	dw DataSndPacket1

        # 	dw DataSndPacket2

        # 	dw DataSndPacket3

        # 	dw DataSndPacket4

        # 	dw DataSndPacket5

        # 	dw DataSndPacket6

        # 	dw DataSndPacket7

        # 	dw DataSndPacket8

        # 

        # LABEL: CheckSGB
        # ; Returns whether the game is running on an SGB in carry.

        self.HL = MltReq2Packet
        # 	di

        # self.SendSGBPacket()
        self.A = 1
        # 	ldh [hDisableJoypadPolling], a

        # 	ei

        # self.Wait7000()
        # 	ldh a, [rJOYP]

        self.A = self.A & JOYP_SGB_MLT_REQ
        # Compare A with JOYP_SGB_MLT_REQ
        # Jump to nz, .isSGB
        self.A = JOYP_SGB_ZERO
        # 	ldh [rJOYP], a

        # 	ldh a, [rJOYP]

        # 	ldh a, [rJOYP]

        # self.Wait7000()
        # self.Wait7000()
        self.A = 0xJOYP_SGB_FINIS
        # 	ldh [rJOYP], a

        # self.Wait7000()
        # self.Wait7000()
        self.A = JOYP_SGB_ONE
        # 	ldh [rJOYP], a

        # 	ldh a, [rJOYP]

        # 	ldh a, [rJOYP]

        # 	ldh a, [rJOYP]

        # 	ldh a, [rJOYP]

        # 	ldh a, [rJOYP]

        # 	ldh a, [rJOYP]

        # self.Wait7000()
        # 	vc_hook Unknown_network_reset

        # self.Wait7000()
        self.A = 0xJOYP_SGB_FINIS
        # 	ldh [rJOYP], a

        # 	ldh a, [rJOYP]

        # 	ldh a, [rJOYP]

        # 	ldh a, [rJOYP]

        # self.Wait7000()
        # self.Wait7000()
        # 	ldh a, [rJOYP]

        self.A = self.A & JOYP_SGB_MLT_REQ
        # Compare A with JOYP_SGB_MLT_REQ
        # Jump to nz, .isSGB
        # self.SendMltReq1Packet()
        self.A = self.A & self.A
        return
        # .isSGB

        # self.SendMltReq1Packet()
        # 	scf

        return
        # 

        # LABEL: SendMltReq1Packet
        self.HL = MltReq1Packet
        # self.SendSGBPacket()
        # Jump to Wait7000
        # 

        # LABEL: CopyGfxToSuperNintendoVRAM
        # 	di

        # Stack operation: push de
        # self.DisableLCD()
        self.A = 0xe4
        # 	ldh [rBGP], a

        self.DE = vChars1
        self.A = [wCopyingSGBTileData]
        self.A = self.A & self.A
        # Jump to z, .notCopyingTileData
        # self.CopySGBBorderTiles()
        # Jump to .next
        # .notCopyingTileData

        self.BC = 256 tiles
        # self.CopyData()
        # .next

        self.HL = vBGMap0
        self.DE = 0xTILEMAP_WIDTH - SCREEN_WIDT
        self.A = 0x80
        self.C = 0x(256 + SCREEN_WIDTH - 1) / SCREEN_WIDT  #  enough rows to fit 256 tiles
        # .loop

        self.B = 0xSCREEN_WIDT
        # .innerLoop

        # 	ld [hli], a

        self.A = (self.A + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .innerLoop
        self.HL = (self.HL + DE) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        self.A = LCDC_DEFAULT
        # 	ldh [rLCDC], a

        # Stack operation: pop hl
        # self.SendSGBPacket()
        self.A = 0
        # 	ldh [rBGP], a

        # 	ei

        return
        # 

        # LABEL: Wait7000
        # ; Each loop takes 9 cycles so this routine actually waits 63000 cycles.

        self.DE = 7000
        # .loop

        # 	nop

        # 	nop

        # 	nop

        self.DE = (self.DE - 1) & 0xFF
        self.A = self.D
        self.A = self.A | self.E
        # Jump to nz, .loop
        return
        # 

        # LABEL: SendSGBPackets
        self.A = [wOnCGB]
        self.A = self.A & self.A
        # Jump to z, .notCGB
        # Stack operation: push de
        # self.InitCGBPalettes()
        # Stack operation: pop hl
        # self.EmptyFunc3()
        return
        # .notCGB

        # Stack operation: push de
        # self.SendSGBPacket()
        # Stack operation: pop hl
        # Jump to SendSGBPacket
        # 

        # LABEL: InitCGBPalettes
        self.A = 0x80  #  index 0 with auto-increment
        # 	ldh [rBGPI], a

        self.HL = (self.HL + 1) & 0xFF
        self.C = 0x20
        # .loop

        self.A = [hli]
        self.HL = (self.HL + 1) & 0xFF
        # 	add a

        # 	add a

        # 	add a

        self.DE = SuperPalettes
        # 	add e

        # Jump to nc, .noCarry
        self.D = (self.D + 1) & 0xFF
        # .noCarry

        self.A = [de]
        # 	ldh [rBGPD], a

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: EmptyFunc3
        return
        # 

        # LABEL: CopySGBBorderTiles
        # ; SGB tile data is stored in a 4BPP planar format.

        # ; Each tile is 32 bytes. The first 16 bytes contain bit planes 1 and 2, while

        # ; the second 16 bytes contain bit planes 3 and 4.

        # ; This function converts 2BPP planar data into this format by mapping

        # ; 2BPP colors 0-3 to 4BPP colors 0-3. 4BPP colors 4-15 are not used.

        self.B = 128
        # .tileLoop

        # ; Copy bit planes 1 and 2 of the tile data.

        self.C = 16
        # .copyLoop

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .copyLoop
        # 

        # ; Zero bit planes 3 and 4.

        self.C = 16
        self.A = 0
        # .zeroLoop

        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .zeroLoop
        # 

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .tileLoop
        return
        # 

        # INCLUDE "data/sgb/sgb_packets.asm"

        # 

        # INCLUDE "data/pokemon/palettes.asm"

        # 

        # INCLUDE "data/sgb/sgb_palettes.asm"

        # 

        # INCLUDE "data/sgb/sgb_border.asm"


