class Z80_home_print_text:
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
        # ; This function is used to wait a short period after printing a letter to the

        # ; screen unless the player presses the A/B button or the delay is turned off

        # ; through the [wStatusFlags5] or [wLetterPrintingDelayFlags] flags.

        # LABEL: PrintLetterDelay:
        self.A = [wStatusFlags5]
        # 	bit BIT_NO_TEXT_DELAY, a

        # 	ret nz

        self.A = [wLetterPrintingDelayFlags]
        # 	bit BIT_TEXT_DELAY, a

        # 	ret z

        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        self.A = [wLetterPrintingDelayFlags]
        # 	bit BIT_FAST_TEXT_DELAY, a

        # Jump to z, .waitOneFrame
        self.A = [wOptions]
        self.A = self.A & $F
        # 	ldh [hFrameCounter], a

        # Jump to .checkButtons
        # .waitOneFrame

        self.A = 1
        # 	ldh [hFrameCounter], a

        # .checkButtons

        # self.Joypad()
        # 	ldh a, [hJoyHeld]

        # .checkAButton

        # 	bit B_PAD_A, a

        # Jump to z, .checkBButton
        # Jump to .endWait
        # .checkBButton

        # 	bit B_PAD_B, a

        # Jump to z, .buttonsNotPressed
        # .endWait

        # self.DelayFrame()
        # Jump to .done
        # .buttonsNotPressed ; if neither A nor B is pressed

        # 	ldh a, [hFrameCounter]

        self.A = self.A & self.A
        # Jump to nz, .checkButtons
        # .done

        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        return

