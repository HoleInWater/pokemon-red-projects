class Z80_engine_events_hidden_objects_vermilion_gym_trash:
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
        # LABEL: PrintTrashText
        # self.EnableAutoTextBoxDrawing()
        # 	tx_pre_jump VermilionGymTrashText

        # 

        # LABEL: VermilionGymTrashText:
        # 	text_far _VermilionGymTrashText

        # 	text_end

        # 

        # LABEL: GymTrashScript
        # self.EnableAutoTextBoxDrawing()
        self.A = [wHiddenObjectFunctionArgument]
        # 	ld [wGymTrashCanIndex], a

        # 

        # ; Don't do the trash can puzzle if it's already been done.

        # 	CheckEvent EVENT_2ND_LOCK_OPENED

        # Jump to z, .ok
        # 

        # 	tx_pre_jump VermilionGymTrashText

        # 

        # .ok

        # 	CheckEventReuseA EVENT_1ST_LOCK_OPENED

        # Jump to nz, .trySecondLock
        # 

        self.A = [wFirstLockTrashCanIndex]
        self.B = self.A
        self.A = [wGymTrashCanIndex]
        # Compare A with b
        # Jump to z, .openFirstLock
        # 

        # 	tx_pre_id VermilionGymTrashText

        # Jump to .done
        # 

        # .openFirstLock

        # ; Next can is trying for the second switch.

        # 	SetEvent EVENT_1ST_LOCK_OPENED

        # 

        self.HL = GymTrashCans
        self.A = [wGymTrashCanIndex]
        # 	; * 5

        self.B = self.A
        # 	add a

        # 	add a

        # 	add b

        # 

        self.D = 0
        self.E = self.A
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]
        # 

        # ; Bug: This code should calculate a value in the range [0, 3],

        # ; but if the mask and random number don't have any 1 bits in common, then

        # ; the result of the AND will be 0. When 1 is subtracted from that, the value

        # ; will become $ff. This will result in 255 being added to hl, which will cause

        # ; hl to point to one of the zero bytes that pad the end of the ROM bank.

        # ; Trash can 0 was intended to be able to have the second lock only when the

        # ; first lock was in trash can 1 or 3. However, due to this bug, trash can 0 can

        # ; have the second lock regardless of which trash can had the first lock.

        # 

        # 	ldh [hGymTrashCanRandNumMask], a

        # Stack operation: push hl
        # self.Random()
        # 	swap a

        self.B = self.A
        # 	ldh a, [hGymTrashCanRandNumMask]

        self.A = self.A & self.B
        self.A = (self.A - 1) & 0xFF
        # Stack operation: pop hl
        # 

        self.D = 0
        self.E = self.A
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hl]
        self.A = self.A & $F
        # 	ld [wSecondLockTrashCanIndex], a

        # 

        # 	tx_pre_id VermilionGymTrashSuccessText1

        # Jump to .done
        # 

        # .trySecondLock

        self.A = [wSecondLockTrashCanIndex]
        self.B = self.A
        self.A = [wGymTrashCanIndex]
        # Compare A with b
        # Jump to z, .openSecondLock
        # 

        # ; Reset the cans.

        # 	ResetEvent EVENT_1ST_LOCK_OPENED

        # self.Random()
        # 

        self.A = self.A & $E
        # 	ld [wFirstLockTrashCanIndex], a

        # 

        # 	tx_pre_id VermilionGymTrashFailText

        # Jump to .done
        # 

        # .openSecondLock

        # ; Completed the trash can puzzle.

        # 	SetEvent EVENT_2ND_LOCK_OPENED

        self.HL = wCurrentMapScriptFlags
        # 	set BIT_CUR_MAP_LOADED_2, [hl]

        # 

        # 	tx_pre_id VermilionGymTrashSuccessText3

        # 

        # .done

        # Jump to PrintPredefTextID
        # 

        # LABEL: GymTrashCans
        # ; byte 0: mask for random number

        # ; bytes 1-4: indices of the trash cans that can have the second lock

        # ;            (but see the comment above explaining a bug regarding this)

        # ; Note that the mask is simply the number of valid trash can indices that

        # ; follow. The remaining bytes are filled with 0 to pad the length of each entry

        # ; to 5 bytes.

        # 	db 2,  1,  3,  0,  0 ; 0

        # 	db 3,  0,  2,  4,  0 ; 1

        # 	db 2,  1,  5,  0,  0 ; 2

        # 	db 3,  0,  4,  6,  0 ; 3

        # 	db 4,  1,  3,  5,  7 ; 4

        # 	db 3,  2,  4,  8,  0 ; 5

        # 	db 3,  3,  7,  9,  0 ; 6

        # 	db 4,  4,  6,  8, 10 ; 7

        # 	db 3,  5,  7, 11,  0 ; 8

        # 	db 3,  6, 10, 12,  0 ; 9

        # 	db 4,  7,  9, 11, 13 ; 10

        # 	db 3,  8, 10, 14,  0 ; 11

        # 	db 2,  9, 13,  0,  0 ; 12

        # 	db 3, 10, 12, 14,  0 ; 13

        # 	db 2, 11, 13,  0,  0 ; 14

        # 

        # LABEL: VermilionGymTrashSuccessText1:
        # 	text_far _VermilionGymTrashSuccessText1

        # 	text_asm

        # self.WaitForSoundToFinish()
        self.A = 0xSFX_SWITC
        # self.PlaySound()
        # self.WaitForSoundToFinish()
        # Jump to TextScriptEnd
        # 

        # ; unused

        # LABEL: VermilionGymTrashSuccessText2:
        # 	text_far _VermilionGymTrashSuccessText2

        # 	text_end

        # 

        # ; unused

        # LABEL: VermilionGymTrashSuccessPlaySfx
        # 	text_asm

        # self.WaitForSoundToFinish()
        self.A = 0xSFX_SWITC
        # self.PlaySound()
        # self.WaitForSoundToFinish()
        # Jump to TextScriptEnd
        # 

        # LABEL: VermilionGymTrashSuccessText3:
        # 	text_far _VermilionGymTrashSuccessText3

        # 	text_asm

        # self.WaitForSoundToFinish()
        self.A = SFX_GO_INSIDE
        # self.PlaySound()
        # self.WaitForSoundToFinish()
        # Jump to TextScriptEnd
        # 

        # LABEL: VermilionGymTrashFailText:
        # 	text_far _VermilionGymTrashFailText

        # 	text_asm

        # self.WaitForSoundToFinish()
        self.A = SFX_DENIED
        # self.PlaySound()
        # self.WaitForSoundToFinish()
        # Jump to TextScriptEnd

