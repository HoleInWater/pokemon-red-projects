class Z80_engine_overworld_special_warps:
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
        # LABEL: PrepareForSpecialWarp:
        # self.LoadSpecialWarpData()
        # 	predef LoadTilesetHeader

        self.HL = wStatusFlags6
        # 	bit BIT_FLY_OR_DUNGEON_WARP, [hl]

        # 	res BIT_FLY_OR_DUNGEON_WARP, [hl]

        # Jump to z, .debugNewGameWarp
        self.A = [wDestinationMap]
        # Jump to .next
        # .debugNewGameWarp

        # 	bit BIT_DEBUG_MODE, [hl]

        # Jump to z, .setNewGameMatWarp  #  apply to StartNewGameDebug only
        # self.PrepareNewGameDebug()
        # .setNewGameMatWarp

        # 	; This is called by OakSpeech during StartNewGame and

        # 	; loads the first warp event for the specified map index.

        self.A = PALLET_TOWN
        # .next

        self.B = self.A
        self.A = [wStatusFlags3]
        self.A = self.A & self.A  #  ???
        # Jump to nz, .next2
        self.A = self.B
        # .next2

        self.HL = wStatusFlags6
        # 	bit BIT_DUNGEON_WARP, [hl]

        # 	ret nz

        # 	ld [wLastMap], a

        return
        # 

        # LABEL: LoadSpecialWarpData
        self.A = [wCableClubDestinationMap]
        # Compare A with TRADE_CENTER
        # Jump to nz, .notTradeCenter
        self.HL = TradeCenterPlayerWarp
        # 	ldh a, [hSerialConnectionStatus]

        # Compare A with USING_INTERNAL_CLOCK
        # Jump to z, .copyWarpData
        self.HL = TradeCenterFriendWarp
        # Jump to .copyWarpData
        # .notTradeCenter

        # Compare A with COLOSSEUM
        # Jump to nz, .notColosseum
        self.HL = ColosseumPlayerWarp
        # 	ldh a, [hSerialConnectionStatus]

        # Compare A with USING_INTERNAL_CLOCK
        # Jump to z, .copyWarpData
        self.HL = ColosseumFriendWarp
        # Jump to .copyWarpData
        # .notColosseum

        self.A = [wStatusFlags6]
        # 	bit BIT_DEBUG_MODE, a

        # 	; warp to wLastMap (PALLET_TOWN) for StartNewGameDebug

        # Jump to nz, .notNewGameWarp
        # 	bit BIT_FLY_OR_DUNGEON_WARP, a

        # Jump to nz, .notNewGameWarp
        self.HL = NewGameWarp
        # .copyWarpData

        self.DE = wCurMap
        self.C = 0x7
        # .copyWarpDataLoop

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .copyWarpDataLoop
        self.A = [hli]
        # 	ld [wCurMapTileset], a

        self.A = 0
        # Jump to .done
        # .notNewGameWarp

        self.A = [wLastMap]  #  this value is overwritten before it's ever read
        self.HL = wStatusFlags6
        # 	bit BIT_DUNGEON_WARP, [hl]

        # Jump to nz, .usedDungeonWarp
        # 	bit BIT_ESCAPE_WARP, [hl]

        # 	res BIT_ESCAPE_WARP, [hl]

        # Jump to z, .otherDestination
        self.A = [wLastBlackoutMap]
        # Jump to .usedFlyWarp
        # .usedDungeonWarp

        self.HL = wStatusFlags3
        # 	res BIT_ON_DUNGEON_WARP, [hl]

        self.A = [wDungeonWarpDestinationMap]
        self.B = self.A
        # 	ld [wCurMap], a

        self.A = [wWhichDungeonWarp]
        self.C = self.A
        self.HL = DungeonWarpList
        self.DE = 0
        self.A = 6
        # 	ld [wDungeonWarpDataEntrySize], a

        # .dungeonWarpListLoop

        self.A = [hli]
        # Compare A with b
        # Jump to z, .matchedDungeonWarpDestinationMap
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .nextDungeonWarp
        # .matchedDungeonWarpDestinationMap

        self.A = [hli]
        # Compare A with c
        # Jump to z, .matchedDungeonWarpID
        # .nextDungeonWarp

        self.A = [wDungeonWarpDataEntrySize]
        # 	add e

        self.E = self.A
        # Jump to .dungeonWarpListLoop
        # .matchedDungeonWarpID

        self.HL = DungeonWarpData
        self.HL = (self.HL + DE) & 0xFF
        # Jump to .copyWarpData2
        # .otherDestination

        self.A = [wDestinationMap]
        # .usedFlyWarp

        self.B = self.A
        # 	ld [wCurMap], a

        self.HL = FlyWarpDataPtr
        # .flyWarpDataPtrLoop

        self.A = [hli]
        self.HL = (self.HL + 1) & 0xFF
        # Compare A with b
        # Jump to z, .foundFlyWarpMatch
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .flyWarpDataPtrLoop
        # .foundFlyWarpMatch

        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # .copyWarpData2

        self.DE = wCurrentTileBlockMapViewPointer
        self.C = 0x6
        # .copyWarpDataLoop2

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .copyWarpDataLoop2
        self.A = 0  #  OVERWORLD
        # 	ld [wCurMapTileset], a

        # .done

        # 	ld [wYOffsetSinceLastSpecialWarp], a

        # 	ld [wXOffsetSinceLastSpecialWarp], a

        self.A = -1  #  exclude normal warps
        # 	ld [wDestinationWarpID], a

        return
        # 

        # INCLUDE "data/maps/special_warps.asm"


