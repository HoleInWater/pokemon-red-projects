class Z80_engine_battle_move_effects_conversion:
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
        # LABEL: ConversionEffect_
        self.HL = wEnemyMonType1
        self.DE = wBattleMonType1
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.A = [wEnemyBattleStatus1]
        # Jump to z, .conversionEffect
        # Stack operation: push hl
        self.H = self.D
        self.L = self.E
        # Stack operation: pop de
        self.A = [wPlayerBattleStatus1]
        # .conversionEffect

        # 	bit INVULNERABLE, a ; is mon immune to typical attacks (dig/fly)

        # Jump to nz, PrintButItFailedText
        # ; copy target's types to user

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hl]
        # 	ld [de], a

        self.HL = PlayCurrentMoveAnimation
        # self.CallBankF()
        self.HL = ConvertedTypeText
        # Jump to PrintText
        # 

        # LABEL: ConvertedTypeText
        # 	text_far _ConvertedTypeText

        # 	text_end

        # 

        # LABEL: PrintButItFailedText
        self.HL = PrintButItFailedText_
        # LABEL: CallBankF
        self.B = BANK(PrintButItFailedText_)
        # Jump to Bankswitch

