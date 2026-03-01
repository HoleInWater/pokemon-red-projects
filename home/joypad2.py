class Z80_home_joypad2:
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
        # ; this function is used when lower button sensitivity is wanted (e.g. menus)

        # ; OUTPUT: [hJoy5] = pressed buttons in usual format

        # ; there are two flags that control its functionality, [hJoy6] and [hJoy7]

        # ; there are essentially three modes of operation

        # ; 1. Get newly pressed buttons only

        # ;    ([hJoy7] == 0, [hJoy6] == any)

        # ;    Just copies [hJoyPressed] to [hJoy5].

        # ; 2. Get currently pressed buttons at low sample rate with delay

        # ;    ([hJoy7] == 1, [hJoy6] != 0)

        # ;    If the user holds down buttons for more than half a second,

        # ;    report buttons as being pressed up to 12 times per second thereafter.

        # ;    If the user holds down buttons for less than half a second,

        # ;    report only one button press.

        # ; 3. Same as 2, but report no buttons as pressed if A or B is held down.

        # ;    ([hJoy7] == 1, [hJoy6] == 0)

        # LABEL: JoypadLowSensitivity:
        # self.Joypad()
        # 	ldh a, [hJoy7] ; flag

        self.A = self.A & self.A  #  get all currently pressed buttons or only newly pressed buttons?
        # 	ldh a, [hJoyPressed] ; newly pressed buttons

        # Jump to z, .storeButtonState
        # 	ldh a, [hJoyHeld] ; all currently pressed buttons

        # .storeButtonState

        # 	ldh [hJoy5], a

        # 	ldh a, [hJoyPressed] ; newly pressed buttons

        self.A = self.A & self.A  #  have any buttons been newly pressed since last check?
        # Jump to z, .noNewlyPressedButtons
        # .newlyPressedButtons

        self.A = 30  #  half a second delay
        # 	ldh [hFrameCounter], a

        return
        # .noNewlyPressedButtons

        # 	ldh a, [hFrameCounter]

        self.A = self.A & self.A  #  is the delay over?
        # Jump to z, .delayOver
        # .delayNotOver

        self.A = 0
        # 	ldh [hJoy5], a ; report no buttons as pressed

        return
        # .delayOver

        # ; if [hJoy6] = 0 and A or B is pressed, report no buttons as pressed

        # 	ldh a, [hJoyHeld]

        self.A = self.A & PAD_A | PAD_B
        # Jump to z, .setShortDelay
        # 	ldh a, [hJoy6] ; flag

        self.A = self.A & self.A
        # Jump to nz, .setShortDelay
        self.A = 0
        # 	ldh [hJoy5], a

        # .setShortDelay

        self.A = 5  #  1/12 of a second delay
        # 	ldh [hFrameCounter], a

        return
        # 

        # LABEL: WaitForTextScrollButtonPress:
        # 	ldh a, [hDownArrowBlinkCount1]

        # Stack operation: push af
        # 	ldh a, [hDownArrowBlinkCount2]

        # Stack operation: push af
        self.A = 0
        # 	ldh [hDownArrowBlinkCount1], a

        self.A = 0x6
        # 	ldh [hDownArrowBlinkCount2], a

        # .loop

        # Stack operation: push hl
        self.A = [wTownMapSpriteBlinkingEnabled]
        self.A = self.A & self.A
        # Jump to z, .skipAnimation
        # self.TownMapSpriteBlinkingAnimation()
        # .skipAnimation

        # 	hlcoord 18, 16

        # self.HandleDownArrowBlinkTiming()
        # Stack operation: pop hl
        # self.JoypadLowSensitivity()
        # 	predef CableClub_Run

        # 	ldh a, [hJoy5]

        self.A = self.A & PAD_A | PAD_B
        # Jump to z, .loop
        # Stack operation: pop af
        # 	ldh [hDownArrowBlinkCount2], a

        # Stack operation: pop af
        # 	ldh [hDownArrowBlinkCount1], a

        return
        # 

        # ; (unless in link battle) waits for A or B being pressed and outputs the scrolling sound effect

        # LABEL: ManualTextScroll:
        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # Jump to z, .inLinkBattle
        # self.WaitForTextScrollButtonPress()
        self.A = SFX_PRESS_AB
        # Jump to PlaySound
        # .inLinkBattle

        self.C = 65
        # Jump to DelayFrames

