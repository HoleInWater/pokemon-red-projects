class Z80_home_names2:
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
        # LABEL: NamePointers:
        # ; entries correspond to *_NAME constants

        # 	dw MonsterNames

        # 	dw MoveNames

        # 	dw UnusedBadgeNames

        # 	dw ItemNames

        # 	dw wPartyMonOT ; player's OT names list

        # 	dw wEnemyMonOT ; enemy's OT names list

        # 	dw TrainerNames

        # 

        # LABEL: GetName:
        # ; arguments:

        # ; [wNameListIndex] = which name

        # ; [wNameListType] = which list

        # ; [wPredefBank] = bank of list

        # ;

        # ; returns pointer to name in de

        self.A = [wNameListIndex]
        # 	ld [wNamedObjectIndex], a

        # 

        # 	; TM names are separate from item names.

        # 	; BUG: This applies to all names instead of just items.

        # 	ASSERT NUM_POKEMON_INDEXES < HM01, \

        # 		"A bug in GetName will get TM/HM names for Pokémon above ${x:HM01}."

        # 	ASSERT NUM_ATTACKS < HM01, \

        # 		"A bug in GetName will get TM/HM names for moves above ${x:HM01}."

        # 	ASSERT NUM_TRAINERS < HM01, \

        # 		"A bug in GetName will get TM/HM names for trainers above ${x:HM01}."

        # Compare A with HM01
        # Jump to nc, GetMachineName
        # 

        # 	ldh a, [hLoadedROMBank]

        # Stack operation: push af
        # Stack operation: push hl
        # Stack operation: push bc
        # Stack operation: push de
        self.A = [wNameListType]
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .otherEntries
        # 	; 1 = MONSTER_NAME

        # self.GetMonName()
        self.HL = 0xNAME_LENGT
        self.HL = (self.HL + DE) & 0xFF
        self.E = self.L
        self.D = self.H
        # Jump to .gotPtr
        # .otherEntries

        # 	; 2-7 = other names

        self.A = [wPredefBank]
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        self.A = [wNameListType]
        self.A = (self.A - 1) & 0xFF
        # 	add a

        self.D = 0
        self.E = self.A
        # Jump to nc, .skip
        self.D = (self.D + 1) & 0xFF
        # .skip

        self.HL = NamePointers
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]
        # 	ldh [hSwapTemp + 1], a

        self.A = [hl]
        # 	ldh [hSwapTemp], a

        # 	ldh a, [hSwapTemp]

        self.H = self.A
        # 	ldh a, [hSwapTemp + 1]

        self.L = self.A
        self.A = [wNameListIndex]
        self.B = self.A  #  wanted entry
        self.C = 0  #  entry counter
        # .nextName

        self.D = self.H
        self.E = self.L
        # .nextChar

        self.A = [hli]
        # Compare A with "@"
        # Jump to nz, .nextChar
        self.C = (self.C + 1) & 0xFF
        self.A = self.B
        # Compare A with c
        # Jump to nz, .nextName
        self.H = self.D
        self.L = self.E
        self.DE = wNameBuffer
        self.BC = 0xNAME_BUFFER_LENGT
        # self.CopyData()
        # .gotPtr

        self.A = self.E
        # 	ld [wUnusedNamePointer], a

        self.A = self.D
        # 	ld [wUnusedNamePointer + 1], a

        # Stack operation: pop de
        # Stack operation: pop bc
        # Stack operation: pop hl
        # Stack operation: pop af
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        return

