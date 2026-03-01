class Z80_data_tilesets_cut_tree_blocks:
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
        # LABEL: CutTreeBlockSwaps
        # 	; first byte = tileset block containing the cut tree

        # 	; second byte = corresponding tileset block after the cut animation happens

        # 	db $32, $6D

        # 	db $33, $6C

        # 	db $34, $6F

        # 	db $35, $4C

        # 	db $60, $6E

        # 	db $0B, $0A

        # 	db $3C, $35

        # 	db $3F, $35

        # 	db $3D, $36

        # 	db -1 ; end


