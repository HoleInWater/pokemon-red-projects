class Z80_engine_overworld_hidden_objects:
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
        # LABEL: IsPlayerOnDungeonWarp:
        self.A = 0
        # 	ld [wWhichDungeonWarp], a

        self.A = [wStatusFlags3]
        # 	bit BIT_ON_DUNGEON_WARP, a

        # 	ret nz

        # self.ArePlayerCoordsInArray()
        # 	ret nc

        self.A = [wCoordIndex]
        # 	ld [wWhichDungeonWarp], a

        self.HL = wStatusFlags3
        # 	set BIT_ON_DUNGEON_WARP, [hl]

        self.HL = wStatusFlags6
        # 	set BIT_DUNGEON_WARP, [hl]

        return
        # 

        # ; if a hidden object was found, stores $00 in [hDidntFindAnyHiddenObject], else stores $ff

        # LABEL: CheckForHiddenObject:
        self.HL = hItemAlreadyFound
        self.A = 0
        # 	ld [hli], a ; [hItemAlreadyFound]

        # 	ld [hli], a ; [hSavedMapTextPtr]

        # 	ld [hli], a ; [hSavedMapTextPtr + 1]

        # 	ld [hl], a  ; [hDidntFindAnyHiddenObject]

        self.DE = 0x0
        self.HL = HiddenObjectMaps
        # .hiddenMapLoop

        self.A = [hli]
        self.B = self.A
        # Compare A with $ff
        # Jump to z, .noMatch
        self.A = [wCurMap]
        # Compare A with b
        # Jump to z, .foundMatchingMap
        self.DE = (self.DE + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        # Jump to .hiddenMapLoop
        # .foundMatchingMap

        self.HL = HiddenObjectPointers
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # Stack operation: push hl
        self.HL = wHiddenObjectFunctionArgument
        self.A = 0
        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hl], a

        # Stack operation: pop hl
        # .hiddenObjectLoop

        self.A = [hli]
        # Compare A with $ff
        # Jump to z, .noMatch
        # 	ld [wHiddenObjectY], a

        self.B = self.A
        self.A = [hli]
        # 	ld [wHiddenObjectX], a

        self.C = self.A
        # self.CheckIfCoordsInFrontOfPlayerMatch()
        # 	ldh a, [hCoordsInFrontOfPlayerMatch]

        self.A = self.A & self.A
        # Jump to z, .foundMatchingObject
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # Stack operation: push hl
        self.HL = wHiddenObjectIndex
        # 	inc [hl]

        # Stack operation: pop hl
        # Jump to .hiddenObjectLoop
        # .foundMatchingObject

        self.A = [hli]
        # 	ld [wHiddenObjectFunctionArgument], a

        self.A = [hli]
        # 	ld [wHiddenObjectFunctionRomBank], a

        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        return
        # .noMatch

        self.A = 0xff
        # 	ldh [hDidntFindAnyHiddenObject], a

        return
        # 

        # ; checks if the coordinates in front of the player's sprite match Y in b and X in c

        # ; [hCoordsInFrontOfPlayerMatch] = $00 if they match, $ff if they don't match

        # LABEL: CheckIfCoordsInFrontOfPlayerMatch
        self.A = [wSpritePlayerStateData1FacingDirection]
        # Compare A with SPRITE_FACING_UP
        # Jump to z, .facingUp
        # Compare A with SPRITE_FACING_LEFT
        # Jump to z, .facingLeft
        # Compare A with SPRITE_FACING_RIGHT
        # Jump to z, .facingRight
        # ; facing down

        self.A = [wYCoord]
        self.A = (self.A + 1) & 0xFF
        # Jump to .upDownCommon
        # .facingUp

        self.A = [wYCoord]
        self.A = (self.A - 1) & 0xFF
        # .upDownCommon

        # Compare A with b
        # Jump to nz, .didNotMatch
        self.A = [wXCoord]
        # Compare A with c
        # Jump to nz, .didNotMatch
        # Jump to .matched
        # .facingLeft

        self.A = [wXCoord]
        self.A = (self.A - 1) & 0xFF
        # Jump to .leftRightCommon
        # .facingRight

        self.A = [wXCoord]
        self.A = (self.A + 1) & 0xFF
        # .leftRightCommon

        # Compare A with c
        # Jump to nz, .didNotMatch
        self.A = [wYCoord]
        # Compare A with b
        # Jump to nz, .didNotMatch
        # .matched

        self.A = 0
        # Jump to .done
        # .didNotMatch

        self.A = 0xff
        # .done

        # 	ldh [hCoordsInFrontOfPlayerMatch], a

        return
        # 

        # INCLUDE "data/events/hidden_objects.asm"


