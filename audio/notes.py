class Z80_audio_notes:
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
        # ; This file is INCLUDEd three times, once in each audio engine.

        # 

        # 	table_width 2

        # 	dw $F82C ; C_

        # 	dw $F89D ; C#

        # 	dw $F907 ; D_

        # 	dw $F96B ; D#

        # 	dw $F9CA ; E_

        # 	dw $FA23 ; F_

        # 	dw $FA77 ; F#

        # 	dw $FAC7 ; G_

        # 	dw $FB12 ; G#

        # 	dw $FB58 ; A_

        # 	dw $FB9B ; A#

        # 	dw $FBDA ; B_

        # 	assert_table_length NUM_NOTES


