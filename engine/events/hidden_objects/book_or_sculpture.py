class Z80_engine_events_hidden_objects_book_or_sculpture:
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
        # LABEL: BookOrSculptureText:
        # 	text_asm

        self.HL = PokemonBooksText
        self.A = [wCurMapTileset]
        # Compare A with MANSION  #  Celadon Mansion tileset
        # Jump to nz, .ok
        # 	lda_coord 8, 6

        # Compare A with $38
        # Jump to nz, .ok
        self.HL = DiglettSculptureText
        # .ok

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: PokemonBooksText
        # 	text_far _PokemonBooksText

        # 	text_end

        # 

        # LABEL: DiglettSculptureText
        # 	text_far _DiglettSculptureText

        # 	text_end


