class Z80_engine_overworld_elevator:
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
        # LABEL: ShakeElevator:
        self.DE = -$20
        # self.ShakeElevatorRedrawRow()
        self.DE = SCREEN_HEIGHT * $20
        # self.ShakeElevatorRedrawRow()
        # self.Delay3()
        self.A = SFX_STOP_ALL_MUSIC
        # self.PlaySound()
        # 	ldh a, [hSCY]

        self.D = self.A
        self.E = 0x1
        self.B = 100
        # .shakeLoop ; scroll the BG up and down and play a sound effect

        self.A = self.E
        # 	xor $fe

        self.E = self.A
        # 	add d

        # 	ldh [hSCY], a

        # Stack operation: push bc
        self.C = BANK(SFX_Collision_1)
        self.A = SFX_COLLISION
        # self.PlayMusic()
        # Stack operation: pop bc
        self.C = 2
        # self.DelayFrames()
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .shakeLoop
        self.A = self.D
        # 	ldh [hSCY], a

        self.A = SFX_STOP_ALL_MUSIC
        # self.PlaySound()
        self.C = BANK(SFX_Safari_Zone_PA)
        self.A = SFX_SAFARI_ZONE_PA
        # self.PlayMusic()
        # .musicLoop

        self.A = [wChannelSoundIDs + CHAN5]
        # Compare A with SFX_SAFARI_ZONE_PA
        # Jump to z, .musicLoop
        # self.UpdateSprites()
        # Jump to PlayDefaultMusic
        # 

        # LABEL: ShakeElevatorRedrawRow
        # ; This function is used to redraw certain portions of the screen, but it does

        # ; not appear to ever result in any visible effect, so this function seems to

        # ; be pointless.

        self.HL = wMapViewVRAMPointer + 1
        self.A = [hld]
        # Stack operation: push af
        self.A = [hl]
        # Stack operation: push af
        # Stack operation: push hl
        # Stack operation: push hl
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        self.HL = (self.HL + DE) & 0xFF
        self.A = self.H
        self.A = self.A & $3
        self.A = self.A | HIGH(VBGMAP0)
        self.D = self.A
        self.A = self.L
        # Stack operation: pop hl
        # 	ld [hli], a

        # 	ld [hl], d

        # self.ScheduleNorthRowRedraw()
        # Stack operation: pop hl
        # Stack operation: pop af
        # 	ld [hli], a

        # Stack operation: pop af
        # 	ld [hl], a

        # Jump to Delay3

