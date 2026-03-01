class Z80_home_delay:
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
        # LABEL: DelayFrames:
        # ; wait c frames

        # self.DelayFrame()
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, DelayFrames
        return
        # 

        # LABEL: PlaySoundWaitForCurrent:
        # Stack operation: push af
        # self.WaitForSoundToFinish()
        # Stack operation: pop af
        # Jump to PlaySound
        # 

        # ; Wait for sound to finish playing

        # LABEL: WaitForSoundToFinish:
        self.A = [wLowHealthAlarm]
        self.A = self.A & $80
        # 	ret nz

        # Stack operation: push hl
        # .waitLoop

        self.HL = wChannelSoundIDs + CHAN5
        self.A = 0
        self.A = self.A | [HL]
        self.HL = (self.HL + 1) & 0xFF
        self.A = self.A | [HL]
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.A = self.A | [HL]
        # Jump to nz, .waitLoop
        # Stack operation: pop hl
        return

