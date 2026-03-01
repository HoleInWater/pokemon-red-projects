class Z80_engine_battle_safari_zone:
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
        # LABEL: PrintSafariZoneBattleText
        self.HL = wSafariBaitFactor
        self.A = [hl]
        self.A = self.A & self.A
        # Jump to z, .no_bait
        # 	dec [hl]

        self.HL = SafariZoneEatingText
        # Jump to .done
        # .no_bait

        self.HL = (self.HL - 1) & 0xFF
        self.A = [hl]
        self.A = self.A & self.A
        # 	ret z

        # 	dec [hl]

        self.HL = SafariZoneAngryText
        # Jump to nz, .done
        # Stack operation: push hl
        self.A = [wEnemyMonSpecies]
        # 	ld [wCurSpecies], a

        # self.GetMonHeader()
        self.A = [wMonHCatchRate]
        # 	ld [wEnemyMonActualCatchRate], a

        # Stack operation: pop hl
        # .done

        # Stack operation: push hl
        # self.LoadScreenTilesFromBuffer1()
        # Stack operation: pop hl
        # Jump to PrintText
        # 

        # LABEL: SafariZoneEatingText
        # 	text_far _SafariZoneEatingText

        # 	text_end

        # 

        # LABEL: SafariZoneAngryText
        # 	text_far _SafariZoneAngryText

        # 	text_end


