class Z80_data_credits_credits_text:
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
        # LABEL: CreditsTextPointers
        # ; entries correspond to CRED_* constants

        # 	table_width 2

        # 	dw CredVersion

        # 	dw CredTajiri

        # 	dw CredTaOota

        # 	dw CredMorimoto

        # 	dw CredWatanabe

        # 	dw CredMasuda

        # 	dw CredNisino

        # 	dw CredSugimori

        # 	dw CredNishida

        # 	dw CredMiyamoto

        # 	dw CredKawaguchi

        # 	dw CredIshihara

        # 	dw CredYamauchi

        # 	dw CredZinnai

        # 	dw CredHishida

        # 	dw CredSakai

        # 	dw CredYamaguchi

        # 	dw CredYamamoto

        # 	dw CredTaniguchi

        # 	dw CredNonomura

        # 	dw CredFuziwara

        # 	dw CredMatsusima

        # 	dw CredTomisawa

        # 	dw CredKawamoto

        # 	dw CredKakei

        # 	dw CredTsuchiya

        # 	dw CredTaNakamura

        # 	dw CredYuda

        # 	dw CredMon

        # 	dw CredDirector

        # 	dw CredProgrammers

        # 	dw CredCharDesign

        # 	dw CredMusic

        # 	dw CredSoundEffects

        # 	dw CredGameDesign

        # 	dw CredMonsterDesign

        # 	dw CredGameScene

        # 	dw CredParam

        # 	dw CredMap

        # 	dw CredTest

        # 	dw CredSpecial

        # 	dw CredProducers

        # 	dw CredProducer

        # 	dw CredExecutive

        # 	dw CredTamada

        # 	dw CredSaOota

        # 	dw CredYoshikawa

        # 	dw CredToOota

        # 	dw CredUSStaff

        # 	dw CredUSCoord

        # 	dw CredTilden

        # 	dw CredKawakami

        # 	dw CredHiNakamura

        # 	dw CredGiese

        # 	dw CredOsborne

        # 	dw CredTrans

        # 	dw CredOgasawara

        # 	dw CredIwata

        # 	dw CredIzushi

        # 	dw CredHarada

        # 	dw CredMurakawa

        # 	dw CredFukui

        # 	dw CredClub

        # 	dw CredPAAD

        # 	assert_table_length NUM_CRED_STRINGS

        # 

        # LABEL: CredVersion
        # IF DEF(_RED)

        # 	db -8, "RED VERSION STAFF@"

        # ENDC

        # IF DEF(_BLUE)

        # 	db -8, "BLUE VERSION STAFF@"

        # ENDC

        # LABEL: CredTajiri
        # 	db -6, "SATOSHI TAJIRI@"

        # LABEL: CredTaOota
        # 	db -6, "TAKENORI OOTA@"

        # LABEL: CredMorimoto
        # 	db -7, "SHIGEKI MORIMOTO@"

        # LABEL: CredWatanabe
        # 	db -7, "TETSUYA WATANABE@"

        # LABEL: CredMasuda
        # 	db -6, "JUNICHI MASUDA@"

        # LABEL: CredNisino
        # 	db -5, "KOHJI NISINO@"

        # LABEL: CredSugimori
        # 	db -5, "KEN SUGIMORI@"

        # LABEL: CredNishida
        # 	db -6, "ATSUKO NISHIDA@"

        # LABEL: CredMiyamoto
        # 	db -7, "SHIGERU MIYAMOTO@"

        # LABEL: CredKawaguchi
        # 	db -8, "TAKASHI KAWAGUCHI@"

        # LABEL: CredIshihara
        # 	db -8, "TSUNEKAZU ISHIHARA@"

        # LABEL: CredYamauchi
        # 	db -7, "HIROSHI YAMAUCHI@"

        # LABEL: CredZinnai
        # 	db -7, "HIROYUKI ZINNAI@"

        # LABEL: CredHishida
        # 	db -7, "TATSUYA HISHIDA@"

        # LABEL: CredSakai
        # 	db -6, "YASUHIRO SAKAI@"

        # LABEL: CredYamaguchi
        # 	db -7, "WATARU YAMAGUCHI@"

        # LABEL: CredYamamoto
        # 	db -8, "KAZUYUKI YAMAMOTO@"

        # LABEL: CredTaniguchi
        # 	db -8, "RYOHSUKE TANIGUCHI@"

        # LABEL: CredNonomura
        # 	db -8, "FUMIHIRO NONOMURA@"

        # LABEL: CredFuziwara
        # 	db -7, "MOTOFUMI FUZIWARA@"

        # LABEL: CredMatsusima
        # 	db -7, "KENJI MATSUSIMA@"

        # LABEL: CredTomisawa
        # 	db -7, "AKIHITO TOMISAWA@"

        # LABEL: CredKawamoto
        # 	db -7, "HIROSHI KAWAMOTO@"

        # LABEL: CredKakei
        # 	db -6, "AKIYOSHI KAKEI@"

        # LABEL: CredTsuchiya
        # 	db -7, "KAZUKI TSUCHIYA@"

        # LABEL: CredTaNakamura
        # 	db -6, "TAKEO NAKAMURA@"

        # LABEL: CredYuda
        # 	db -6, "MASAMITSU YUDA@"

        # LABEL: CredMon
        # 	db -3, "#MON@"

        # LABEL: CredDirector
        # 	db -3, "DIRECTOR@"

        # LABEL: CredProgrammers
        # 	db -5, "PROGRAMMERS@"

        # LABEL: CredCharDesign
        # 	db -7, "CHARACTER DESIGN@"

        # LABEL: CredMusic
        # 	db -2, "MUSIC@"

        # LABEL: CredSoundEffects
        # 	db -6, "SOUND EFFECTS@"

        # LABEL: CredGameDesign
        # 	db -5, "GAME DESIGN@"

        # LABEL: CredMonsterDesign
        # 	db -6, "MONSTER DESIGN@"

        # LABEL: CredGameScene
        # 	db -6, "GAME SCENARIO@"

        # LABEL: CredParam
        # 	db -8, "PARAMETRIC DESIGN@"

        # LABEL: CredMap
        # 	db -4, "MAP DESIGN@"

        # LABEL: CredTest
        # 	db -7, "PRODUCT TESTING@"

        # LABEL: CredSpecial
        # 	db -6, "SPECIAL THANKS@"

        # LABEL: CredProducers
        # 	db -4, "PRODUCERS@"

        # LABEL: CredProducer
        # 	db -4, "PRODUCER@"

        # LABEL: CredExecutive
        # 	db -8, "EXECUTIVE PRODUCER@"

        # LABEL: CredTamada
        # 	db -6, "SOUSUKE TAMADA@"

        # LABEL: CredSaOota
        # 	db -5, "SATOSHI OOTA@"

        # LABEL: CredYoshikawa
        # 	db -6, "RENA YOSHIKAWA@"

        # LABEL: CredToOota
        # 	db -6, "TOMOMICHI OOTA@"

        # LABEL: CredUSStaff
        # 	db -7, "US VERSION STAFF@"

        # LABEL: CredUSCoord
        # 	db -7, "US COORDINATION@"

        # LABEL: CredTilden
        # 	db -5, "GAIL TILDEN@"

        # LABEL: CredKawakami
        # 	db -6, "NAOKO KAWAKAMI@"

        # LABEL: CredHiNakamura
        # 	db -6, "HIRO NAKAMURA@"

        # LABEL: CredGiese
        # 	db -6, "WILLIAM GIESE@"

        # LABEL: CredOsborne
        # 	db -5, "SARA OSBORNE@"

        # LABEL: CredTrans
        # 	db -7, "TEXT TRANSLATION@"

        # LABEL: CredOgasawara
        # 	db -6, "NOB OGASAWARA@"

        # LABEL: CredIwata
        # 	db -5, "SATORU IWATA@"

        # LABEL: CredIzushi
        # 	db -7, "TAKEHIRO IZUSHI@"

        # LABEL: CredHarada
        # 	db -7, "TAKAHIRO HARADA@"

        # LABEL: CredMurakawa
        # 	db -7, "TERUKI MURAKAWA@"

        # LABEL: CredFukui
        # 	db -5, "KOHTA FUKUI@"

        # LABEL: CredClub
        # 	db -9, "NCL SUPER MARIO CLUB@"

        # LABEL: CredPAAD
        # 	db -5, "PAAD TESTING@"


