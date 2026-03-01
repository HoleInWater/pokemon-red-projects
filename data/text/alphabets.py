class Z80_data_text_alphabets:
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
        # LABEL: LowerCaseAlphabet
        # 	db "abcdefghi"

        # 	db "jklmnopqr"

        # 	db "stuvwxyz "

        # LABEL: db "×()
        # 	db "-?!♂♀/<DOT>,<ED>"

        # 	db "UPPER CASE@"

        # 

        # LABEL: UpperCaseAlphabet
        # 	db "ABCDEFGHI"

        # 	db "JKLMNOPQR"

        # 	db "STUVWXYZ "

        # LABEL: db "×()
        # 	db "-?!♂♀/<DOT>,<ED>"

        # 	db "lower case@"


