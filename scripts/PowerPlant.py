class Z80_scripts_PowerPlant:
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
        # LABEL: PowerPlant_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = PowerPlantTrainerHeaders
        self.DE = PowerPlant_ScriptPointers
        self.A = [wPowerPlantCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wPowerPlantCurScript], a

        return
        # 

        # LABEL: PowerPlant_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_POWERPLANT_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_POWERPLANT_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_POWERPLANT_END_BATTLE

        # 

        # LABEL: PowerPlant_TextPointers
        # 	def_text_pointers

        # 	dw_const PowerPlantVoltorb1Text,   TEXT_POWERPLANT_VOLTORB1

        # 	dw_const PowerPlantVoltorb2Text,   TEXT_POWERPLANT_VOLTORB2

        # 	dw_const PowerPlantVoltorb3Text,   TEXT_POWERPLANT_VOLTORB3

        # 	dw_const PowerPlantElectrode1Text, TEXT_POWERPLANT_ELECTRODE1

        # 	dw_const PowerPlantVoltorb4Text,   TEXT_POWERPLANT_VOLTORB4

        # 	dw_const PowerPlantVoltorb5Text,   TEXT_POWERPLANT_VOLTORB5

        # 	dw_const PowerPlantElectrode2Text, TEXT_POWERPLANT_ELECTRODE2

        # 	dw_const PowerPlantVoltorb6Text,   TEXT_POWERPLANT_VOLTORB6

        # 	dw_const PowerPlantZapdosText,     TEXT_POWERPLANT_ZAPDOS

        # 	dw_const PickUpItemText,           TEXT_POWERPLANT_CARBOS

        # 	dw_const PickUpItemText,           TEXT_POWERPLANT_HP_UP

        # 	dw_const PickUpItemText,           TEXT_POWERPLANT_RARE_CANDY

        # 	dw_const PickUpItemText,           TEXT_POWERPLANT_TM_THUNDER

        # 	dw_const PickUpItemText,           TEXT_POWERPLANT_TM_REFLECT

        # 

        # LABEL: PowerPlantTrainerHeaders
        # 	def_trainers

        # LABEL: Voltorb0TrainerHeader
        # 	trainer EVENT_BEAT_POWER_PLANT_VOLTORB_0, 0, PowerPlantVoltorbBattleText, PowerPlantVoltorbBattleText, PowerPlantVoltorbBattleText

        # LABEL: Voltorb1TrainerHeader
        # 	trainer EVENT_BEAT_POWER_PLANT_VOLTORB_1, 0, PowerPlantVoltorbBattleText, PowerPlantVoltorbBattleText, PowerPlantVoltorbBattleText

        # LABEL: Voltorb2TrainerHeader
        # 	trainer EVENT_BEAT_POWER_PLANT_VOLTORB_2, 0, PowerPlantVoltorbBattleText, PowerPlantVoltorbBattleText, PowerPlantVoltorbBattleText

        # LABEL: Voltorb3TrainerHeader
        # 	trainer EVENT_BEAT_POWER_PLANT_VOLTORB_3, 0, PowerPlantVoltorbBattleText, PowerPlantVoltorbBattleText, PowerPlantVoltorbBattleText

        # LABEL: Voltorb4TrainerHeader
        # 	trainer EVENT_BEAT_POWER_PLANT_VOLTORB_4, 0, PowerPlantVoltorbBattleText, PowerPlantVoltorbBattleText, PowerPlantVoltorbBattleText

        # LABEL: Voltorb5TrainerHeader
        # 	trainer EVENT_BEAT_POWER_PLANT_VOLTORB_5, 0, PowerPlantVoltorbBattleText, PowerPlantVoltorbBattleText, PowerPlantVoltorbBattleText

        # LABEL: Voltorb6TrainerHeader
        # 	trainer EVENT_BEAT_POWER_PLANT_VOLTORB_6, 0, PowerPlantVoltorbBattleText, PowerPlantVoltorbBattleText, PowerPlantVoltorbBattleText

        # LABEL: Voltorb7TrainerHeader
        # 	trainer EVENT_BEAT_POWER_PLANT_VOLTORB_7, 0, PowerPlantVoltorbBattleText, PowerPlantVoltorbBattleText, PowerPlantVoltorbBattleText

        # LABEL: ZapdosTrainerHeader
        # 	trainer EVENT_BEAT_ZAPDOS, 0, PowerPlantZapdosBattleText, PowerPlantZapdosBattleText, PowerPlantZapdosBattleText

        # 	db -1 ; end

        # 

        # LABEL: PowerPlantInitBattleScript
        # self.TalkToTrainer()
        self.A = [wCurMapScript]
        # 	ld [wPowerPlantCurScript], a

        # Jump to TextScriptEnd
        # 

        # LABEL: PowerPlantVoltorb1Text
        # 	text_asm

        self.HL = Voltorb0TrainerHeader
        # Jump to PowerPlantInitBattleScript
        # 

        # LABEL: PowerPlantVoltorb2Text
        # 	text_asm

        self.HL = Voltorb1TrainerHeader
        # Jump to PowerPlantInitBattleScript
        # 

        # LABEL: PowerPlantVoltorb3Text
        # 	text_asm

        self.HL = Voltorb2TrainerHeader
        # Jump to PowerPlantInitBattleScript
        # 

        # LABEL: PowerPlantElectrode1Text
        # 	text_asm

        self.HL = Voltorb3TrainerHeader
        # Jump to PowerPlantInitBattleScript
        # 

        # LABEL: PowerPlantVoltorb4Text
        # 	text_asm

        self.HL = Voltorb4TrainerHeader
        # Jump to PowerPlantInitBattleScript
        # 

        # LABEL: PowerPlantVoltorb5Text
        # 	text_asm

        self.HL = Voltorb5TrainerHeader
        # Jump to PowerPlantInitBattleScript
        # 

        # LABEL: PowerPlantElectrode2Text
        # 	text_asm

        self.HL = Voltorb6TrainerHeader
        # Jump to PowerPlantInitBattleScript
        # 

        # LABEL: PowerPlantVoltorb6Text
        # 	text_asm

        self.HL = Voltorb7TrainerHeader
        # Jump to PowerPlantInitBattleScript
        # 

        # LABEL: PowerPlantZapdosText
        # 	text_asm

        self.HL = ZapdosTrainerHeader
        # Jump to PowerPlantInitBattleScript
        # 

        # LABEL: PowerPlantVoltorbBattleText
        # 	text_far _PowerPlantVoltorbBattleText

        # 	text_end

        # 

        # LABEL: PowerPlantZapdosBattleText
        # 	text_far _PowerPlantZapdosBattleText

        # 	text_asm

        self.A = ZAPDOS
        # self.PlayCry()
        # self.WaitForSoundToFinish()
        # Jump to TextScriptEnd

