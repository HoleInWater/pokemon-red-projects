class Z80_engine_events_card_key:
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
        # LABEL: PrintCardKeyText
        self.HL = SilphCoMapList
        self.A = [wCurMap]
        self.B = self.A
        # .silphCoMapListLoop

        self.A = [hli]
        # Compare A with -1
        # 	ret z

        # Compare A with b
        # Jump to nz, .silphCoMapListLoop
        # 	predef GetTileAndCoordsInFrontOfPlayer

        self.A = [wTileInFrontOfPlayer]
        # Compare A with $18
        # Jump to z, .cardKeyDoorInFrontOfPlayer
        # Compare A with $24
        # Jump to z, .cardKeyDoorInFrontOfPlayer
        self.B = self.A
        self.A = [wCurMap]
        # Compare A with SILPH_CO_11F
        # 	ret nz

        self.A = self.B
        # Compare A with $5e
        # 	ret nz

        # .cardKeyDoorInFrontOfPlayer

        self.B = CARD_KEY
        # self.IsItemInBag()
        # Jump to z, .noCardKey
        # self.GetCoordsInFrontOfPlayer()
        # Stack operation: push de
        # 	tx_pre_id CardKeySuccessText

        # 	ldh [hTextID], a

        # self.PrintPredefTextID()
        # Stack operation: pop de
        # 	srl d

        self.A = self.D
        self.B = self.A
        # 	ld [wCardKeyDoorY], a

        # 	srl e

        self.A = self.E
        self.C = self.A
        # 	ld [wCardKeyDoorX], a

        self.A = [wCurMap]
        # Compare A with SILPH_CO_11F
        # Jump to nz, .notSilphCo11F
        self.A = 0x3
        # Jump to .replaceCardKeyDoorTileBlock
        # .notSilphCo11F

        self.A = 0xe
        # .replaceCardKeyDoorTileBlock

        # 	ld [wNewTileBlockID], a

        # 	predef ReplaceTileBlock

        self.HL = wCurrentMapScriptFlags
        # 	set BIT_CUR_MAP_LOADED_1, [hl]

        self.A = SFX_GO_INSIDE
        # Jump to PlaySound
        # .noCardKey

        # 	tx_pre_id CardKeyFailText

        # 	ldh [hTextID], a

        # Jump to PrintPredefTextID
        # 

        # INCLUDE "data/events/card_key_maps.asm"

        # 

        # LABEL: CardKeySuccessText:
        # 	text_far _CardKeySuccessText1

        # 	sound_get_item_1

        # 	text_far _CardKeySuccessText2

        # 	text_end

        # 

        # LABEL: CardKeyFailText:
        # 	text_far _CardKeyFailText

        # 	text_end

        # 

        # ; d = Y

        # ; e = X

        # LABEL: GetCoordsInFrontOfPlayer
        self.A = [wYCoord]
        self.D = self.A
        self.A = [wXCoord]
        self.E = self.A
        self.A = [wSpritePlayerStateData1FacingDirection]
        self.A = self.A & self.A
        # Jump to nz, .notFacingDown
        # ; facing down

        self.D = (self.D + 1) & 0xFF
        return
        # .notFacingDown

        # Compare A with SPRITE_FACING_UP
        # Jump to nz, .notFacingUp
        # ; facing up

        self.D = (self.D - 1) & 0xFF
        return
        # .notFacingUp

        # Compare A with SPRITE_FACING_LEFT
        # Jump to nz, .notFacingLeft
        # ; facing left

        self.E = (self.E - 1) & 0xFF
        return
        # .notFacingLeft

        # ; facing right

        self.E = (self.E + 1) & 0xFF
        return

