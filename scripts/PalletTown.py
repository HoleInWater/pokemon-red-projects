class Z80_scripts_PalletTown:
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
        # LABEL: PalletTown_Script
        # 	CheckEvent EVENT_GOT_POKEBALLS_FROM_OAK

        # Jump to z, .next
        # 	SetEvent EVENT_PALLET_AFTER_GETTING_POKEBALLS

        # .next

        # self.EnableAutoTextBoxDrawing()
        self.HL = PalletTown_ScriptPointers
        self.A = [wPalletTownCurScript]
        # Jump to CallFunctionInTable
        # 

        # LABEL: PalletTown_ScriptPointers
        # 	def_script_pointers

        # 	dw_const PalletTownDefaultScript,              SCRIPT_PALLETTOWN_DEFAULT

        # 	dw_const PalletTownOakHeyWaitScript,           SCRIPT_PALLETTOWN_OAK_HEY_WAIT

        # 	dw_const PalletTownOakWalksToPlayerScript,     SCRIPT_PALLETTOWN_OAK_WALKS_TO_PLAYER

        # 	dw_const PalletTownOakNotSafeComeWithMeScript, SCRIPT_PALLETTOWN_OAK_NOT_SAFE_COME_WITH_ME

        # 	dw_const PalletTownPlayerFollowsOakScript,     SCRIPT_PALLETTOWN_PLAYER_FOLLOWS_OAK

        # 	dw_const PalletTownDaisyScript,                SCRIPT_PALLETTOWN_DAISY

        # 	dw_const PalletTownNoopScript,                 SCRIPT_PALLETTOWN_NOOP

        # 

        # LABEL: PalletTownDefaultScript
        # 	CheckEvent EVENT_FOLLOWED_OAK_INTO_LAB

        # 	ret nz

        self.A = [wYCoord]
        # Compare A with 1  #  is player near north exit?
        # 	ret nz

        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = PLAYER_DIR_DOWN
        # 	ld [wPlayerMovingDirection], a

        self.A = SFX_STOP_ALL_MUSIC
        # self.PlaySound()
        self.A = BANK(Music_MeetProfOak)
        self.C = self.A
        self.A = MUSIC_MEET_PROF_OAK  #  "oak appears" music
        # self.PlayMusic()
        self.A = PAD_SELECT | PAD_START | PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        # 	SetEvent EVENT_OAK_APPEARED_IN_PALLET

        # 

        # 	; trigger the next script

        self.A = SCRIPT_PALLETTOWN_OAK_HEY_WAIT
        # 	ld [wPalletTownCurScript], a

        return
        # 

        # LABEL: PalletTownOakHeyWaitScript
        self.A = 0
        # 	ld [wOakWalkedToPlayer], a

        self.A = TEXT_PALLETTOWN_OAK
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = PAD_BUTTONS | PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = HS_PALLET_TOWN_OAK
        # 	ld [wMissableObjectIndex], a

        # 	predef ShowObject

        # 

        # 	; trigger the next script

        self.A = SCRIPT_PALLETTOWN_OAK_WALKS_TO_PLAYER
        # 	ld [wPalletTownCurScript], a

        return
        # 

        # LABEL: PalletTownOakWalksToPlayerScript
        self.A = PALLETTOWN_OAK
        # 	ldh [hSpriteIndex], a

        self.A = SPRITE_FACING_UP
        # 	ldh [hSpriteFacingDirection], a

        # self.SetSpriteFacingDirectionAndDelay()
        # self.Delay3()
        self.A = 1
        # 	ld [wYCoord], a

        self.A = 1
        # 	ldh [hNPCPlayerRelativePosPerspective], a

        self.A = 1
        # 	swap a

        # 	ldh [hNPCSpriteOffset], a

        # 	predef CalcPositionOfPlayerRelativeToNPC

        self.HL = hNPCPlayerYDistance
        # 	dec [hl]

        # 	predef FindPathToPlayer ; load Oak's movement into wNPCMovementDirections2

        self.DE = wNPCMovementDirections2
        self.A = PALLETTOWN_OAK
        # 	ldh [hSpriteIndex], a

        # self.MoveSprite()
        self.A = PAD_BUTTONS | PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        # 

        # 	; trigger the next script

        self.A = SCRIPT_PALLETTOWN_OAK_NOT_SAFE_COME_WITH_ME
        # 	ld [wPalletTownCurScript], a

        return
        # 

        # LABEL: PalletTownOakNotSafeComeWithMeScript
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        self.A = 0  #  ld a, SPRITE_FACING_DOWN
        # 	ld [wSpritePlayerStateData1FacingDirection], a

        self.A = TRUE
        # 	ld [wOakWalkedToPlayer], a

        self.A = PAD_SELECT | PAD_START | PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = TEXT_PALLETTOWN_OAK
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # ; set up movement script that causes the player to follow Oak to his lab

        self.A = PAD_BUTTONS | PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = PALLETTOWN_OAK
        # 	ld [wSpriteIndex], a

        self.A = 0
        # 	ld [wNPCMovementScriptFunctionNum], a

        self.A = 1
        # 	ld [wNPCMovementScriptPointerTableNum], a

        # 	ldh a, [hLoadedROMBank]

        # 	ld [wNPCMovementScriptBank], a

        # 

        # 	; trigger the next script

        self.A = SCRIPT_PALLETTOWN_PLAYER_FOLLOWS_OAK
        # 	ld [wPalletTownCurScript], a

        return
        # 

        # LABEL: PalletTownPlayerFollowsOakScript
        self.A = [wNPCMovementScriptPointerTableNum]
        self.A = self.A & self.A  #  is the movement script over?
        # 	ret nz

        # 

        # 	; trigger the next script

        self.A = SCRIPT_PALLETTOWN_DAISY
        # 	ld [wPalletTownCurScript], a

        return
        # 

        # LABEL: PalletTownDaisyScript
        # 	CheckEvent EVENT_DAISY_WALKING

        # Jump to nz, .next
        # 	CheckBothEventsSet EVENT_GOT_TOWN_MAP, EVENT_ENTERED_BLUES_HOUSE, 1

        # Jump to nz, .next
        # 	SetEvent EVENT_DAISY_WALKING

        self.A = HS_DAISY_SITTING
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.A = HS_DAISY_WALKING
        # 	ld [wMissableObjectIndex], a

        # 	predef_jump ShowObject

        # .next

        # 	CheckEvent EVENT_GOT_POKEBALLS_FROM_OAK

        # 	ret z

        # 	SetEvent EVENT_PALLET_AFTER_GETTING_POKEBALLS_2

        # LABEL: PalletTownNoopScript
        return
        # 

        # LABEL: PalletTown_TextPointers
        # 	def_text_pointers

        # 	dw_const PalletTownOakText,              TEXT_PALLETTOWN_OAK

        # 	dw_const PalletTownGirlText,             TEXT_PALLETTOWN_GIRL

        # 	dw_const PalletTownFisherText,           TEXT_PALLETTOWN_FISHER

        # 	dw_const PalletTownOaksLabSignText,      TEXT_PALLETTOWN_OAKSLAB_SIGN

        # 	dw_const PalletTownSignText,             TEXT_PALLETTOWN_SIGN

        # 	dw_const PalletTownPlayersHouseSignText, TEXT_PALLETTOWN_PLAYERSHOUSE_SIGN

        # 	dw_const PalletTownRivalsHouseSignText,  TEXT_PALLETTOWN_RIVALSHOUSE_SIGN

        # 

        # LABEL: PalletTownOakText
        # 	text_asm

        self.A = [wOakWalkedToPlayer]
        self.A = self.A & self.A
        # Jump to nz, .next
        self.A = 1
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        self.HL = .HeyWaitDontGoOutText
        # Jump to .done
        # .next

        self.HL = .ItsUnsafeText
        # .done

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .HeyWaitDontGoOutText
        # 	text_far _PalletTownOakHeyWaitDontGoOutText

        # 	text_asm

        self.C = 10
        # self.DelayFrames()
        self.A = 0
        # 	ld [wEmotionBubbleSpriteIndex], a ; player's sprite

        # 	ld [wWhichEmotionBubble], a ; EXCLAMATION_BUBBLE

        # 	predef EmotionBubble

        self.A = PLAYER_DIR_DOWN
        # 	ld [wPlayerMovingDirection], a

        # Jump to TextScriptEnd
        # 

        # LABEL: .ItsUnsafeText
        # 	text_far _PalletTownOakItsUnsafeText

        # 	text_end

        # 

        # LABEL: PalletTownGirlText
        # 	text_far _PalletTownGirlText

        # 	text_end

        # 

        # LABEL: PalletTownFisherText
        # 	text_far _PalletTownFisherText

        # 	text_end

        # 

        # LABEL: PalletTownOaksLabSignText
        # 	text_far _PalletTownOaksLabSignText

        # 	text_end

        # 

        # LABEL: PalletTownSignText
        # 	text_far _PalletTownSignText

        # 	text_end

        # 

        # LABEL: PalletTownPlayersHouseSignText
        # 	text_far _PalletTownPlayersHouseSignText

        # 	text_end

        # 

        # LABEL: PalletTownRivalsHouseSignText
        # 	text_far _PalletTownRivalsHouseSignText

        # 	text_end


