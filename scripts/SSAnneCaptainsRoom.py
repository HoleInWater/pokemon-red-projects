class Z80_scripts_SSAnneCaptainsRoom:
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
        # LABEL: SSAnneCaptainsRoom_Script
        # self.SSAnneCaptainsRoomEventScript()
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: SSAnneCaptainsRoomEventScript
        # 	CheckEvent EVENT_RUBBED_CAPTAINS_BACK

        # 	ret nz

        self.HL = wStatusFlags3
        # 	set BIT_NO_NPC_FACE_PLAYER, [hl]

        return
        # 

        # LABEL: SSAnneCaptainsRoom_TextPointers
        # 	def_text_pointers

        # 	dw_const SSAnneCaptainsRoomCaptainText,     TEXT_SSANNECAPTAINSROOM_CAPTAIN

        # 	dw_const SSAnneCaptainsRoomTrashText,       TEXT_SSANNECAPTAINSROOM_TRASH

        # 	dw_const SSAnneCaptainsRoomSeasickBookText, TEXT_SSANNECAPTAINSROOM_SEASICK_BOOK

        # 

        # LABEL: SSAnneCaptainsRoomCaptainText
        # 	text_asm

        # 	CheckEvent EVENT_GOT_HM01

        # Jump to nz, .got_item
        self.HL = SSAnneCaptainsRoomRubCaptainsBackText
        # self.PrintText()
        self.HL = SSAnneCaptainsRoomCaptainIFeelMuchBetterText
        # self.PrintText()
        # 	lb bc, HM_CUT, 1

        # self.GiveItem()
        # Jump to nc, .bag_full
        self.HL = SSAnneCaptainsRoomCaptainReceivedHM01Text
        # self.PrintText()
        # 	SetEvent EVENT_GOT_HM01

        # Jump to .done
        # .bag_full

        self.HL = SSAnneCaptainsRoomCaptainHM01NoRoomText
        # self.PrintText()
        self.HL = wStatusFlags3
        # 	set BIT_NO_NPC_FACE_PLAYER, [hl]

        # Jump to .done
        # .got_item

        self.HL = SSAnneCaptainsRoomCaptainNotSickAnymoreText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: SSAnneCaptainsRoomRubCaptainsBackText
        # 	text_far _SSAnneCaptainsRoomRubCaptainsBackText

        # 	text_asm

        self.A = [wAudioROMBank]
        # Compare A with BANK("Audio Engine 3")
        # 	ld [wAudioSavedROMBank], a

        # Jump to nz, .not_audio_engine_3
        self.A = SFX_STOP_ALL_MUSIC
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        self.A = BANK(Music_PkmnHealed)
        # 	ld [wAudioROMBank], a

        # .not_audio_engine_3

        self.A = MUSIC_PKMN_HEALED
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        # .loop

        self.A = [wChannelSoundIDs]
        # Compare A with MUSIC_PKMN_HEALED
        # Jump to z, .loop
        # self.PlayDefaultMusic()
        # 	SetEvent EVENT_RUBBED_CAPTAINS_BACK

        self.HL = wStatusFlags3
        # 	res BIT_NO_NPC_FACE_PLAYER, [hl]

        # Jump to TextScriptEnd
        # 

        # LABEL: SSAnneCaptainsRoomCaptainIFeelMuchBetterText
        # 	text_far _SSAnneCaptainsRoomCaptainIFeelMuchBetterText

        # 	text_end

        # 

        # LABEL: SSAnneCaptainsRoomCaptainReceivedHM01Text
        # 	text_far _SSAnneCaptainsRoomCaptainReceivedHM01Text

        # 	sound_get_key_item

        # 	text_end

        # 

        # LABEL: SSAnneCaptainsRoomCaptainNotSickAnymoreText
        # 	text_far _SSAnneCaptainsRoomCaptainNotSickAnymoreText

        # 	text_end

        # 

        # LABEL: SSAnneCaptainsRoomCaptainHM01NoRoomText
        # 	text_far _SSAnneCaptainsRoomCaptainHM01NoRoomText

        # 	text_end

        # 

        # LABEL: SSAnneCaptainsRoomTrashText
        # 	text_far _SSAnneCaptainsRoomTrashText

        # 	text_end

        # 

        # LABEL: SSAnneCaptainsRoomSeasickBookText
        # 	text_far _SSAnneCaptainsRoomSeasickBookText

        # 	text_end


