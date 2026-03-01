class Z80_audio_play_battle_music:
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
        # LABEL: PlayBattleMusic:
        self.A = 0
        # 	ld [wAudioFadeOutControl], a

        # 	ld [wLowHealthAlarm], a

        self.A = (self.A - 1) & 0xFF  #  SFX_STOP_ALL_MUSIC
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        # self.DelayFrame()
        self.C = BANK(Music_GymLeaderBattle)
        self.A = [wGymLeaderNo]
        self.A = self.A & self.A
        # Jump to z, .notGymLeaderBattle
        self.A = MUSIC_GYM_LEADER_BATTLE
        # Jump to .playSong
        # .notGymLeaderBattle

        self.A = [wCurOpponent]
        # Compare A with OPP_ID_OFFSET
        # Jump to c, .wildBattle
        # Compare A with OPP_RIVAL3
        # Jump to z, .finalBattle
        # Compare A with OPP_LANCE
        # Jump to nz, .normalTrainerBattle
        self.A = MUSIC_GYM_LEADER_BATTLE  #  lance also plays gym leader theme
        # Jump to .playSong
        # .normalTrainerBattle

        self.A = MUSIC_TRAINER_BATTLE
        # Jump to .playSong
        # .finalBattle

        self.A = MUSIC_FINAL_BATTLE
        # Jump to .playSong
        # .wildBattle

        self.A = MUSIC_WILD_BATTLE
        # .playSong

        # Jump to PlayMusic

