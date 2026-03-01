class Z80_scripts_SeafoamIslands1F:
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
        # LABEL: SeafoamIslands1F_Script
        # self.EnableAutoTextBoxDrawing()
        # 	SetEvent EVENT_IN_SEAFOAM_ISLANDS

        self.HL = wMiscFlags
        # 	bit BIT_PUSHED_BOULDER, [hl]

        # 	res BIT_PUSHED_BOULDER, [hl]

        # Jump to z, .noBoulderWasPushed
        self.HL = Seafoam1HolesCoords
        # self.CheckBoulderCoords()
        # 	ret nc

        # 	EventFlagAddress hl, EVENT_SEAFOAM1_BOULDER1_DOWN_HOLE

        self.A = [wCoordIndex]
        # Compare A with $1
        # Jump to nz, .boulder2FellDownHole
        # 	SetEventReuseHL EVENT_SEAFOAM1_BOULDER1_DOWN_HOLE

        self.A = HS_SEAFOAM_ISLANDS_1F_BOULDER_1
        # 	ld [wObjectToHide], a

        self.A = HS_SEAFOAM_ISLANDS_B1F_BOULDER_1
        # 	ld [wObjectToShow], a

        # Jump to .hideAndShowBoulderObjects
        # .boulder2FellDownHole

        # 	SetEventAfterBranchReuseHL EVENT_SEAFOAM1_BOULDER2_DOWN_HOLE, EVENT_SEAFOAM1_BOULDER1_DOWN_HOLE

        self.A = HS_SEAFOAM_ISLANDS_1F_BOULDER_2
        # 	ld [wObjectToHide], a

        self.A = HS_SEAFOAM_ISLANDS_B1F_BOULDER_2
        # 	ld [wObjectToShow], a

        # .hideAndShowBoulderObjects

        self.A = [wObjectToHide]
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.A = [wObjectToShow]
        # 	ld [wMissableObjectIndex], a

        # 	predef_jump ShowObject

        # .noBoulderWasPushed

        self.A = SEAFOAM_ISLANDS_B1F
        # 	ld [wDungeonWarpDestinationMap], a

        self.HL = Seafoam1HolesCoords
        # Jump to IsPlayerOnDungeonWarp
        # 

        # LABEL: Seafoam1HolesCoords
        # 	dbmapcoord 17,  6

        # 	dbmapcoord 24,  6

        # 	db -1 ; end

        # 

        # LABEL: SeafoamIslands1F_TextPointers
        # 	def_text_pointers

        # 	dw_const BoulderText, TEXT_SEAFOAMISLANDS1F_BOULDER1

        # 	dw_const BoulderText, TEXT_SEAFOAMISLANDS1F_BOULDER2


