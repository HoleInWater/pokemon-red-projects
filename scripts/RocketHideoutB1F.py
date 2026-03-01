class Z80_scripts_RocketHideoutB1F:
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
        # LABEL: RocketHideoutB1F_Script
        # self.RocketHideoutB1FDoorCallbackScript()
        # self.EnableAutoTextBoxDrawing()
        self.HL = RocketHideout1TrainerHeaders
        self.DE = RocketHideoutB1F_ScriptPointers
        self.A = [wRocketHideoutB1FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wRocketHideoutB1FCurScript], a

        return
        # 

        # LABEL: RocketHideoutB1FDoorCallbackScript
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # 	ret z

        # 	CheckEvent EVENT_677

        # Jump to nz, .door_open
        # 	CheckEventReuseA EVENT_BEAT_ROCKET_HIDEOUT_1_TRAINER_4

        # Jump to nz, .play_sound_door_open
        self.A = 0x54  #  Door Block
        # Jump to .set_door_block
        # .play_sound_door_open

        self.A = SFX_GO_INSIDE
        # self.PlaySound()
        # 	CheckEventHL EVENT_677

        # .door_open

        self.A = 0xe  #  Floor Block
        # .set_door_block

        # 	ld [wNewTileBlockID], a

        # 	lb bc, 8, 12

        # 	predef_jump ReplaceTileBlock

        # 

        # LABEL: RocketHideoutB1F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_ROCKETHIDEOUTB1F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_ROCKETHIDEOUTB1F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_ROCKETHIDEOUTB1F_END_BATTLE

        # 

        # LABEL: RocketHideoutB1F_TextPointers
        # 	def_text_pointers

        # 	dw_const RocketHideoutB1FRocket1Text, TEXT_ROCKETHIDEOUTB1F_ROCKET1

        # 	dw_const RocketHideoutB1FRocket2Text, TEXT_ROCKETHIDEOUTB1F_ROCKET2

        # 	dw_const RocketHideoutB1FRocket3Text, TEXT_ROCKETHIDEOUTB1F_ROCKET3

        # 	dw_const RocketHideoutB1FRocket4Text, TEXT_ROCKETHIDEOUTB1F_ROCKET4

        # 	dw_const RocketHideoutB1FRocket5Text, TEXT_ROCKETHIDEOUTB1F_ROCKET5

        # 	dw_const PickUpItemText,              TEXT_ROCKETHIDEOUTB1F_ESCAPE_ROPE

        # 	dw_const PickUpItemText,              TEXT_ROCKETHIDEOUTB1F_HYPER_POTION

        # 

        # LABEL: RocketHideout1TrainerHeaders
        # 	def_trainers

        # LABEL: RocketHideout1TrainerHeader0
        # 	trainer EVENT_BEAT_ROCKET_HIDEOUT_1_TRAINER_0, 3, RocketHideoutB1FRocket1BattleText, RocketHideoutB1FRocket1EndBattleText, RocketHideoutB1FRocket1AfterBattleText

        # LABEL: RocketHideout1TrainerHeader1
        # 	trainer EVENT_BEAT_ROCKET_HIDEOUT_1_TRAINER_1, 2, RocketHideoutB1FRocket2BattleText, RocketHideoutB1FRocket2EndBattleText, RocketHideoutB1FRocket2AfterBattleText

        # LABEL: RocketHideout1TrainerHeader2
        # 	trainer EVENT_BEAT_ROCKET_HIDEOUT_1_TRAINER_2, 2, RocketHideoutB1FRocket3BattleText, RocketHideoutB1FRocket3EndBattleText, RocketHideoutB1FRocket3AfterBattleText

        # LABEL: RocketHideout1TrainerHeader3
        # 	trainer EVENT_BEAT_ROCKET_HIDEOUT_1_TRAINER_3, 3, RocketHideoutB1FRocket4BattleText, RocketHideoutB1FRocket4EndBattleText, RocketHideoutB1FRocket4AfterBattleText

        # LABEL: RocketHideout1TrainerHeader4
        # 	trainer EVENT_BEAT_ROCKET_HIDEOUT_1_TRAINER_4, 3, RocketHideoutB1FRocket5BattleText, RocketHideoutB1FRocket5EndBattleText, RocketHideoutB1FRocket5AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: RocketHideoutB1FRocket1Text
        # 	text_asm

        self.HL = RocketHideout1TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: RocketHideoutB1FRocket2Text
        # 	text_asm

        self.HL = RocketHideout1TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: RocketHideoutB1FRocket3Text
        # 	text_asm

        self.HL = RocketHideout1TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: RocketHideoutB1FRocket4Text
        # 	text_asm

        self.HL = RocketHideout1TrainerHeader3
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: RocketHideoutB1FRocket5Text
        # 	text_asm

        self.HL = RocketHideout1TrainerHeader4
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: RocketHideoutB1FRocket5EndBattleText
        # 	text_far _RocketHideoutB1FRocket5EndBattleText

        # 	text_asm

        # 	SetEvent EVENT_BEAT_ROCKET_HIDEOUT_1_TRAINER_4

        self.HL = .prompt_end
        return
        # 

        # LABEL: .prompt_end
        # 	text_promptbutton

        # 	text_end

        # 

        # LABEL: RocketHideoutB1FRocket1BattleText
        # 	text_far _RocketHideoutB1FRocket1BattleText

        # 	text_end

        # 

        # LABEL: RocketHideoutB1FRocket1EndBattleText
        # 	text_far _RocketHideoutB1FRocket1EndBattleText

        # 	text_end

        # 

        # LABEL: RocketHideoutB1FRocket1AfterBattleText
        # 	text_far _RocketHideoutB1FRocket1AfterBattleText

        # 	text_end

        # 

        # LABEL: RocketHideoutB1FRocket2BattleText
        # 	text_far _RocketHideoutB1FRocket2BattleText

        # 	text_end

        # 

        # LABEL: RocketHideoutB1FRocket2EndBattleText
        # 	text_far _RocketHideoutB1FRocket2EndBattleText

        # 	text_end

        # 

        # LABEL: RocketHideoutB1FRocket2AfterBattleText
        # 	text_far _RocketHideoutB1FRocket2AfterBattleText

        # 	text_end

        # 

        # LABEL: RocketHideoutB1FRocket3BattleText
        # 	text_far _RocketHideoutB1FRocket3BattleText

        # 	text_end

        # 

        # LABEL: RocketHideoutB1FRocket3EndBattleText
        # 	text_far _RocketHideoutB1FRocket3EndBattleText

        # 	text_end

        # 

        # LABEL: RocketHideoutB1FRocket3AfterBattleText
        # 	text_far _RocketHideoutB1FRocket3AfterBattleText

        # 	text_end

        # 

        # LABEL: RocketHideoutB1FRocket4BattleText
        # 	text_far _RocketHideoutB1FRocket4BattleText

        # 	text_end

        # 

        # LABEL: RocketHideoutB1FRocket4EndBattleText
        # 	text_far _RocketHideoutB1FRocket4EndBattleText

        # 	text_end

        # 

        # LABEL: RocketHideoutB1FRocket4AfterBattleText
        # 	text_far _RocketHideoutB1FRocket4AfterBattleText

        # 	text_end

        # 

        # LABEL: RocketHideoutB1FRocket5BattleText
        # 	text_far _RocketHideoutB1FRocket5BattleText

        # 	text_end

        # 

        # LABEL: RocketHideoutB1FRocket5AfterBattleText
        # 	text_far _RocketHideoutB1FRocket5AfterBattleText

        # 	text_end


