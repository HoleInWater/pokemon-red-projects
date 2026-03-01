class Z80_data_tilesets_door_tile_ids:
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
        # LABEL: DoorTileIDPointers
        # 	dbw OVERWORLD,   .OverworldDoorTileIDs

        # 	dbw FOREST,      .ForestDoorTileIDs

        # 	dbw MART,        .MartDoorTileIDs

        # 	dbw HOUSE,       .HouseDoorTileIDs

        # 	dbw FOREST_GATE, .TilesetMuseumDoorTileIDs

        # 	dbw MUSEUM,      .TilesetMuseumDoorTileIDs

        # 	dbw GATE,        .TilesetMuseumDoorTileIDs

        # 	dbw SHIP,        .ShipDoorTileIDs

        # 	dbw LOBBY,       .LobbyDoorTileIDs

        # 	dbw MANSION,     .MansionDoorTileIDs

        # 	dbw LAB,         .LabDoorTileIDs

        # 	dbw FACILITY,    .FacilityDoorTileIDs

        # 	dbw PLATEAU,     .PlateauDoorTileIDs

        # 	db -1 ; end

        # 

        # MACRO door_tiles

        # 	IF _NARG

        # 		db \# ; all args

        # 	ENDC

        # 	db 0 ; end

        # ENDM

        # 

        # LABEL: .OverworldDoorTileIDs
        # 	door_tiles $1B, $58

        # 

        # LABEL: .ForestDoorTileIDs
        # 	door_tiles $3a

        # 

        # LABEL: .MartDoorTileIDs
        # 	door_tiles $5e

        # 

        # LABEL: .HouseDoorTileIDs
        # 	door_tiles $54

        # 

        # LABEL: .TilesetMuseumDoorTileIDs
        # 	door_tiles $3b

        # 

        # LABEL: .ShipDoorTileIDs
        # 	door_tiles $1e

        # 

        # LABEL: .LobbyDoorTileIDs
        # 	door_tiles $1c, $38, $1a

        # 

        # LABEL: .MansionDoorTileIDs
        # 	door_tiles $1a, $1c, $53

        # 

        # LABEL: .LabDoorTileIDs
        # 	door_tiles $34

        # 

        # LABEL: .FacilityDoorTileIDs
        # 	door_tiles $43, $58, $1b

        # 

        # LABEL: .PlateauDoorTileIDs
        # 	door_tiles $3b, $1b


