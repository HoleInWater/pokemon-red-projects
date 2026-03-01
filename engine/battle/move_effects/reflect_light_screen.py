class Z80_engine_battle_move_effects_reflect_light_screen:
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
        # LABEL: ReflectLightScreenEffect_
        self.HL = wPlayerBattleStatus3
        self.DE = wPlayerMoveEffect
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .reflectLightScreenEffect
        self.HL = wEnemyBattleStatus3
        self.DE = wEnemyMoveEffect
        # .reflectLightScreenEffect

        self.A = [de]
        # Compare A with LIGHT_SCREEN_EFFECT
        # Jump to nz, .reflect
        # 	bit HAS_LIGHT_SCREEN_UP, [hl] ; is mon already protected by light screen?

        # Jump to nz, .moveFailed
        # 	set HAS_LIGHT_SCREEN_UP, [hl] ; mon is now protected by light screen

        self.HL = LightScreenProtectedText
        # Jump to .playAnim
        # .reflect

        # 	bit HAS_REFLECT_UP, [hl] ; is mon already protected by reflect?

        # Jump to nz, .moveFailed
        # 	set HAS_REFLECT_UP, [hl] ; mon is now protected by reflect

        self.HL = ReflectGainedArmorText
        # .playAnim

        # Stack operation: push hl
        self.HL = PlayCurrentMoveAnimation
        # self.EffectCallBattleCore()
        # Stack operation: pop hl
        # Jump to PrintText
        # .moveFailed

        self.C = 50
        # self.DelayFrames()
        self.HL = PrintButItFailedText_
        # Jump to EffectCallBattleCore
        # 

        # LABEL: LightScreenProtectedText
        # 	text_far _LightScreenProtectedText

        # 	text_end

        # 

        # LABEL: ReflectGainedArmorText
        # 	text_far _ReflectGainedArmorText

        # 	text_end

        # 

        # LABEL: EffectCallBattleCore
        self.B = BANK(BattleCore)
        # Jump to Bankswitch

