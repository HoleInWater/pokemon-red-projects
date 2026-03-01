class Z80_data_tilesets_spinner_tiles:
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
        # MACRO spinner

        # ; \1: source

        # ; \2: offset (BANK() chokes on literals)

        # ; \3: dest

        # 	dw \1 tile \2

        # 	db 1

        # 	db BANK(\1)

        # 	dw vTileset tile \3

        # ENDM

        # 

        # LABEL: FacilitySpinnerArrows
        # 	spinner SpinnerArrowAnimTiles, 0,   $20

        # 	spinner SpinnerArrowAnimTiles, 1,   $21

        # 	spinner SpinnerArrowAnimTiles, 2,   $30

        # 	spinner SpinnerArrowAnimTiles, 3,   $31

        # 	spinner Facility_GFX,          $20, $20

        # 	spinner Facility_GFX,          $21, $21

        # 	spinner Facility_GFX,          $30, $30

        # 	spinner Facility_GFX,          $31, $31

        # 

        # LABEL: GymSpinnerArrows
        # 	spinner SpinnerArrowAnimTiles, 1,   $3c

        # 	spinner SpinnerArrowAnimTiles, 3,   $3d

        # 	spinner SpinnerArrowAnimTiles, 0,   $4c

        # 	spinner SpinnerArrowAnimTiles, 2,   $4d

        # 	spinner Gym_GFX,               $3c, $3c

        # 	spinner Gym_GFX,               $3d, $3d

        # 	spinner Gym_GFX,               $4c, $4c

        # 	spinner Gym_GFX,               $4d, $4d


