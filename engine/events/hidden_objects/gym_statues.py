class Z80_engine_events_hidden_objects_gym_statues:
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
        # LABEL: GymStatues
        # ; if in a gym and have the corresponding badge, a = GymStatueText2_id and jp PrintPredefTextID

        # ; if in a gym and don't have the corresponding badge, a = GymStatueText1_id and jp PrintPredefTextID

        # ; else ret

        # self.EnableAutoTextBoxDrawing()
        self.A = [wSpritePlayerStateData1FacingDirection]
        # Compare A with SPRITE_FACING_UP
        # 	ret nz

        self.HL = MapBadgeFlags
        self.A = [wCurMap]
        self.B = self.A
        # .loop

        self.A = [hli]
        # Compare A with $ff
        # 	ret z

        # Compare A with b
        # Jump to z, .match
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .loop
        # .match

        self.B = [hl]
        self.A = [wBeatGymFlags]
        self.A = self.A & self.B
        # Compare A with b
        # 	tx_pre_id GymStatueText2

        # Jump to z, .haveBadge
        # 	tx_pre_id GymStatueText1

        # .haveBadge

        # Jump to PrintPredefTextID
        # 

        # INCLUDE "data/maps/badge_maps.asm"

        # 

        # LABEL: GymStatueText1:
        # 	text_far _GymStatueText1

        # 	text_end

        # 

        # LABEL: GymStatueText2:
        # 	text_far _GymStatueText2

        # 	text_end


