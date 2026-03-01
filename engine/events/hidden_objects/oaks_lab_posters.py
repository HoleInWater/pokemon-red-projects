class Z80_engine_events_hidden_objects_oaks_lab_posters:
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
        # LABEL: DisplayOakLabLeftPoster
        # self.EnableAutoTextBoxDrawing()
        # 	tx_pre_jump PushStartText

        # 

        # LABEL: PushStartText:
        # 	text_far _PushStartText

        # 	text_end

        # 

        # LABEL: DisplayOakLabRightPoster
        # self.EnableAutoTextBoxDrawing()
        self.HL = wPokedexOwned
        self.B = wPokedexOwnedEnd - wPokedexOwned
        # self.CountSetBits()
        self.A = [wNumSetBits]
        # Compare A with 2
        # 	tx_pre_id SaveOptionText

        # Jump to c, .ownLessThanTwo
        # 	; own two or more mon

        # 	tx_pre_id StrengthsAndWeaknessesText

        # .ownLessThanTwo

        # Jump to PrintPredefTextID
        # 

        # LABEL: SaveOptionText:
        # 	text_far _SaveOptionText

        # 	text_end

        # 

        # LABEL: StrengthsAndWeaknessesText:
        # 	text_far _StrengthsAndWeaknessesText

        # 	text_end


