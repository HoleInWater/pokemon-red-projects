class Z80_scripts_SaffronCity:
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
        # LABEL: SaffronCity_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: SaffronCity_TextPointers
        # 	def_text_pointers

        # 	dw_const SaffronCityRocket1Text,                  TEXT_SAFFRONCITY_ROCKET1

        # 	dw_const SaffronCityRocket2Text,                  TEXT_SAFFRONCITY_ROCKET2

        # 	dw_const SaffronCityRocket3Text,                  TEXT_SAFFRONCITY_ROCKET3

        # 	dw_const SaffronCityRocket4Text,                  TEXT_SAFFRONCITY_ROCKET4

        # 	dw_const SaffronCityRocket5Text,                  TEXT_SAFFRONCITY_ROCKET5

        # 	dw_const SaffronCityRocket6Text,                  TEXT_SAFFRONCITY_ROCKET6

        # 	dw_const SaffronCityRocket7Text,                  TEXT_SAFFRONCITY_ROCKET7

        # 	dw_const SaffronCityScientistText,                TEXT_SAFFRONCITY_SCIENTIST

        # 	dw_const SaffronCitySilphWorkerMText,             TEXT_SAFFRONCITY_SILPH_WORKER_M

        # 	dw_const SaffronCitySilphWorkerFText,             TEXT_SAFFRONCITY_SILPH_WORKER_F

        # 	dw_const SaffronCityGentlemanText,                TEXT_SAFFRONCITY_GENTLEMAN

        # 	dw_const SaffronCityPidgeotText,                  TEXT_SAFFRONCITY_PIDGEOT

        # 	dw_const SaffronCityRockerText,                   TEXT_SAFFRONCITY_ROCKER

        # 	dw_const SaffronCityRocket8Text,                  TEXT_SAFFRONCITY_ROCKET8

        # 	dw_const SaffronCityRocket9Text,                  TEXT_SAFFRONCITY_ROCKET9

        # 	dw_const SaffronCitySignText,                     TEXT_SAFFRONCITY_SIGN

        # 	dw_const SaffronCityFightingDojoSignText,         TEXT_SAFFRONCITY_FIGHTING_DOJO_SIGN

        # 	dw_const SaffronCityGymSignText,                  TEXT_SAFFRONCITY_GYM_SIGN

        # 	dw_const MartSignText,                            TEXT_SAFFRONCITY_MART_SIGN

        # 	dw_const SaffronCityTrainerTips1Text,             TEXT_SAFFRONCITY_TRAINER_TIPS1

        # 	dw_const SaffronCityTrainerTips2Text,             TEXT_SAFFRONCITY_TRAINER_TIPS2

        # 	dw_const SaffronCitySilphCoSignText,              TEXT_SAFFRONCITY_SILPH_CO_SIGN

        # 	dw_const PokeCenterSignText,                      TEXT_SAFFRONCITY_POKECENTER_SIGN

        # 	dw_const SaffronCityMrPsychicsHouseSignText,      TEXT_SAFFRONCITY_MR_PSYCHICS_HOUSE_SIGN

        # 	dw_const SaffronCitySilphCoLatestProductSignText, TEXT_SAFFRONCITY_SILPH_CO_LATEST_PRODUCT_SIGN

        # 

        # LABEL: SaffronCityRocket1Text
        # 	text_far _SaffronCityRocket1Text

        # 	text_end

        # 

        # LABEL: SaffronCityRocket2Text
        # 	text_far _SaffronCityRocket2Text

        # 	text_end

        # 

        # LABEL: SaffronCityRocket3Text
        # 	text_far _SaffronCityRocket3Text

        # 	text_end

        # 

        # LABEL: SaffronCityRocket4Text
        # 	text_far _SaffronCityRocket4Text

        # 	text_end

        # 

        # LABEL: SaffronCityRocket5Text
        # 	text_far _SaffronCityRocket5Text

        # 	text_end

        # 

        # LABEL: SaffronCityRocket6Text
        # 	text_far _SaffronCityRocket6Text

        # 	text_end

        # 

        # LABEL: SaffronCityRocket7Text
        # 	text_far _SaffronCityRocket7Text

        # 	text_end

        # 

        # LABEL: SaffronCityScientistText
        # 	text_far _SaffronCityScientistText

        # 	text_end

        # 

        # LABEL: SaffronCitySilphWorkerMText
        # 	text_far _SaffronCitySilphWorkerMText

        # 	text_end

        # 

        # LABEL: SaffronCitySilphWorkerFText
        # 	text_far _SaffronCitySilphWorkerFText

        # 	text_end

        # 

        # LABEL: SaffronCityGentlemanText
        # 	text_far _SaffronCityGentlemanText

        # 	text_end

        # 

        # LABEL: SaffronCityPidgeotText
        # 	text_far _SaffronCityPidgeotText

        # 	sound_cry_pidgeot

        # 	text_end

        # 

        # LABEL: SaffronCityRockerText
        # 	text_far _SaffronCityRockerText

        # 	text_end

        # 

        # LABEL: SaffronCityRocket8Text
        # 	text_far _SaffronCityRocket8Text

        # 	text_end

        # 

        # LABEL: SaffronCityRocket9Text
        # 	text_far _SaffronCityRocket9Text

        # 	text_end

        # 

        # LABEL: SaffronCitySignText
        # 	text_far _SaffronCitySignText

        # 	text_end

        # 

        # LABEL: SaffronCityFightingDojoSignText
        # 	text_far _SaffronCityFightingDojoSignText

        # 	text_end

        # 

        # LABEL: SaffronCityGymSignText
        # 	text_far _SaffronCityGymSignText

        # 	text_end

        # 

        # LABEL: SaffronCityTrainerTips1Text
        # 	text_far _SaffronCityTrainerTips1Text

        # 	text_end

        # 

        # LABEL: SaffronCityTrainerTips2Text
        # 	text_far _SaffronCityTrainerTips2Text

        # 	text_end

        # 

        # LABEL: SaffronCitySilphCoSignText
        # 	text_far _SaffronCitySilphCoSignText

        # 	text_end

        # 

        # LABEL: SaffronCityMrPsychicsHouseSignText
        # 	text_far _SaffronCityMrPsychicsHouseSignText

        # 	text_end

        # 

        # LABEL: SaffronCitySilphCoLatestProductSignText
        # 	text_far _SaffronCitySilphCoLatestProductSignText

        # 	text_end


