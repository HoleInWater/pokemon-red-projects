class Z80_engine_battle_wild_encounters:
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
        # ; try to initiate a wild pokemon encounter

        # ; returns success in Z

        # LABEL: TryDoWildEncounter
        self.A = [wNPCMovementScriptPointerTableNum]
        self.A = self.A & self.A
        # 	ret nz

        self.A = [wMovementFlags]
        self.A = self.A & self.A  #  is player exiting a door, jumping over a ledge, or fishing?
        # 	ret nz

        # 	callfar IsPlayerStandingOnDoorTileOrWarpTile

        # Jump to nc, .notStandingOnDoorOrWarpTile
        # .CantEncounter

        self.A = 0x1
        self.A = self.A & self.A
        return
        # .notStandingOnDoorOrWarpTile

        # 	callfar IsPlayerJustOutsideMap

        # Jump to z, .CantEncounter
        self.A = [wRepelRemainingSteps]
        self.A = self.A & self.A
        # Jump to z, .next
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .lastRepelStep
        # 	ld [wRepelRemainingSteps], a

        # .next

        # ; determine if wild pokemon can appear in the half-block we're standing in

        # ; is the bottom right tile (9,9) of the half-block we're standing in a grass/water tile?

        # 	hlcoord 9, 9

        self.C = [hl]
        self.A = [wGrassTile]
        # Compare A with c
        self.A = [wGrassRate]
        # Jump to z, .CanEncounter
        self.A = 0x14  #  in all tilesets with a water tile, this is its id
        # Compare A with c
        self.A = [wWaterRate]
        # Jump to z, .CanEncounter
        # ; even if not in grass/water, standing anywhere we can encounter pokemon

        # ; so long as the map is "indoor" and has wild pokemon defined.

        # ; ...as long as it's not Viridian Forest or Safari Zone.

        self.A = [wCurMap]
        # Compare A with FIRST_INDOOR_MAP  #  is this an indoor map?
        # Jump to c, .CantEncounter2
        self.A = [wCurMapTileset]
        # Compare A with FOREST  #  Viridian Forest/Safari Zone
        # Jump to z, .CantEncounter2
        self.A = [wGrassRate]
        # .CanEncounter

        # ; compare encounter chance with a random number to determine if there will be an encounter

        self.B = self.A
        # 	ldh a, [hRandomAdd]

        # Compare A with b
        # Jump to nc, .CantEncounter2
        # 	ldh a, [hRandomSub]

        self.B = self.A
        self.HL = WildMonEncounterSlotChances
        # .determineEncounterSlot

        self.A = [hli]
        # Compare A with b
        # Jump to nc, .gotEncounterSlot
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .determineEncounterSlot
        # .gotEncounterSlot

        # ; determine which wild pokemon (grass or water) can appear in the half-block we're standing in

        self.C = [hl]
        self.HL = wGrassMons
        # 	lda_coord 8, 9

        # Compare A with $14  #  is the bottom left tile (8,9) of the half-block we're standing in a water tile?
        # Jump to nz, .gotWildEncounterType  #  else, it's treated as a grass tile by default
        self.HL = wWaterMons
        # ; since the bottom right tile of a "left shore" half-block is $14 but the bottom left tile is not,

        # ; "left shore" half-blocks (such as the one in the east coast of Cinnabar) load grass encounters.

        # .gotWildEncounterType

        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        # 	ld [wCurEnemyLevel], a

        self.A = [hl]
        # 	ld [wCurPartySpecies], a

        # 	ld [wEnemyMonSpecies2], a

        self.A = [wRepelRemainingSteps]
        self.A = self.A & self.A
        # Jump to z, .willEncounter
        self.A = [wPartyMon1Level]
        self.B = self.A
        self.A = [wCurEnemyLevel]
        # Compare A with b
        # Jump to c, .CantEncounter2  #  repel prevents encounters if the leading party mon's level is higher than the wild mon
        # Jump to .willEncounter
        # .lastRepelStep

        # 	ld [wRepelRemainingSteps], a

        self.A = TEXT_REPEL_WORE_OFF
        # 	ldh [hTextID], a

        # self.EnableAutoTextBoxDrawing()
        # self.DisplayTextID()
        # .CantEncounter2

        self.A = 0x1
        self.A = self.A & self.A
        return
        # .willEncounter

        self.A = 0
        return
        # 

        # INCLUDE "data/wild/probabilities.asm"


