class Z80_scripts_VermilionGym:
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
        # LABEL: VermilionGym_Script
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # Stack operation: push hl
        # self.nz, .LoadNames()
        # Stack operation: pop hl
        # 	bit BIT_CUR_MAP_LOADED_2, [hl]

        # 	res BIT_CUR_MAP_LOADED_2, [hl]

        # self.nz, VermilionGymSetDoorTile()
        # self.EnableAutoTextBoxDrawing()
        self.HL = VermilionGymTrainerHeaders
        self.DE = VermilionGym_ScriptPointers
        self.A = [wVermilionGymCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wVermilionGymCurScript], a

        return
        # 

        # LABEL: .LoadNames
        self.HL = .CityName
        self.DE = .LeaderName
        # Jump to LoadGymLeaderAndCityName
        # 

        # LABEL: .CityName
        # 	db "VERMILION CITY@"

        # 

        # LABEL: .LeaderName
        # 	db "LT.SURGE@"

        # 

        # LABEL: VermilionGymSetDoorTile
        # 	CheckEvent EVENT_2ND_LOCK_OPENED

        # Jump to nz, .doorsOpen
        self.A = 0x24  #  double door tile ID
        # Jump to .replaceTile
        # .doorsOpen

        self.A = SFX_GO_INSIDE
        # self.PlaySound()
        self.A = 0x5  #  clear floor tile ID
        # .replaceTile

        # 	ld [wNewTileBlockID], a

        # 	lb bc, 2, 2

        # 	predef_jump ReplaceTileBlock

        # 

        # LABEL: VermilionGymResetScripts
        self.A = 0
        # 	ld [wJoyIgnore], a

        # 	ld [wVermilionGymCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: VermilionGym_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_VERMILIONGYM_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_VERMILIONGYM_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_VERMILIONGYM_END_BATTLE

        # 	dw_const VermilionGymLTSurgeAfterBattleScript,  SCRIPT_VERMILIONGYM_LT_SURGE_AFTER_BATTLE

        # 

        # LABEL: VermilionGymLTSurgeAfterBattleScript
        self.A = [wIsInBattle]
        # Compare A with $ff  #  did we lose?
        # Jump to z, VermilionGymResetScripts
        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        # 

        # LABEL: VermilionGymLTSurgeReceiveTM24Script
        self.A = TEXT_VERMILIONGYM_LT_SURGE_THUNDER_BADGE_INFO
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # 	SetEvent EVENT_BEAT_LT_SURGE

        # 	lb bc, TM_THUNDERBOLT, 1

        # self.GiveItem()
        # Jump to nc, .bag_full
        self.A = TEXT_VERMILIONGYM_LT_SURGE_RECEIVED_TM24
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # 	SetEvent EVENT_GOT_TM24

        # Jump to .gym_victory
        # .bag_full

        self.A = TEXT_VERMILIONGYM_LT_SURGE_TM24_NO_ROOM
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # .gym_victory

        self.HL = wObtainedBadges
        # 	set BIT_THUNDERBADGE, [hl]

        self.HL = wBeatGymFlags
        # 	set BIT_THUNDERBADGE, [hl]

        # 

        # 	; deactivate gym trainers

        # 	SetEventRange EVENT_BEAT_VERMILION_GYM_TRAINER_0, EVENT_BEAT_VERMILION_GYM_TRAINER_2

        # 

        # Jump to VermilionGymResetScripts
        # 

        # LABEL: VermilionGym_TextPointers
        # 	def_text_pointers

        # 	dw_const VermilionGymLTSurgeText,                 TEXT_VERMILIONGYM_LT_SURGE

        # 	dw_const VermilionGymGentlemanText,               TEXT_VERMILIONGYM_GENTLEMAN

        # 	dw_const VermilionGymSuperNerdText,               TEXT_VERMILIONGYM_SUPER_NERD

        # 	dw_const VermilionGymSailorText,                  TEXT_VERMILIONGYM_SAILOR

        # 	dw_const VermilionGymGymGuideText,                TEXT_VERMILIONGYM_GYM_GUIDE

        # 	dw_const VermilionGymLTSurgeThunderBadgeInfoText, TEXT_VERMILIONGYM_LT_SURGE_THUNDER_BADGE_INFO

        # 	dw_const VermilionGymLTSurgeReceivedTM24Text,     TEXT_VERMILIONGYM_LT_SURGE_RECEIVED_TM24

        # 	dw_const VermilionGymLTSurgeTM24NoRoomText,       TEXT_VERMILIONGYM_LT_SURGE_TM24_NO_ROOM

        # 

        # LABEL: VermilionGymTrainerHeaders
        # 	def_trainers 2

        # LABEL: VermilionGymTrainerHeader0
        # 	trainer EVENT_BEAT_VERMILION_GYM_TRAINER_0, 3, VermilionGymGentlemanBattleText, VermilionGymGentlemanEndBattleText, VermilionGymGentlemanAfterBattleText

        # LABEL: VermilionGymTrainerHeader1
        # 	trainer EVENT_BEAT_VERMILION_GYM_TRAINER_1, 2, VermilionGymSuperNerdBattleText, VermilionGymSuperNerdEndBattleText, VermilionGymSuperNerdAfterBattleText

        # LABEL: VermilionGymTrainerHeader2
        # 	trainer EVENT_BEAT_VERMILION_GYM_TRAINER_2, 3, VermilionGymSailorBattleText, VermilionGymSailorEndBattleText, VermilionGymSailorAfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: VermilionGymLTSurgeText
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_LT_SURGE

        # Jump to z, .before_beat
        # 	CheckEventReuseA EVENT_GOT_TM24

        # Jump to nz, .got_tm24_already
        # self.z, VermilionGymLTSurgeReceiveTM24Script()
        # self.DisableWaitingAfterTextDisplay()
        # Jump to .text_script_end
        # .got_tm24_already

        self.HL = .PostBattleAdviceText
        # self.PrintText()
        # Jump to .text_script_end
        # .before_beat

        self.HL = .PreBattleText
        # self.PrintText()
        self.HL = wStatusFlags3
        # 	set BIT_TALKED_TO_TRAINER, [hl]

        # 	set BIT_PRINT_END_BATTLE_TEXT, [hl]

        self.HL = VermilionGymLTSurgeReceivedThunderBadgeText
        self.DE = VermilionGymLTSurgeReceivedThunderBadgeText
        # self.SaveEndBattleTextPointers()
        # 	ldh a, [hSpriteIndex]

        # 	ld [wSpriteIndex], a

        # self.EngageMapTrainer()
        # self.InitBattleEnemyParameters()
        self.A = 0x3
        # 	ld [wGymLeaderNo], a

        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = SCRIPT_VERMILIONGYM_LT_SURGE_AFTER_BATTLE
        # 	ld [wVermilionGymCurScript], a

        # 	ld [wCurMapScript], a

        # .text_script_end

        # Jump to TextScriptEnd
        # 

        # LABEL: .PreBattleText
        # 	text_far _VermilionGymLTSurgePreBattleText

        # 	text_end

        # 

        # LABEL: .PostBattleAdviceText
        # 	text_far _VermilionGymLTSurgePostBattleAdviceText

        # 	text_end

        # 

        # LABEL: VermilionGymLTSurgeThunderBadgeInfoText
        # 	text_far _VermilionGymLTSurgeThunderBadgeInfoText

        # 	text_end

        # 

        # LABEL: VermilionGymLTSurgeReceivedTM24Text
        # 	text_far _VermilionGymLTSurgeReceivedTM24Text

        # 	sound_get_key_item

        # 	text_far _TM24ExplanationText

        # 	text_end

        # 

        # LABEL: VermilionGymLTSurgeTM24NoRoomText
        # 	text_far _VermilionGymLTSurgeTM24NoRoomText

        # 	text_end

        # 

        # LABEL: VermilionGymLTSurgeReceivedThunderBadgeText
        # 	text_far _VermilionGymLTSurgeReceivedThunderBadgeText

        # 	text_end

        # 

        # LABEL: VermilionGymGentlemanText
        # 	text_asm

        self.HL = VermilionGymTrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: VermilionGymGentlemanBattleText
        # 	text_far _VermilionGymGentlemanBattleText

        # 	text_end

        # 

        # LABEL: VermilionGymGentlemanEndBattleText
        # 	text_far _VermilionGymGentlemanEndBattleText

        # 	text_end

        # 

        # LABEL: VermilionGymGentlemanAfterBattleText
        # 	text_far _VermilionGymGentlemanAfterBattleText

        # 	text_end

        # 

        # LABEL: VermilionGymSuperNerdText
        # 	text_asm

        self.HL = VermilionGymTrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: VermilionGymSuperNerdBattleText
        # 	text_far _VermilionGymSuperNerdBattleText

        # 	text_end

        # 

        # LABEL: VermilionGymSuperNerdEndBattleText
        # 	text_far _VermilionGymSuperNerdEndBattleText

        # 	text_end

        # 

        # LABEL: VermilionGymSuperNerdAfterBattleText
        # 	text_far _VermilionGymSuperNerdAfterBattleText

        # 	text_end

        # 

        # LABEL: VermilionGymSailorText
        # 	text_asm

        self.HL = VermilionGymTrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: VermilionGymSailorBattleText
        # 	text_far _VermilionGymSailorBattleText

        # 	text_end

        # 

        # LABEL: VermilionGymSailorEndBattleText
        # 	text_far _VermilionGymSailorEndBattleText

        # 	text_end

        # 

        # LABEL: VermilionGymSailorAfterBattleText
        # 	text_far _VermilionGymSailorAfterBattleText

        # 	text_end

        # 

        # LABEL: VermilionGymGymGuideText
        # 	text_asm

        self.A = [wBeatGymFlags]
        # 	bit BIT_THUNDERBADGE, a

        # Jump to nz, .got_thunderbadge
        self.HL = .ChampInMakingText
        # self.PrintText()
        # Jump to .text_script_end
        # .got_thunderbadge

        self.HL = .BeatLTSurgeText
        # self.PrintText()
        # .text_script_end

        # Jump to TextScriptEnd
        # 

        # LABEL: .ChampInMakingText
        # 	text_far _VermilionGymGymGuideChampInMakingText

        # 	text_end

        # 

        # LABEL: .BeatLTSurgeText
        # 	text_far _VermilionGymGymGuideBeatLTSurgeText

        # 	text_end


