class Z80_engine_overworld_field_move_messages:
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
        # LABEL: PrintStrengthText
        self.HL = wStatusFlags1
        # 	set BIT_STRENGTH_ACTIVE, [hl]

        self.HL = UsedStrengthText
        # self.PrintText()
        self.HL = CanMoveBouldersText
        # Jump to PrintText
        # 

        # LABEL: UsedStrengthText
        # 	text_far _UsedStrengthText

        # 	text_asm

        self.A = [wCurPartySpecies]
        # self.PlayCry()
        # self.Delay3()
        # Jump to TextScriptEnd
        # 

        # LABEL: CanMoveBouldersText
        # 	text_far _CanMoveBouldersText

        # 	text_end

        # 

        # LABEL: IsSurfingAllowed
        # ; Returns whether surfing is allowed in BIT_SURF_ALLOWED of wStatusFlags1.

        # ; Surfing isn't allowed on the Cycling Road or in the lowest level of the

        # ; Seafoam Islands before the current has been slowed with boulders.

        self.HL = wStatusFlags1
        # 	set BIT_SURF_ALLOWED, [hl]

        self.A = [wStatusFlags6]
        # 	bit BIT_ALWAYS_ON_BIKE, a

        # Jump to nz, .forcedToRideBike
        self.A = [wCurMap]
        # Compare A with SEAFOAM_ISLANDS_B4F
        # 	ret nz

        # 	CheckBothEventsSet EVENT_SEAFOAM4_BOULDER1_DOWN_HOLE, EVENT_SEAFOAM4_BOULDER2_DOWN_HOLE

        # 	ret z

        self.HL = SeafoamIslandsB4FStairsCoords
        # self.ArePlayerCoordsInArray()
        # 	ret nc

        self.HL = wStatusFlags1
        # 	res BIT_SURF_ALLOWED, [hl]

        self.HL = CurrentTooFastText
        # Jump to PrintText
        # .forcedToRideBike

        self.HL = wStatusFlags1
        # 	res BIT_SURF_ALLOWED, [hl]

        self.HL = CyclingIsFunText
        # Jump to PrintText
        # 

        # LABEL: SeafoamIslandsB4FStairsCoords
        # 	dbmapcoord  7, 11

        # 	db -1 ; end

        # 

        # LABEL: CurrentTooFastText
        # 	text_far _CurrentTooFastText

        # 	text_end

        # 

        # LABEL: CyclingIsFunText
        # 	text_far _CyclingIsFunText

        # 	text_end


