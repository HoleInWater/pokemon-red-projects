class Z80_engine_movie_oak_speech_oak_speech2:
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
        # LABEL: ChoosePlayerName
        # self.OakSpeechSlidePicRight()
        self.DE = DefaultNamesPlayer
        # self.DisplayIntroNameTextBox()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to z, .customName
        self.HL = DefaultNamesPlayerList
        # self.GetDefaultName()
        self.DE = wPlayerName
        # self.OakSpeechSlidePicLeft()
        # Jump to .done
        # .customName

        self.HL = wPlayerName
        self.A = 0  #  NAME_PLAYER_SCREEN
        # 	ld [wNamingScreenType], a

        # self.DisplayNamingScreen()
        self.A = [wStringBuffer]
        # Compare A with "@"
        # Jump to z, .customName
        # self.ClearScreen()
        # self.Delay3()
        self.DE = RedPicFront
        self.B = BANK(RedPicFront)
        # self.IntroDisplayPicCenteredOrUpperRight()
        # .done

        self.HL = YourNameIsText
        # Jump to PrintText
        # 

        # LABEL: YourNameIsText
        # 	text_far _YourNameIsText

        # 	text_end

        # 

        # LABEL: ChooseRivalName
        # self.OakSpeechSlidePicRight()
        self.DE = DefaultNamesRival
        # self.DisplayIntroNameTextBox()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to z, .customName
        self.HL = DefaultNamesRivalList
        # self.GetDefaultName()
        self.DE = wRivalName
        # self.OakSpeechSlidePicLeft()
        # Jump to .done
        # .customName

        self.HL = wRivalName
        self.A = NAME_RIVAL_SCREEN
        # 	ld [wNamingScreenType], a

        # self.DisplayNamingScreen()
        self.A = [wStringBuffer]
        # Compare A with "@"
        # Jump to z, .customName
        # self.ClearScreen()
        # self.Delay3()
        self.DE = Rival1Pic
        self.B = BANK(Rival1Pic)
        # self.IntroDisplayPicCenteredOrUpperRight()
        # .done

        self.HL = HisNameIsText
        # Jump to PrintText
        # 

        # LABEL: HisNameIsText
        # 	text_far _HisNameIsText

        # 	text_end

        # 

        # LABEL: OakSpeechSlidePicLeft
        # Stack operation: push de
        # 	hlcoord 0, 0

        # 	lb bc, 12, 11

        # self.ClearScreenArea()  #  clear the name list text box
        self.C = 10
        # self.DelayFrames()
        # Stack operation: pop de
        self.HL = wNameBuffer
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        # self.Delay3()
        # 	hlcoord 12, 4

        # 	lb de, 6, 6 * SCREEN_WIDTH + 5

        self.A = 0xff
        # Jump to OakSpeechSlidePicCommon
        # 

        # LABEL: OakSpeechSlidePicRight
        # 	hlcoord 5, 4

        # 	lb de, 6, 6 * SCREEN_WIDTH + 5

        self.A = 0
        # 

        # LABEL: OakSpeechSlidePicCommon
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        # 	ldh [hSlideDirection], a

        self.A = self.D
        # 	ldh [hSlideAmount], a

        self.A = self.E
        # 	ldh [hSlidingRegionSize], a

        self.C = self.A
        # 	ldh a, [hSlideDirection]

        self.A = self.A & self.A
        # Jump to nz, .next
        # ; If sliding right, point hl to the end of the pic's tiles.

        self.D = 0
        self.HL = (self.HL + DE) & 0xFF
        # .next

        self.D = self.H
        self.E = self.L
        # .loop

        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # 	ldh a, [hSlideDirection]

        self.A = self.A & self.A
        # Jump to nz, .slideLeft
        # ; sliding right

        self.A = [hli]
        # 	ld [hld], a

        self.HL = (self.HL - 1) & 0xFF
        # Jump to .next2
        # .slideLeft

        self.A = [hld]
        # 	ld [hli], a

        self.HL = (self.HL + 1) & 0xFF
        # .next2

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        # 	ldh a, [hSlideDirection]

        self.A = self.A & self.A
        # Jump to z, .next3
        # ; If sliding left, we need to zero the last tile in the pic (there is no need

        # ; to take a corresponding action when sliding right because hl initially points

        # ; to a 0 tile in that case).

        self.A = 0
        self.HL = (self.HL - 1) & 0xFF
        # 	ld [hl], a

        # .next3

        self.A = 1
        # 	ldh [hAutoBGTransferEnabled], a

        # self.Delay3()
        # 	ldh a, [hSlidingRegionSize]

        self.C = self.A
        self.H = self.D
        self.L = self.E
        # 	ldh a, [hSlideDirection]

        self.A = self.A & self.A
        # Jump to nz, .slideLeft2
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .next4
        # .slideLeft2

        self.HL = (self.HL - 1) & 0xFF
        # .next4

        self.D = self.H
        self.E = self.L
        # 	ldh a, [hSlideAmount]

        self.A = (self.A - 1) & 0xFF
        # 	ldh [hSlideAmount], a

        # Jump to nz, .loop
        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        return
        # 

        # LABEL: DisplayIntroNameTextBox
        # Stack operation: push de
        # 	hlcoord 0, 0

        self.B = 0xa
        self.C = 0x9
        # self.TextBoxBorder()
        # 	hlcoord 3, 0

        self.DE = .namestring
        # self.PlaceString()
        # Stack operation: pop de
        # 	hlcoord 2, 2

        # self.PlaceString()
        # self.UpdateSprites()
        self.A = 0
        # 	ld [wCurrentMenuItem], a

        # 	ld [wLastMenuItem], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [wTopMenuItemX], a

        # 	ld [wMenuWatchedKeys], a ; PAD_A

        self.A = (self.A + 1) & 0xFF
        # 	ld [wTopMenuItemY], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [wMaxMenuItem], a

        # Jump to HandleMenuInput
        # 

        # .namestring

        # 	db "NAME@"

        # 

        # INCLUDE "data/player_names.asm"

        # 

        # LABEL: GetDefaultName
        # ; a = name index

        # ; hl = name list

        self.B = self.A
        self.C = 0
        # .loop

        self.D = self.H
        self.E = self.L
        # .innerLoop

        self.A = [hli]
        # Compare A with "@"
        # Jump to nz, .innerLoop
        self.A = self.B
        # Compare A with c
        # Jump to z, .foundName
        self.C = (self.C + 1) & 0xFF
        # Jump to .loop
        # .foundName

        self.H = self.D
        self.L = self.E
        self.DE = wNameBuffer
        self.BC = 0xNAME_BUFFER_LENGT
        # Jump to CopyData
        # 

        # INCLUDE "data/player_names_list.asm"

        # 

        # LABEL: LinkMenuEmptyText
        # 	text_end


