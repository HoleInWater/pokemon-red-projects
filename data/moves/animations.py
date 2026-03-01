class Z80_data_moves_animations:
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
        # LABEL: AttackAnimationPointers
        # 	table_width 2

        # 	dw PoundAnim

        # 	dw KarateChopAnim

        # 	dw DoubleSlapAnim

        # 	dw CometPunchAnim

        # 	dw MegaPunchAnim

        # 	dw PayDayAnim

        # 	dw FirePunchAnim

        # 	dw IcePunchAnim

        # 	dw ThunderPunchAnim

        # 	dw ScratchAnim

        # 	dw VicegripAnim

        # 	dw GuillotineAnim

        # 	dw RazorWindAnim

        # 	dw SwordsDanceAnim

        # 	dw CutAnim

        # 	dw GustAnim

        # 	dw WingAttackAnim

        # 	dw WhirlwindAnim

        # 	dw FlyAnim

        # 	dw BindAnim

        # 	dw SlamAnim

        # 	dw VineWhipAnim

        # 	dw StompAnim

        # 	dw DoubleKickAnim

        # 	dw MegaKickAnim

        # 	dw JumpKickAnim

        # 	dw RollingKickAnim

        # 	dw SandAttackAnim

        # 	dw HeadbuttAnim

        # 	dw HornAttackAnim

        # 	dw FuryAttackAnim

        # 	dw HornDrillAnim

        # 	dw TackleAnim

        # 	dw BodySlamAnim

        # 	dw WrapAnim

        # 	dw TakeDownAnim

        # 	dw ThrashAnim

        # 	dw DoubleEdgeAnim

        # 	dw TailWhipAnim

        # 	dw PoisonStingAnim

        # 	dw TwineedleAnim

        # 	dw PinMissileAnim

        # 	dw LeerAnim

        # 	dw BiteAnim

        # 	dw GrowlAnim

        # 	dw RoarAnim

        # 	dw SingAnim

        # 	dw SupersonicAnim

        # 	dw SonicBoomAnim

        # 	dw DisableAnim

        # 	dw AcidAnim

        # 	dw EmberAnim

        # 	dw FlamethrowerAnim

        # 	dw MistAnim

        # 	dw WaterGunAnim

        # 	dw HydroPumpAnim

        # 	dw SurfAnim

        # 	dw IceBeamAnim

        # 	dw BlizzardAnim

        # 	dw PsyBeamAnim

        # 	dw BubbleBeamAnim

        # 	dw AuroraBeamAnim

        # 	dw HyperBeamAnim

        # 	dw PeckAnim

        # 	dw DrillPeckAnim

        # 	dw SubmissionAnim

        # 	dw LowKickAnim

        # 	dw CounterAnim

        # 	dw SeismicTossAnim

        # 	dw StrengthAnim

        # 	dw AbsorbAnim

        # 	dw MegaDrainAnim

        # 	dw LeechSeedAnim

        # 	dw GrowthAnim

        # 	dw RazorLeafAnim

        # 	dw SolarBeamAnim

        # 	dw PoisonPowderAnim

        # 	dw StunSporeAnim

        # 	dw SleepPowderAnim

        # 	dw PetalDanceAnim

        # 	dw StringShotAnim

        # 	dw DragonRageAnim

        # 	dw FireSpinAnim

        # 	dw ThunderShockAnim

        # 	dw ThunderBoltAnim

        # 	dw ThunderWaveAnim

        # 	dw ThunderAnim

        # 	dw RockThrowAnim

        # 	dw EarthquakeAnim

        # 	dw FissureAnim

        # 	dw DigAnim

        # 	dw ToxicAnim

        # 	dw ConfusionAnim

        # 	dw PsychicAnim

        # 	dw HypnosisAnim

        # 	dw MeditateAnim

        # 	dw AgilityAnim

        # 	dw QuickAttackAnim

        # 	dw RageAnim

        # 	dw TeleportAnim

        # 	dw NightShadeAnim

        # 	dw MimicAnim

        # 	dw ScreechAnim

        # 	dw DoubleTeamAnim

        # 	dw RecoverAnim

        # 	dw HardenAnim

        # 	dw MinimizeAnim

        # 	dw SmokeScreenAnim

        # 	dw ConfuseRayAnim

        # 	dw WithdrawAnim

        # 	dw DefenseCurlAnim

        # 	dw BarrierAnim

        # 	dw LightScreenAnim

        # 	dw HazeAnim

        # 	dw ReflectAnim

        # 	dw FocusEnergyAnim

        # 	dw BideAnim

        # 	dw MetronomeAnim

        # 	dw MirrorMoveAnim

        # 	dw SelfdestructAnim

        # 	dw EggBombAnim

        # 	dw LickAnim

        # 	dw SmogAnim

        # 	dw SludgeAnim

        # 	dw BoneClubAnim

        # 	dw FireBlastAnim

        # 	dw WaterfallAnim

        # 	dw ClampAnim

        # 	dw SwiftAnim

        # 	dw SkullBashAnim

        # 	dw SpikeCannonAnim

        # 	dw ConstrictAnim

        # 	dw AmnesiaAnim

        # 	dw KinesisAnim

        # 	dw SoftboiledAnim

        # 	dw HiJumpKickAnim

        # 	dw GlareAnim

        # 	dw DreamEaterAnim

        # 	dw PoisonGasAnim

        # 	dw BarrageAnim

        # 	dw LeechLifeAnim

        # 	dw LovelyKissAnim

        # 	dw SkyAttackAnim

        # 	dw TransformAnim

        # 	dw BubbleAnim

        # 	dw DizzyPunchAnim

        # 	dw SporeAnim

        # 	dw FlashAnim

        # 	dw PsywaveAnim

        # 	dw SplashAnim

        # 	dw AcidArmorAnim

        # 	dw CrabHammerAnim

        # 	dw ExplosionAnim

        # 	dw FurySwipesAnim

        # 	dw BonemerangAnim

        # 	dw RestAnim

        # 	dw RockSlideAnim

        # 	dw HyperFangAnim

        # 	dw SharpenAnim

        # 	dw ConversionAnim

        # 	dw TriAttackAnim

        # 	dw SuperFangAnim

        # 	dw SlashAnim

        # 	dw SubstituteAnim

        # 	dw StruggleAnim

        # 	assert_table_length NUM_ATTACKS

        # 	dw ShowPicAnim

        # 	dw EnemyFlashAnim

        # 	dw PlayerFlashAnim

        # 	dw EnemyHUDShakeAnim

        # 	dw TradeBallDropAnim

        # 	dw TradeBallAppear1Anim

        # 	dw TradeBallAppear2Anim

        # 	dw TradeBallPoofAnim

        # 	dw XStatItemAnim

        # 	dw XStatItemAnim

        # 	dw ShrinkingSquareAnim

        # 	dw ShrinkingSquareAnim

        # 	dw XStatItemBlackAnim

        # 	dw XStatItemBlackAnim

        # 	dw ShrinkingSquareBlackAnim

        # 	dw ShrinkingSquareBlackAnim

        # 	dw UnusedAnim

        # 	dw UnusedAnim

        # 	dw ParalyzeAnim

        # 	dw ParalyzeAnim

        # 	dw PoisonAnim

        # 	dw PoisonAnim

        # 	dw SleepPlayerAnim

        # 	dw SleepEnemyAnim

        # 	dw ConfusedPlayerAnim

        # 	dw ConfusedEnemyAnim

        # 	dw SlideDownAnim

        # 	dw BallTossAnim

        # 	dw BallShakeAnim

        # 	dw BallPoofAnim

        # 	dw BallBlockAnim

        # 	dw GreatTossAnim

        # 	dw UltraTossAnim

        # 	dw ShakeScreenAnim

        # 	dw HidePicAnim

        # 	dw ThrowRockAnim

        # 	dw ThrowBaitAnim

        # 	assert_table_length NUM_ATTACK_ANIMS

        # 	dw ZigZagScreenAnim

        # 

        # ; each animation is a list of subanimations

        # ; and/or special effects, terminated by -1

        # 

        # ;\1: sound_id

        # ;\2: special_effect_id or subanimation_id

        # ; if \2 is a subanimation_id:

        # ;\3: tileset_id

        # ;\4: delay

        # MACRO battle_anim

        # 	IF _NARG == 4

        # 		db (\3 << 6) | \4

        # 		db \1 - 1

        # 		db \2

        # 	ELSE

        # 		db \2

        # 		db \1 - 1

        # 	ENDC

        # ENDM

        # 

        # ; The 0 or 1 in the name of a subanim indicates whether to use tileset 0 or 1.

        # ; "Both" indicates either can be used for different images using the same animation.

        # 

        # LABEL: ZigZagScreenAnim
        # 	battle_anim NO_MOVE, SE_WAVY_SCREEN

        # 	db -1 ; end

        # 

        # LABEL: PoundAnim
        # LABEL: StruggleAnim
        # 	battle_anim POUND, SUBANIM_0_STAR_TWICE, 0, 8

        # 	db -1 ; end

        # 

        # LABEL: KarateChopAnim
        # 	battle_anim KARATE_CHOP, SUBANIM_0_STAR_DESCENDING, 0, 8

        # 	db -1 ; end

        # 

        # LABEL: DoubleSlapAnim
        # 	battle_anim DOUBLESLAP, SUBANIM_0_STAR_TWICE, 0, 5

        # 	battle_anim DOUBLESLAP, SUBANIM_0_STAR_TWICE, 0, 5

        # 	db -1 ; end

        # 

        # LABEL: CometPunchAnim
        # 	battle_anim COMET_PUNCH, SUBANIM_0_STAR_THRICE, 0, 4

        # 	battle_anim COMET_PUNCH, SUBANIM_0_STAR_THRICE, 0, 4

        # 	db -1 ; end

        # 

        # LABEL: MegaPunchAnim
        # 	battle_anim MEGA_PUNCH, SUBANIM_1_STAR_BIG_MOVING, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: PayDayAnim
        # 	battle_anim POUND, SUBANIM_0_STAR_TWICE, 0, 8

        # 	battle_anim PAY_DAY, SUBANIM_0_COIN_BOUNCE, 0, 4

        # 	db -1 ; end

        # 

        # LABEL: FirePunchAnim
        # 	battle_anim FIRE_PUNCH, SUBANIM_0_STAR_THRICE, 0, 6

        # 	battle_anim NO_MOVE, SUBANIM_1_FLAMES, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: IcePunchAnim
        # 	battle_anim ICE_PUNCH, SUBANIM_0_STAR_THRICE, 0, 6

        # 	battle_anim NO_MOVE, SUBANIM_0_ICE_RISE, 0, 16

        # 	db -1 ; end

        # 

        # LABEL: ThunderPunchAnim
        # 	battle_anim THUNDERPUNCH, SUBANIM_0_STAR_THRICE, 0, 6

        # 	battle_anim NO_MOVE, SE_DARK_SCREEN_PALETTE

        # 	battle_anim NO_MOVE, SUBANIM_1_LIGHTNING, 1, 6

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: ScratchAnim
        # 	battle_anim SCRATCH, SUBANIM_0_SCRATCHES, 0, 6

        # 	db -1 ; end

        # 

        # LABEL: VicegripAnim
        # 	battle_anim VICEGRIP, SUBANIM_0_SLICE_BOTH_SIDES, 0, 8

        # 	db -1 ; end

        # 

        # LABEL: GuillotineAnim
        # 	battle_anim GUILLOTINE, SUBANIM_0_SLICE_BOTH_SIDES, 0, 6

        # 	db -1 ; end

        # 

        # LABEL: RazorWindAnim
        # 	battle_anim RAZOR_WIND, SUBANIM_0_SLICE, 0, 4

        # 	db -1 ; end

        # 

        # LABEL: SwordsDanceAnim
        # 	battle_anim SWORDS_DANCE, SUBANIM_1_SWORDS_CIRCLING, 1, 6

        # 	battle_anim SWORDS_DANCE, SUBANIM_1_SWORDS_CIRCLING, 1, 6

        # 	battle_anim SWORDS_DANCE, SUBANIM_1_SWORDS_CIRCLING, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: CutAnim
        # 	battle_anim CUT, SE_DARK_SCREEN_FLASH

        # 	battle_anim NO_MOVE, SUBANIM_0_SLICE, 0, 4

        # 	db -1 ; end

        # 

        # LABEL: GustAnim
        # 	battle_anim GUST, SUBANIM_1_TORNADO, 1, 6

        # 	battle_anim NO_MOVE, SUBANIM_0_STAR_THRICE, 0, 6

        # 	db -1 ; end

        # 

        # LABEL: WingAttackAnim
        # 	battle_anim WING_ATTACK, SUBANIM_1_STAR_BIG_MOVING, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: WhirlwindAnim
        # 	battle_anim WHIRLWIND, SUBANIM_1_TORNADO, 1, 6

        # 	battle_anim NO_MOVE, SE_SLIDE_ENEMY_MON_OFF

        # 	db -1 ; end

        # 

        # LABEL: FlyAnim
        # 	battle_anim FLY, SUBANIM_1_STAR_BIG_MOVING, 1, 6

        # 	battle_anim NO_MOVE, SE_SHOW_MON_PIC

        # 	db -1 ; end

        # 

        # LABEL: BindAnim
        # 	battle_anim BIND, SUBANIM_0_BIND, 0, 4

        # 	battle_anim BIND, SUBANIM_0_BIND, 0, 4

        # 	db -1 ; end

        # 

        # LABEL: SlamAnim
        # 	battle_anim SLAM, SUBANIM_0_STAR_THRICE, 0, 6

        # 	db -1 ; end

        # 

        # LABEL: VineWhipAnim
        # 	battle_anim VINE_WHIP, SUBANIM_0_SLICE, 0, 1

        # 	battle_anim NO_MOVE, SUBANIM_0_STAR_TWICE, 0, 8

        # 	db -1 ; end

        # 

        # LABEL: StompAnim
        # 	battle_anim STOMP, SUBANIM_1_STAR_BIG, 1, 8

        # 	db -1 ; end

        # 

        # LABEL: DoubleKickAnim
        # 	battle_anim DOUBLE_KICK, SUBANIM_0_STAR_TWICE, 0, 8

        # 	battle_anim DOUBLE_KICK, SUBANIM_0_STAR_TWICE, 0, 8

        # 	db -1 ; end

        # 

        # LABEL: MegaKickAnim
        # 	battle_anim MEGA_KICK, SUBANIM_1_STAR_BIG_MOVING, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: JumpKickAnim
        # 	battle_anim JUMP_KICK, SUBANIM_1_STAR_BIG_MOVING, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: RollingKickAnim
        # 	battle_anim ROLLING_KICK, SE_DARK_SCREEN_FLASH

        # 	battle_anim NO_MOVE, SUBANIM_1_STAR_BIG_MOVING, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: SandAttackAnim
        # 	battle_anim SAND_ATTACK, SUBANIM_1_SAND, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: HeadbuttAnim
        # 	battle_anim HEADBUTT, SUBANIM_1_STAR_BIG, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: HornAttackAnim
        # 	battle_anim HORN_ATTACK, SUBANIM_0_HORN_JAB_TWICE, 0, 6

        # 	battle_anim NO_MOVE, SUBANIM_1_STAR_BIG, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: FuryAttackAnim
        # 	battle_anim FURY_ATTACK, SUBANIM_0_HORN_JAB_THRICE, 0, 2

        # 	battle_anim NO_MOVE, SUBANIM_0_HORN_JAB_THRICE, 0, 2

        # 	db -1 ; end

        # 

        # LABEL: HornDrillAnim
        # 	battle_anim HORN_DRILL, SUBANIM_1_STAR_BIG, 1, 2

        # 	battle_anim NO_MOVE, SUBANIM_1_STAR_BIG, 1, 2

        # 	battle_anim NO_MOVE, SUBANIM_1_STAR_BIG, 1, 2

        # 	battle_anim NO_MOVE, SUBANIM_1_STAR_BIG, 1, 2

        # 	battle_anim NO_MOVE, SUBANIM_1_STAR_BIG, 1, 2

        # 	db -1 ; end

        # 

        # LABEL: TackleAnim
        # 	battle_anim LEECH_SEED, SE_MOVE_MON_HORIZONTALLY

        # 	battle_anim NO_MOVE, SE_RESET_MON_POSITION

        # 	db -1 ; end

        # 

        # LABEL: BodySlamAnim
        # 	battle_anim LEECH_SEED, SE_MOVE_MON_HORIZONTALLY

        # 	battle_anim NO_MOVE, SE_DARK_SCREEN_FLASH

        # 	battle_anim NO_MOVE, SE_DARK_SCREEN_FLASH

        # 	battle_anim NO_MOVE, SE_RESET_MON_POSITION

        # 	db -1 ; end

        # 

        # LABEL: WrapAnim
        # 	battle_anim WRAP, SUBANIM_0_BIND, 0, 4

        # 	battle_anim WRAP, SUBANIM_0_BIND, 0, 4

        # 	battle_anim WRAP, SUBANIM_0_BIND, 0, 4

        # 	db -1 ; end

        # 

        # LABEL: TakeDownAnim
        # 	battle_anim LEECH_SEED, SE_MOVE_MON_HORIZONTALLY

        # 	battle_anim TAKE_DOWN, SE_DARK_SCREEN_FLASH

        # 	battle_anim NO_MOVE, SE_RESET_MON_POSITION

        # 	db -1 ; end

        # 

        # LABEL: ThrashAnim
        # 	battle_anim THRASH, SUBANIM_1_STAR_BIG_MOVING, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: DoubleEdgeAnim
        # 	battle_anim LEECH_SEED, SE_LIGHT_SCREEN_PALETTE

        # 	battle_anim NO_MOVE, SUBANIM_0_CIRCLES_CENTERING, 0, 6

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	battle_anim NO_MOVE, SE_MOVE_MON_HORIZONTALLY

        # 	battle_anim DOUBLE_EDGE, SE_DARK_SCREEN_FLASH

        # 	battle_anim NO_MOVE, SE_RESET_MON_POSITION

        # 	db -1 ; end

        # 

        # LABEL: TailWhipAnim
        # 	battle_anim AMNESIA, SE_MOVE_MON_HORIZONTALLY

        # 	battle_anim NO_MOVE, SE_DELAY_ANIMATION_10

        # 	battle_anim AMNESIA, SE_RESET_MON_POSITION

        # 	battle_anim NO_MOVE, SE_DELAY_ANIMATION_10

        # 	battle_anim AMNESIA, SE_MOVE_MON_HORIZONTALLY

        # 	battle_anim NO_MOVE, SE_DELAY_ANIMATION_10

        # 	battle_anim AMNESIA, SE_RESET_MON_POSITION

        # 	db -1 ; end

        # 

        # LABEL: PoisonStingAnim
        # 	battle_anim POISON_STING, SUBANIM_0_STAR, 0, 6

        # 	db -1 ; end

        # 

        # LABEL: TwineedleAnim
        # 	battle_anim TWINEEDLE, SUBANIM_0_STAR_TWICE, 0, 5

        # 	battle_anim TWINEEDLE, SUBANIM_0_STAR_TWICE, 0, 5

        # 	db -1 ; end

        # 

        # LABEL: PinMissileAnim
        # 	battle_anim PIN_MISSILE, SUBANIM_0_STAR_TWICE, 0, 3

        # 	db -1 ; end

        # 

        # LABEL: LeerAnim
        # 	battle_anim LEECH_SEED, SE_DARK_SCREEN_PALETTE

        # 	battle_anim LEER, SE_DARK_SCREEN_FLASH

        # 	battle_anim LEER, SE_DARK_SCREEN_FLASH

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: BiteAnim
        # 	battle_anim BITE, SUBANIM_0_STAR_THRICE, 0, 8

        # 	db -1 ; end

        # 

        # LABEL: GrowlAnim
        # 	battle_anim GROWL, SUBANIM_0_HEART_1_MUSIC, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: RoarAnim
        # 	battle_anim ROAR, SUBANIM_1_SHOUT, 1, 6

        # 	battle_anim ROAR, SUBANIM_1_SHOUT, 1, 6

        # 	battle_anim ROAR, SUBANIM_1_SHOUT, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: SingAnim
        # 	battle_anim SING, SUBANIM_0_HEART_1_MUSIC, 1, 6

        # 	battle_anim NO_MOVE, SUBANIM_1_MUSIC_CIRCLING_ENEMY, 1, 16

        # 	battle_anim NO_MOVE, SUBANIM_1_MUSIC_CIRCLING_ENEMY, 1, 16

        # 	db -1 ; end

        # 

        # LABEL: SupersonicAnim
        # 	battle_anim SUPERSONIC, SUBANIM_0_SOUND_WAVE, 0, 6

        # 	db -1 ; end

        # 

        # LABEL: SonicBoomAnim
        # 	battle_anim ROAR, SUBANIM_1_SHOUT, 1, 6

        # 	battle_anim ROAR, SUBANIM_1_SHOUT, 1, 6

        # 	battle_anim GUST, SUBANIM_1_TORNADO, 1, 6

        # 	battle_anim NO_MOVE, SUBANIM_1_STAR_BIG, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: DisableAnim
        # 	battle_anim LEECH_SEED, SE_DARK_SCREEN_PALETTE

        # 	battle_anim LEER, SE_DARK_SCREEN_FLASH

        # 	battle_anim LEER, SE_DARK_SCREEN_FLASH

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: AcidAnim
        # 	battle_anim ACID, SUBANIM_1_BLOB_TOSS, 1, 6

        # 	battle_anim ACID, SUBANIM_1_BLOB_DRIP_ENEMY, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: EmberAnim
        # 	battle_anim EMBER, SUBANIM_1_FLAMES, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: FlamethrowerAnim
        # 	battle_anim FLAMETHROWER, SUBANIM_1_FLAME_BEAM, 1, 6

        # 	battle_anim FLAMETHROWER, SUBANIM_1_FLAME_COLUMN_1, 1, 6

        # 	battle_anim FLAMETHROWER, SUBANIM_1_FLAME_COLUMN_2, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: MistAnim
        # 	battle_anim NO_MOVE, SE_LIGHT_SCREEN_PALETTE

        # 	battle_anim SURF, SE_WATER_DROPLETS_EVERYWHERE

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: WaterGunAnim
        # 	battle_anim WATER_GUN, SUBANIM_0_WATER_DROPLETS, 0, 6

        # 	db -1 ; end

        # 

        # LABEL: HydroPumpAnim
        # 	battle_anim HYDRO_PUMP, SUBANIM_0_WATER_COLUMNS, 0, 6

        # 	battle_anim HYDRO_PUMP, SUBANIM_0_WATER_COLUMNS, 0, 6

        # 	db -1 ; end

        # 

        # LABEL: SurfAnim
        # 	battle_anim SURF, SE_WATER_DROPLETS_EVERYWHERE

        # 	battle_anim HYDRO_PUMP, SUBANIM_0_WATER_COLUMNS, 0, 6

        # 	db -1 ; end

        # 

        # LABEL: IceBeamAnim
        # 	battle_anim ICE_BEAM, SUBANIM_0_BEAM, 0, 3

        # 	battle_anim NO_MOVE, SUBANIM_0_ICE_RISE, 0, 16

        # 	db -1 ; end

        # 

        # LABEL: BlizzardAnim
        # 	battle_anim BLIZZARD, SUBANIM_0_ICE_FALL, 0, 4

        # 	battle_anim HYDRO_PUMP, SUBANIM_0_ICE_FALL, 0, 4

        # 	db -1 ; end

        # 

        # LABEL: PsyBeamAnim
        # 	battle_anim PSYBEAM, SUBANIM_0_BEAM, 0, 3

        # 	battle_anim NO_MOVE, SE_FLASH_SCREEN_LONG

        # 	db -1 ; end

        # 

        # LABEL: BubbleBeamAnim
        # 	battle_anim BUBBLEBEAM, SUBANIM_0_WATER_BUBBLES, 0, 18

        # 	db -1 ; end

        # 

        # LABEL: AuroraBeamAnim
        # 	battle_anim AURORA_BEAM, SUBANIM_0_BEAM, 0, 3

        # 	battle_anim NO_MOVE, SE_DELAY_ANIMATION_10

        # 	battle_anim NO_MOVE, SE_DELAY_ANIMATION_10

        # 	db -1 ; end

        # 

        # LABEL: HyperBeamAnim
        # 	battle_anim LEECH_SEED, SE_DARK_SCREEN_PALETTE

        # 	battle_anim NO_MOVE, SE_SPIRAL_BALLS_INWARD

        # 	battle_anim HYPER_BEAM, SUBANIM_0_BEAM, 0, 2

        # 	battle_anim NO_MOVE, SE_DARK_SCREEN_FLASH

        # 	battle_anim NO_MOVE, SE_DARK_SCREEN_FLASH

        # 	battle_anim MEGA_PUNCH, SUBANIM_1_STAR_BIG_MOVING, 1, 6

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: PeckAnim
        # 	battle_anim PECK, SUBANIM_0_STAR_TWICE, 0, 8

        # 	db -1 ; end

        # 

        # LABEL: DrillPeckAnim
        # 	battle_anim DRILL_PECK, SUBANIM_1_STAR_BIG_MOVING, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: SubmissionAnim
        # 	battle_anim SUBMISSION, SE_SLIDE_MON_OFF

        # 	battle_anim NO_MOVE, SUBANIM_0_STAR_TWICE, 0, 6

        # 	battle_anim NO_MOVE, SE_SHOW_MON_PIC

        # 	db -1 ; end

        # 

        # LABEL: LowKickAnim
        # 	battle_anim LOW_KICK, SE_SLIDE_MON_OFF

        # 	battle_anim NO_MOVE, SUBANIM_1_STAR_BIG_MOVING, 1, 6

        # 	battle_anim NO_MOVE, SE_SHOW_MON_PIC

        # 	db -1 ; end

        # 

        # LABEL: CounterAnim
        # 	battle_anim COUNTER, SE_SLIDE_MON_OFF

        # 	battle_anim NO_MOVE, SUBANIM_1_STAR_BIG_MOVING, 1, 6

        # 	battle_anim NO_MOVE, SE_SHOW_MON_PIC

        # 	db -1 ; end

        # 

        # LABEL: SeismicTossAnim
        # 	battle_anim NO_MOVE, SE_BLINK_ENEMY_MON

        # 	battle_anim BARRAGE, SUBANIM_1_SPHERE_BIG, 1, 1

        # 	battle_anim NO_MOVE, SE_HIDE_ENEMY_MON_PIC

        # 	battle_anim NO_MOVE, SE_SLIDE_MON_OFF

        # 	battle_anim SEISMIC_TOSS, SUBANIM_1_SPHERE_BIG_RISE, 1, 2

        # 	battle_anim NO_MOVE, SE_DELAY_ANIMATION_10

        # 	battle_anim NO_MOVE, SE_DELAY_ANIMATION_10

        # 	battle_anim NO_MOVE, SE_SHOW_MON_PIC

        # 	battle_anim SEISMIC_TOSS, SUBANIM_1_SPHERE_BIG_FALL, 1, 1

        # 	battle_anim NO_MOVE, SE_SHOW_ENEMY_MON_PIC

        # 	battle_anim NO_MOVE, SE_SHAKE_SCREEN

        # 	db -1 ; end

        # 

        # LABEL: StrengthAnim
        # 	battle_anim LEECH_SEED, SE_MOVE_MON_HORIZONTALLY

        # 	battle_anim NO_MOVE, SE_RESET_MON_POSITION

        # 	battle_anim FIRE_PUNCH, SUBANIM_1_STAR_BIG_MOVING, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: AbsorbAnim
        # 	battle_anim ABSORB, SE_LIGHT_SCREEN_PALETTE

        # 	battle_anim NO_MOVE, SUBANIM_0_CIRCLES_1_SQUARES_CENTERING_ENEMY, 0, 6

        # 	battle_anim NO_MOVE, SUBANIM_0_CIRCLE_1_SQUARE_TOSS_BACK, 0, 6

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: MegaDrainAnim
        # 	battle_anim MEGA_DRAIN, SE_LIGHT_SCREEN_PALETTE

        # 	battle_anim NO_MOVE, SE_DARK_SCREEN_FLASH

        # 	battle_anim NO_MOVE, SUBANIM_0_CIRCLES_1_SQUARES_CENTERING_ENEMY, 0, 6

        # 	battle_anim NO_MOVE, SUBANIM_0_CIRCLE_1_SQUARE_TOSS_BACK, 0, 6

        # 	battle_anim NO_MOVE, SE_DARK_SCREEN_FLASH

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: LeechSeedAnim
        # 	battle_anim LEECH_SEED, SUBANIM_1_SEED_TOSS, 1, 6

        # 	battle_anim STUN_SPORE, SUBANIM_1_SEED_LAND, 1, 21

        # 	db -1 ; end

        # 

        # LABEL: GrowthAnim
        # 	battle_anim GROWTH, SE_LIGHT_SCREEN_PALETTE

        # 	battle_anim NO_MOVE, SE_SPIRAL_BALLS_INWARD

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: RazorLeafAnim
        # 	battle_anim RAZOR_LEAF, SE_LEAVES_FALLING

        # 	battle_anim SWIFT, SUBANIM_1_LEAVES_TOSS, 1, 1

        # 	battle_anim RAZOR_WIND, SUBANIM_0_SLICE, 0, 1

        # 	db -1 ; end

        # 

        # LABEL: SolarBeamAnim
        # 	battle_anim SOLARBEAM, SUBANIM_0_BEAM, 0, 6

        # 	battle_anim NO_MOVE, SUBANIM_0_STAR_TWICE, 0, 6

        # 	db -1 ; end

        # 

        # LABEL: PoisonPowderAnim
        # 	battle_anim POISONPOWDER, SUBANIM_0_CIRCLES_FALLING, 0, 6

        # 	db -1 ; end

        # 

        # LABEL: StunSporeAnim
        # 	battle_anim STUN_SPORE, SUBANIM_0_CIRCLES_FALLING, 0, 6

        # 	db -1 ; end

        # 

        # LABEL: SleepPowderAnim
        # 	battle_anim SLEEP_POWDER, SUBANIM_0_CIRCLES_FALLING, 0, 6

        # 	db -1 ; end

        # 

        # LABEL: PetalDanceAnim
        # 	battle_anim PETAL_DANCE, SE_LIGHT_SCREEN_PALETTE

        # 	battle_anim NO_MOVE, SE_PETALS_FALLING

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: StringShotAnim
        # 	battle_anim STRING_SHOT, SUBANIM_0_STRING_SHOT, 0, 8

        # 	db -1 ; end

        # 

        # LABEL: DragonRageAnim
        # 	battle_anim DRAGON_RAGE, SUBANIM_1_FLAME_BEAM, 1, 6

        # 	battle_anim NO_MOVE, SUBANIM_1_FLAME_COLUMN_1, 1, 6

        # 	battle_anim NO_MOVE, SUBANIM_1_FLAME_COLUMN_2, 1, 6

        # 	battle_anim NO_MOVE, SUBANIM_1_FLAME_COLUMN_3, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: FireSpinAnim
        # 	battle_anim FIRE_SPIN, SUBANIM_1_FLAME_COLUMN_1, 1, 6

        # 	battle_anim NO_MOVE, SUBANIM_1_FLAME_COLUMN_2, 1, 6

        # 	battle_anim NO_MOVE, SUBANIM_1_FLAME_COLUMN_3, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: ThunderShockAnim
        # 	battle_anim THUNDERSHOCK, SUBANIM_1_LIGHTNING_BALL, 1, 2

        # 	db -1 ; end

        # 

        # LABEL: ThunderBoltAnim
        # 	battle_anim THUNDERBOLT, SUBANIM_1_LIGHTNING_BALL, 1, 1

        # 	battle_anim THUNDERBOLT, SUBANIM_1_LIGHTNING_BALL, 1, 1

        # 	db -1 ; end

        # 

        # LABEL: ThunderWaveAnim
        # 	battle_anim THUNDER_WAVE, SUBANIM_1_LIGHTNING_BALL, 1, 2

        # 	battle_anim NO_MOVE, SUBANIM_0_BIND, 0, 2

        # 	battle_anim NO_MOVE, SUBANIM_0_BIND, 0, 4

        # 	db -1 ; end

        # 

        # LABEL: ThunderAnim
        # 	battle_anim THUNDER, SE_DARK_SCREEN_PALETTE

        # 	battle_anim NO_MOVE, SE_DARK_SCREEN_FLASH

        # 	battle_anim NO_MOVE, SUBANIM_1_LIGHTNING, 1, 6

        # 	battle_anim NO_MOVE, SE_DARK_SCREEN_FLASH

        # 	battle_anim THUNDERBOLT, SUBANIM_1_LIGHTNING_BALL, 1, 2

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: RockThrowAnim
        # 	battle_anim ROCK_THROW, SUBANIM_0_ROCKS_FALL_ENEMY, 0, 4

        # 	db -1 ; end

        # 

        # LABEL: EarthquakeAnim
        # 	battle_anim EARTHQUAKE, SE_SHAKE_SCREEN

        # 	battle_anim EARTHQUAKE, SE_SHAKE_SCREEN

        # 	db -1 ; end

        # 

        # LABEL: FissureAnim
        # 	battle_anim FISSURE, SE_DARK_SCREEN_FLASH

        # 	battle_anim NO_MOVE, SE_SHAKE_SCREEN

        # 	battle_anim FISSURE, SE_DARK_SCREEN_FLASH

        # 	battle_anim NO_MOVE, SE_SHAKE_SCREEN

        # 	db -1 ; end

        # 

        # LABEL: DigAnim
        # 	battle_anim DIG, SUBANIM_1_STAR_BIG_MOVING, 1, 6

        # 	battle_anim NO_MOVE, SE_SLIDE_MON_UP

        # 	db -1 ; end

        # 

        # LABEL: ToxicAnim
        # 	battle_anim SURF, SE_WATER_DROPLETS_EVERYWHERE

        # 	battle_anim TOXIC, SUBANIM_1_BLOB_DRIP_ENEMY, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: ConfusionAnim
        # 	battle_anim CONFUSION, SE_FLASH_SCREEN_LONG

        # 	db -1 ; end

        # 

        # LABEL: PsychicAnim
        # 	battle_anim PSYCHIC_M, SE_FLASH_SCREEN_LONG

        # 	battle_anim NO_MOVE, SE_WAVY_SCREEN

        # 	db -1 ; end

        # 

        # LABEL: HypnosisAnim
        # 	battle_anim HYPNOSIS, SE_FLASH_SCREEN_LONG

        # 	db -1 ; end

        # 

        # LABEL: MeditateAnim
        # 	battle_anim MEDITATE, SE_LIGHT_SCREEN_PALETTE

        # 	battle_anim NO_MOVE, SUBANIM_0_CIRCLE_1_SQUARE_CLOSING, 1, 6

        # 	battle_anim NO_MOVE, SE_DARK_SCREEN_FLASH

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: AgilityAnim
        # 	battle_anim AGILITY, SE_LIGHT_SCREEN_PALETTE

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: QuickAttackAnim
        # 	battle_anim QUICK_ATTACK, SE_SLIDE_MON_OFF

        # 	battle_anim NO_MOVE, SUBANIM_1_STAR_BIG_MOVING, 1, 6

        # 	battle_anim NO_MOVE, SE_SHOW_MON_PIC

        # 	db -1 ; end

        # 

        # LABEL: RageAnim
        # 	battle_anim RAGE, SUBANIM_0_STAR_TWICE, 0, 6

        # 	db -1 ; end

        # 

        # LABEL: TeleportAnim
        # 	battle_anim TELEPORT, SE_SQUISH_MON_PIC

        # 	battle_anim NO_MOVE, SE_SHOOT_BALLS_UPWARD

        # 	db -1 ; end

        # 

        # LABEL: NightShadeAnim
        # 	battle_anim CONFUSION, SE_FLASH_SCREEN_LONG

        # 	battle_anim NO_MOVE, SE_WAVY_SCREEN

        # 	db -1 ; end

        # 

        # LABEL: MimicAnim
        # 	battle_anim MIMIC, SUBANIM_0_CIRCLES_1_SQUARES_CENTERING_ENEMY, 1, 6

        # 	battle_anim MIMIC, SUBANIM_0_CIRCLE_1_SQUARE_TOSS_BACK, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: ScreechAnim
        # 	battle_anim SCREECH, SUBANIM_0_HEART_1_MUSIC, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: DoubleTeamAnim
        # 	battle_anim NO_MOVE, SE_DARK_SCREEN_PALETTE

        # 	battle_anim NO_MOVE, SE_DELAY_ANIMATION_10

        # 	battle_anim NO_MOVE, SE_DELAY_ANIMATION_10

        # 	battle_anim NO_MOVE, SE_DARK_SCREEN_FLASH

        # 	battle_anim NO_MOVE, SE_DARK_SCREEN_FLASH

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	battle_anim DOUBLE_TEAM, SE_SHAKE_BACK_AND_FORTH

        # 	battle_anim NO_MOVE, SE_SHOW_MON_PIC

        # 	battle_anim BARRIER, SUBANIM_1_BARRIER, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: RecoverAnim
        # 	battle_anim RECOVER, SE_BLINK_MON

        # 	battle_anim NO_MOVE, SE_LIGHT_SCREEN_PALETTE

        # 	battle_anim NO_MOVE, SE_SPIRAL_BALLS_INWARD

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: HardenAnim
        # 	battle_anim HARDEN, SE_LIGHT_SCREEN_PALETTE

        # 	battle_anim NO_MOVE, SUBANIM_0_CIRCLE_1_SQUARE_CLOSING, 1, 6

        # 	battle_anim NO_MOVE, SE_DARK_SCREEN_FLASH

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: MinimizeAnim
        # 	battle_anim MINIMIZE, SE_LIGHT_SCREEN_PALETTE

        # 	battle_anim NO_MOVE, SE_SPIRAL_BALLS_INWARD

        # 	battle_anim NO_MOVE, SE_MINIMIZE_MON

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: SmokeScreenAnim
        # 	battle_anim SMOKESCREEN, SUBANIM_1_SAND, 1, 6

        # 	battle_anim NO_MOVE, SUBANIM_0_BALL_POOF_ENEMY, 0, 4

        # 	battle_anim NO_MOVE, SE_DARKEN_MON_PALETTE

        # 	battle_anim NO_MOVE, SE_DELAY_ANIMATION_10

        # 	battle_anim NO_MOVE, SE_DELAY_ANIMATION_10

        # 	battle_anim NO_MOVE, SE_DARK_SCREEN_PALETTE

        # 	battle_anim NO_MOVE, SE_DELAY_ANIMATION_10

        # 	battle_anim NO_MOVE, SE_DELAY_ANIMATION_10

        # 	battle_anim NO_MOVE, SE_DELAY_ANIMATION_10

        # 	battle_anim NO_MOVE, SE_DELAY_ANIMATION_10

        # 	battle_anim NO_MOVE, SE_DELAY_ANIMATION_10

        # 	battle_anim NO_MOVE, SE_DELAY_ANIMATION_10

        # 	battle_anim NO_MOVE, SE_DARKEN_MON_PALETTE

        # 	battle_anim NO_MOVE, SE_DELAY_ANIMATION_10

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: ConfuseRayAnim
        # 	battle_anim CONFUSE_RAY, SE_DARK_SCREEN_PALETTE

        # 	battle_anim NO_MOVE, SUBANIM_1_STAR_BIG_TOSS, 1, 6

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: WithdrawAnim
        # 	battle_anim DEFENSE_CURL, SE_LIGHT_SCREEN_PALETTE

        # 	battle_anim NO_MOVE, SE_SLIDE_MON_DOWN

        # 	battle_anim NO_MOVE, SUBANIM_0_SHELL, 0, 6

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	battle_anim NO_MOVE, SE_SHOW_MON_PIC

        # 	db -1 ; end

        # 

        # LABEL: DefenseCurlAnim
        # 	battle_anim DEFENSE_CURL, SE_LIGHT_SCREEN_PALETTE

        # 	battle_anim NO_MOVE, SUBANIM_0_CIRCLE_1_SQUARE_CLOSING, 0, 6

        # 	battle_anim NO_MOVE, SE_DARK_SCREEN_FLASH

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: BarrierAnim
        # 	battle_anim BARRIER, SUBANIM_1_BARRIER, 1, 6

        # 	battle_anim BARRIER, SUBANIM_1_BARRIER, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: LightScreenAnim
        # 	battle_anim NO_MOVE, SE_LIGHT_SCREEN_PALETTE

        # 	battle_anim LIGHT_SCREEN, SUBANIM_1_BARRIER, 1, 6

        # 	battle_anim LIGHT_SCREEN, SUBANIM_1_BARRIER, 1, 6

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: HazeAnim
        # 	battle_anim NO_MOVE, SE_DARKEN_MON_PALETTE

        # 	battle_anim SURF, SE_WATER_DROPLETS_EVERYWHERE

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: ReflectAnim
        # 	battle_anim NO_MOVE, SE_DARK_SCREEN_PALETTE

        # 	battle_anim REFLECT, SUBANIM_1_BARRIER, 1, 6

        # 	battle_anim REFLECT, SUBANIM_1_BARRIER, 1, 6

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: FocusEnergyAnim
        # 	battle_anim FOCUS_ENERGY, SE_SPIRAL_BALLS_INWARD

        # 	db -1 ; end

        # 

        # LABEL: BideAnim
        # 	battle_anim BIDE, SUBANIM_1_STAR_BIG_MOVING, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: MetronomeAnim
        # 	battle_anim AMNESIA, SE_MOVE_MON_HORIZONTALLY

        # 	battle_anim NO_MOVE, SE_DELAY_ANIMATION_10

        # 	battle_anim AMNESIA, SE_RESET_MON_POSITION

        # 	battle_anim NO_MOVE, SE_DELAY_ANIMATION_10

        # 	battle_anim AMNESIA, SE_MOVE_MON_HORIZONTALLY

        # 	battle_anim NO_MOVE, SE_DELAY_ANIMATION_10

        # 	battle_anim AMNESIA, SE_RESET_MON_POSITION

        # 	db -1 ; end

        # 

        # LABEL: MirrorMoveAnim
        # 	battle_anim MIRROR_MOVE, SUBANIM_0_STAR_TWICE, 0, 8

        # 	db -1 ; end

        # 

        # LABEL: SelfdestructAnim
        # 	battle_anim SELFDESTRUCT, SUBANIM_1_SELFDESTRUCT, 1, 3

        # 	db -1 ; end

        # 

        # LABEL: EggBombAnim
        # 	battle_anim EGG_BOMB, SUBANIM_1_CIRCLE_BLACK_TOSS, 1, 4

        # 	battle_anim EGG_BOMB, SUBANIM_1_EXPLOSION_SMALL_ENEMY, 1, 4

        # 	db -1 ; end

        # 

        # LABEL: LickAnim
        # 	battle_anim SLUDGE, SUBANIM_1_BLOB_DRIP_ENEMY, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: SmogAnim
        # 	battle_anim LEECH_SEED, SE_DARKEN_MON_PALETTE

        # 	battle_anim SMOG, SUBANIM_1_CLOUD_TOSS, 1, 6

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: SludgeAnim
        # 	battle_anim SLUDGE, SUBANIM_1_BLOB_TOSS, 1, 6

        # 	battle_anim SLUDGE, SUBANIM_1_BLOB_DRIP_ENEMY, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: BoneClubAnim
        # 	battle_anim BONE_CLUB, SUBANIM_0_STAR_THRICE, 0, 8

        # 	db -1 ; end

        # 

        # LABEL: FireBlastAnim
        # 	battle_anim FIRE_BLAST, SUBANIM_1_FLAME_BEAM, 1, 6

        # 	battle_anim NO_MOVE, SUBANIM_1_FLAME_STAR, 1, 6

        # 	battle_anim NO_MOVE, SUBANIM_1_FLAME_STAR, 1, 6

        # 	battle_anim NO_MOVE, SUBANIM_1_FLAME_COLUMN_1, 1, 6

        # 	battle_anim NO_MOVE, SUBANIM_1_FLAME_COLUMN_2, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: WaterfallAnim
        # 	battle_anim LEECH_SEED, SE_SLIDE_MON_DOWN

        # 	battle_anim HYDRO_PUMP, SUBANIM_0_WATER_COLUMNS, 0, 6

        # 	battle_anim NO_MOVE, SUBANIM_0_STAR_THRICE, 0, 8

        # 	battle_anim NO_MOVE, SE_SLIDE_MON_UP

        # 	db -1 ; end

        # 

        # LABEL: ClampAnim
        # 	battle_anim CLAMP, SUBANIM_0_SLICE_BOTH_SIDES, 0, 8

        # 	battle_anim CONSTRICT, SUBANIM_0_BIND, 0, 6

        # 	battle_anim CONSTRICT, SUBANIM_0_BIND, 0, 6

        # 	db -1 ; end

        # 

        # LABEL: SwiftAnim
        # 	battle_anim SWIFT, SUBANIM_1_STARS_SMALL_TOSS, 1, 3

        # 	db -1 ; end

        # 

        # LABEL: SkullBashAnim
        # 	battle_anim SKULL_BASH, SUBANIM_1_STAR_BIG, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: SpikeCannonAnim
        # 	battle_anim SPIKE_CANNON, SUBANIM_1_STAR_BIG_MOVING, 1, 4

        # 	db -1 ; end

        # 

        # LABEL: ConstrictAnim
        # 	battle_anim CONSTRICT, SUBANIM_0_BIND, 0, 6

        # 	battle_anim CONSTRICT, SUBANIM_0_BIND, 0, 6

        # 	battle_anim CONSTRICT, SUBANIM_0_BIND, 0, 6

        # 	db -1 ; end

        # 

        # LABEL: AmnesiaAnim
        # 	battle_anim AMNESIA, SUBANIM_0_STATUS_CONFUSED, 0, 8

        # 	battle_anim AMNESIA, SUBANIM_0_STATUS_CONFUSED, 0, 8

        # 	db -1 ; end

        # 

        # LABEL: KinesisAnim
        # 	battle_anim KINESIS, SUBANIM_0_STAR_TWICE, 0, 8

        # 	db -1 ; end

        # 

        # LABEL: SoftboiledAnim
        # 	battle_anim LEECH_SEED, SE_SLIDE_MON_HALF_OFF

        # 	battle_anim SOFTBOILED, SUBANIM_0_EGG_SHAKING, 0, 8

        # 	battle_anim NO_MOVE, SE_LIGHT_SCREEN_PALETTE

        # 	battle_anim NO_MOVE, SE_SPIRAL_BALLS_INWARD

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	battle_anim NO_MOVE, SE_SHOW_MON_PIC

        # 	db -1 ; end

        # 

        # LABEL: HiJumpKickAnim
        # 	battle_anim HI_JUMP_KICK, SUBANIM_1_STAR_BIG_MOVING, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: GlareAnim
        # 	battle_anim LEECH_SEED, SE_DARK_SCREEN_PALETTE

        # 	battle_anim GLARE, SE_DARK_SCREEN_FLASH

        # 	battle_anim NO_MOVE, SE_DARK_SCREEN_FLASH

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: DreamEaterAnim
        # 	battle_anim DREAM_EATER, SE_FLASH_SCREEN_LONG

        # 	battle_anim DREAM_EATER, SE_DARK_SCREEN_PALETTE

        # 	battle_anim DREAM_EATER, SUBANIM_0_STAR_THRICE, 0, 8

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: PoisonGasAnim
        # 	battle_anim POISON_GAS, SUBANIM_1_CLOUD_TOSS, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: BarrageAnim
        # 	battle_anim BARRAGE, SUBANIM_1_CIRCLE_BLACK_TOSS, 1, 3

        # 	battle_anim NO_MOVE, SUBANIM_0_STAR_HIGH, 0, 5

        # 	db -1 ; end

        # 

        # LABEL: LeechLifeAnim
        # 	battle_anim LEECH_LIFE, SUBANIM_0_STAR_THRICE, 0, 8

        # 	battle_anim NO_MOVE, SE_DARK_SCREEN_FLASH

        # 	battle_anim NO_MOVE, SUBANIM_0_CIRCLES_1_SQUARES_CENTERING_ENEMY, 0, 6

        # 	battle_anim NO_MOVE, SUBANIM_0_CIRCLE_1_SQUARE_TOSS_BACK, 0, 6

        # 	battle_anim NO_MOVE, SE_DARK_SCREEN_FLASH

        # 	db -1 ; end

        # 

        # LABEL: LovelyKissAnim
        # 	battle_anim LOVELY_KISS, SUBANIM_0_HEART_1_MUSIC, 0, 6

        # 	db -1 ; end

        # 

        # LABEL: SkyAttackAnim
        # 	battle_anim SKY_ATTACK, SE_SQUISH_MON_PIC

        # 	battle_anim NO_MOVE, SE_SHOOT_BALLS_UPWARD

        # 	battle_anim HI_JUMP_KICK, SUBANIM_1_STAR_BIG_MOVING, 1, 6

        # 	battle_anim NO_MOVE, SE_SHOW_MON_PIC

        # 	db -1 ; end

        # 

        # LABEL: TransformAnim
        # 	battle_anim TRANSFORM, SUBANIM_0_CIRCLES_1_SQUARES_CENTERING_ENEMY, 1, 6

        # 	battle_anim TRANSFORM, SUBANIM_0_CIRCLE_1_SQUARE_TOSS_BACK, 1, 4

        # 	battle_anim NO_MOVE, SUBANIM_0_BALL_POOF, 0, 8

        # 	battle_anim NO_MOVE, SE_TRANSFORM_MON

        # 	db -1 ; end

        # 

        # LABEL: BubbleAnim
        # 	battle_anim BUBBLE, SUBANIM_0_WATER_BUBBLES, 0, 22

        # 	db -1 ; end

        # 

        # LABEL: DizzyPunchAnim
        # 	battle_anim DIZZY_PUNCH, SUBANIM_0_BIRDIES_CIRCLING_ENEMY, 0, 6

        # 	battle_anim DIZZY_PUNCH, SUBANIM_0_BIRDIES_CIRCLING_ENEMY, 0, 6

        # 	battle_anim DIZZY_PUNCH, SUBANIM_0_BIRDIES_CIRCLING_ENEMY, 0, 6

        # 	battle_anim DOUBLESLAP, SUBANIM_0_STAR_THRICE, 0, 6

        # 	db -1 ; end

        # 

        # LABEL: SporeAnim
        # 	battle_anim SPORE, SUBANIM_0_CIRCLES_FALLING, 0, 6

        # 	db -1 ; end

        # 

        # LABEL: FlashAnim
        # 	battle_anim LEECH_SEED, SE_LIGHT_SCREEN_PALETTE

        # 	battle_anim GLARE, SE_DARK_SCREEN_FLASH

        # 	battle_anim NO_MOVE, SE_DARK_SCREEN_FLASH

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: PsywaveAnim
        # 	battle_anim SUPERSONIC, SUBANIM_0_SOUND_WAVE, 0, 6

        # 	battle_anim CONFUSION, SE_WAVY_SCREEN

        # 	db -1 ; end

        # 

        # LABEL: SplashAnim
        # 	battle_anim SPLASH, SE_BOUNCE_UP_AND_DOWN

        # 	db -1 ; end

        # 

        # LABEL: AcidArmorAnim
        # 	battle_anim ACID_ARMOR, SE_SLIDE_MON_DOWN_AND_HIDE

        # 	db -1 ; end

        # 

        # LABEL: CrabHammerAnim
        # 	battle_anim CRABHAMMER, SUBANIM_1_STAR_BIG, 1, 6

        # 	battle_anim NO_MOVE, SUBANIM_0_SLICE_BOTH_SIDES, 0, 6

        # 	db -1 ; end

        # 

        # LABEL: ExplosionAnim
        # 	battle_anim EXPLOSION, SUBANIM_1_SELFDESTRUCT, 1, 3

        # 	db -1 ; end

        # 

        # LABEL: FurySwipesAnim
        # 	battle_anim FURY_SWIPES, SUBANIM_0_SCRATCHES, 0, 4

        # 	db -1 ; end

        # 

        # LABEL: BonemerangAnim
        # 	battle_anim BONEMERANG, SUBANIM_0_STAR_THRICE, 0, 6

        # 	db -1 ; end

        # 

        # LABEL: RestAnim
        # 	battle_anim REST, SUBANIM_0_STATUS_SLEEP, 0, 16

        # 	battle_anim REST, SUBANIM_0_STATUS_SLEEP, 0, 16

        # 	db -1 ; end

        # 

        # LABEL: RockSlideAnim
        # 	battle_anim ROCK_SLIDE, SUBANIM_0_ROCKS_LIFT, 0, 4

        # 	battle_anim ROCK_SLIDE, SUBANIM_0_ROCKS_TOSS, 0, 3

        # 	battle_anim HYPER_FANG, SUBANIM_1_STAR_BIG_MOVING, 1, 6

        # 	db -1 ; end

        # 

        # LABEL: HyperFangAnim
        # 	battle_anim HYPER_FANG, SUBANIM_0_STAR_THRICE, 0, 6

        # 	db -1 ; end

        # 

        # LABEL: SharpenAnim
        # 	battle_anim SHARPEN, SE_LIGHT_SCREEN_PALETTE

        # 	battle_anim NO_MOVE, SUBANIM_0_CIRCLE_1_SQUARE_CLOSING, 1, 6

        # 	battle_anim NO_MOVE, SE_DARK_SCREEN_FLASH

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: ConversionAnim
        # 	battle_anim CONVERSION, SE_DARK_SCREEN_FLASH

        # 	battle_anim NO_MOVE, SUBANIM_0_CIRCLES_1_SQUARES_CENTERING_ENEMY, 1, 6

        # 	battle_anim NO_MOVE, SUBANIM_0_CIRCLE_1_SQUARE_TOSS_BACK, 1, 6

        # 	battle_anim NO_MOVE, SE_DARK_SCREEN_FLASH

        # 	db -1 ; end

        # 

        # LABEL: TriAttackAnim
        # 	battle_anim TRI_ATTACK, SE_DARK_SCREEN_FLASH

        # 	battle_anim NO_MOVE, SUBANIM_1_TRIANGLE_TOSS, 1, 6

        # 	battle_anim NO_MOVE, SE_DARK_SCREEN_FLASH

        # 	db -1 ; end

        # 

        # LABEL: SuperFangAnim
        # 	battle_anim LEECH_SEED, SE_DARK_SCREEN_PALETTE

        # 	battle_anim SUPER_FANG, SUBANIM_1_STAR_BIG_MOVING, 1, 6

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: SlashAnim
        # 	battle_anim SLASH, SUBANIM_0_SCRATCHES, 0, 6

        # 	db -1 ; end

        # 

        # LABEL: SubstituteAnim
        # 	battle_anim SUBSTITUTE, SE_SLIDE_MON_OFF

        # 	battle_anim NO_MOVE, SUBANIM_0_BALL_POOF, 0, 8

        # 	battle_anim NO_MOVE, SE_SUBSTITUTE_MON

        # 	db -1 ; end

        # 

        # LABEL: BallTossAnim
        # 	battle_anim NO_MOVE, SUBANIM_0_BALL_TOSS_HIGH, 0, 3

        # 	db -1 ; end

        # 

        # LABEL: GreatTossAnim
        # 	battle_anim NO_MOVE, SUBANIM_0_BALL_TOSS_MIDDLE, 0, 3

        # 	db -1 ; end

        # 

        # LABEL: UltraTossAnim
        # 	battle_anim NO_MOVE, SUBANIM_0_BALL_TOSS_LOW, 0, 2

        # 	db -1 ; end

        # 

        # LABEL: BallShakeAnim
        # 	battle_anim NO_MOVE, SUBANIM_0_BALL_SHAKE_ENEMY, 0, 4

        # 	db -1 ; end

        # 

        # LABEL: BallPoofAnim
        # 	battle_anim NO_MOVE, SUBANIM_0_BALL_POOF_ENEMY, 0, 4

        # 	db -1 ; end

        # 

        # LABEL: ShowPicAnim
        # 	battle_anim NO_MOVE, SE_SHOW_ENEMY_MON_PIC

        # 	db -1 ; end

        # 

        # LABEL: HidePicAnim
        # 	battle_anim NO_MOVE, SE_HIDE_ENEMY_MON_PIC

        # 	db -1 ; end

        # 

        # LABEL: EnemyFlashAnim
        # 	battle_anim NO_MOVE, SE_SHOW_MON_PIC

        # 	db -1 ; end

        # 

        # LABEL: PlayerFlashAnim
        # 	battle_anim NO_MOVE, SE_FLASH_MON_PIC

        # 	db -1 ; end

        # 

        # LABEL: EnemyHUDShakeAnim
        # 	battle_anim NO_MOVE, SE_SHAKE_ENEMY_HUD

        # 	db -1 ; end

        # 

        # LABEL: TradeBallDropAnim
        # 	battle_anim NO_MOVE, SUBANIM_2_TRADE_BALL_DROP, 2, 6

        # 	db -1 ; end

        # 

        # LABEL: TradeBallAppear1Anim
        # 	battle_anim NO_MOVE, SUBANIM_2_TRADE_BALL_SHAKE, 2, 4

        # 	db -1 ; end

        # 

        # LABEL: TradeBallAppear2Anim
        # 	battle_anim NO_MOVE, SUBANIM_2_TRADE_BALL_APPEAR, 2, 6

        # 	db -1 ; end

        # 

        # LABEL: TradeBallPoofAnim
        # 	battle_anim NO_MOVE, SUBANIM_2_TRADE_BALL_POOF, 2, 6

        # 	db -1 ; end

        # 

        # LABEL: XStatItemAnim
        # 	battle_anim NO_MOVE, SE_LIGHT_SCREEN_PALETTE

        # 	battle_anim NO_MOVE, SE_SPIRAL_BALLS_INWARD

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: ShrinkingSquareAnim
        # 	battle_anim NO_MOVE, SE_LIGHT_SCREEN_PALETTE

        # 	battle_anim NO_MOVE, SUBANIM_0_CIRCLE_1_SQUARE_CLOSING, 1, 6

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: XStatItemBlackAnim
        # 	battle_anim NO_MOVE, SE_DARKEN_MON_PALETTE

        # 	battle_anim NO_MOVE, SE_SPIRAL_BALLS_INWARD

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: ShrinkingSquareBlackAnim
        # 	battle_anim NO_MOVE, SE_DARKEN_MON_PALETTE

        # 	battle_anim NO_MOVE, SUBANIM_0_CIRCLE_1_SQUARE_CLOSING, 1, 6

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: UnusedAnim
        # 	battle_anim NO_MOVE, SE_LIGHT_SCREEN_PALETTE

        # 	battle_anim NO_MOVE, SE_SHOOT_MANY_BALLS_UPWARD

        # 	battle_anim NO_MOVE, SE_RESET_SCREEN_PALETTE

        # 	db -1 ; end

        # 

        # LABEL: ParalyzeAnim
        # 	battle_anim BIND, SUBANIM_0_STATUS_PARALYZED, 0, 4

        # 	battle_anim BIND, SUBANIM_0_STATUS_PARALYZED, 0, 4

        # 	db -1 ; end

        # 

        # LABEL: PoisonAnim
        # 	battle_anim BIND, SUBANIM_0_STATUS_POISONED, 0, 8

        # 	battle_anim BIND, SUBANIM_0_STATUS_POISONED, 0, 8

        # 	db -1 ; end

        # 

        # LABEL: SleepPlayerAnim
        # 	battle_anim REST, SUBANIM_0_STATUS_SLEEP, 0, 16

        # 	battle_anim REST, SUBANIM_0_STATUS_SLEEP, 0, 16

        # 	db -1 ; end

        # 

        # LABEL: SleepEnemyAnim
        # 	battle_anim REST, SUBANIM_0_STATUS_SLEEP_ENEMY, 0, 16

        # 	battle_anim REST, SUBANIM_0_STATUS_SLEEP_ENEMY, 0, 16

        # 	db -1 ; end

        # 

        # LABEL: ConfusedPlayerAnim
        # 	battle_anim AMNESIA, SUBANIM_0_STATUS_CONFUSED, 0, 8

        # 	battle_anim AMNESIA, SUBANIM_0_STATUS_CONFUSED, 0, 8

        # 	db -1 ; end

        # 

        # LABEL: ConfusedEnemyAnim
        # 	battle_anim AMNESIA, SUBANIM_0_STATUS_CONFUSED_ENEMY, 0, 8

        # 	battle_anim AMNESIA, SUBANIM_0_STATUS_CONFUSED_ENEMY, 0, 8

        # 	db -1 ; end

        # 

        # LABEL: BallBlockAnim
        # 	battle_anim NO_MOVE, SUBANIM_0_BALL_BLOCK, 0, 3

        # 	db -1 ; end

        # 

        # LABEL: SlideDownAnim
        # 	battle_anim DIG, SE_SLIDE_MON_DOWN

        # 	db -1 ; end

        # 

        # LABEL: ShakeScreenAnim
        # 	battle_anim NO_MOVE, SE_SHAKE_SCREEN

        # 	db -1 ; end

        # 

        # LABEL: ThrowRockAnim
        # 	battle_anim BARRAGE, SUBANIM_0_SAFARI_ROCK, 0, 3

        # 	db -1 ; end

        # 

        # LABEL: ThrowBaitAnim
        # 	battle_anim BARRAGE, SUBANIM_0_SAFARI_BAIT, 0, 3

        # 	db -1 ; end


