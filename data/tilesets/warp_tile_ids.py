class Z80_data_tilesets_warp_tile_ids:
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
        # LABEL: WarpTileIDPointers
        # 	table_width 2

        # 	dw .OverworldWarpTileIDs

        # 	dw .RedsHouse1WarpTileIDs

        # 	dw .MartWarpTileIDs

        # 	dw .ForestWarpTileIDs

        # 	dw .RedsHouse2WarpTileIDs

        # 	dw .DojoWarpTileIDs

        # 	dw .PokecenterWarpTileIDs

        # 	dw .GymWarpTileIDs

        # 	dw .HouseWarpTileIDs

        # 	dw .ForestGateWarpTileIDs

        # 	dw .MuseumWarpTileIDs

        # 	dw .UndergroundWarpTileIDs

        # 	dw .GateWarpTileIDs

        # 	dw .ShipWarpTileIDs

        # 	dw .ShipPortWarpTileIDs

        # 	dw .CemeteryWarpTileIDs

        # 	dw .InteriorWarpTileIDs

        # 	dw .CavernWarpTileIDs

        # 	dw .LobbyWarpTileIDs

        # 	dw .MansionWarpTileIDs

        # 	dw .LabWarpTileIDs

        # 	dw .ClubWarpTileIDs

        # 	dw .FacilityWarpTileIDs

        # 	dw .PlateauWarpTileIDs

        # 	assert_table_length NUM_TILESETS

        # 

        # MACRO warp_tiles

        # 	IF _NARG

        # 		db \# ; all args

        # 	ENDC

        # 	db -1 ; end

        # ENDM

        # 

        # LABEL: .OverworldWarpTileIDs
        # 	warp_tiles $1B, $58

        # 

        # LABEL: .ForestGateWarpTileIDs
        # LABEL: .MuseumWarpTileIDs
        # LABEL: .GateWarpTileIDs
        # 	db $3B

        # 	; fallthrough

        # LABEL: .RedsHouse1WarpTileIDs
        # LABEL: .RedsHouse2WarpTileIDs
        # 	warp_tiles $1A, $1C

        # 

        # LABEL: .MartWarpTileIDs
        # LABEL: .PokecenterWarpTileIDs
        # 	warp_tiles $5E

        # 

        # LABEL: .ForestWarpTileIDs
        # 	warp_tiles $5A, $5C, $3A

        # 

        # LABEL: .DojoWarpTileIDs
        # LABEL: .GymWarpTileIDs
        # 	warp_tiles $4A

        # 

        # LABEL: .HouseWarpTileIDs
        # 	warp_tiles $54, $5C, $32

        # 

        # LABEL: .ShipWarpTileIDs
        # 	warp_tiles $37, $39, $1E, $4A

        # 

        # LABEL: .InteriorWarpTileIDs
        # 	warp_tiles $15, $55, $04

        # 

        # LABEL: .CavernWarpTileIDs
        # 	warp_tiles $18, $1A, $22

        # 

        # LABEL: .LobbyWarpTileIDs
        # 	warp_tiles $1A, $1C, $38

        # 

        # LABEL: .MansionWarpTileIDs
        # 	warp_tiles $1A, $1C, $53

        # 

        # LABEL: .LabWarpTileIDs
        # 	warp_tiles $34

        # 

        # LABEL: .FacilityWarpTileIDs
        # 	db $43, $58, $20

        # 	; fallthrough

        # LABEL: .CemeteryWarpTileIDs
        # 	db $1B

        # 	; fallthrough

        # LABEL: .UndergroundWarpTileIDs
        # 	warp_tiles $13

        # 

        # LABEL: .PlateauWarpTileIDs
        # 	db $1B, $3B

        # 	; fallthrough

        # LABEL: .ShipPortWarpTileIDs
        # LABEL: .ClubWarpTileIDs
        # 	warp_tiles ; end


