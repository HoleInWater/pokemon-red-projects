class Z80_engine_events_hidden_objects_bookshelves:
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
        # ; prints text for bookshelves in buildings without sign events

        # LABEL: PrintBookshelfText:
        self.A = [wSpritePlayerStateData1FacingDirection]
        # Compare A with SPRITE_FACING_UP
        # Jump to nz, .noMatch
        # ; facing up

        self.A = [wCurMapTileset]
        self.B = self.A
        # 	lda_coord 8, 7

        self.C = self.A
        self.HL = BookshelfTileIDs
        # .loop

        self.A = [hli]
        # Compare A with $ff
        # Jump to z, .noMatch
        # Compare A with b
        # Jump to nz, .nextBookshelfEntry1
        self.A = [hli]
        # Compare A with c
        # Jump to nz, .nextBookshelfEntry2
        self.A = [hl]
        # Stack operation: push af
        # self.EnableAutoTextBoxDrawing()
        # Stack operation: pop af
        # self.PrintPredefTextID()
        self.A = 0
        # 	ldh [hInteractedWithBookshelf], a

        return
        # .nextBookshelfEntry1

        self.HL = (self.HL + 1) & 0xFF
        # .nextBookshelfEntry2

        self.HL = (self.HL + 1) & 0xFF
        # Jump to .loop
        # .noMatch

        self.A = 0xff
        # 	ldh [hInteractedWithBookshelf], a

        # 	farjp PrintCardKeyText

        # 

        # INCLUDE "data/tilesets/bookshelf_tile_ids.asm"


