class Z80_data_text_text_3:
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
        # LABEL: _FileDataDestroyedText:
        # 	text "The file data is"

        # 	line "destroyed!"

        # 	prompt

        # 

        # LABEL: _WouldYouLikeToSaveText:
        # 	text "Would you like to"

        # 	line "SAVE the game?"

        # 	done

        # 

        # LABEL: _GameSavedText:
        # 	text "<PLAYER> saved"

        # 	line "the game!"

        # 	done

        # 

        # LABEL: _OlderFileWillBeErasedText:
        # 	text "The older file"

        # 	line "will be erased to"

        # 	cont "save. Okay?"

        # 	done

        # 

        # LABEL: _WhenYouChangeBoxText:
        # 	text "When you change a"

        # 	line "#MON BOX, data"

        # 	cont "will be saved."

        # 

        # 	para "Is that okay?"

        # 	done

        # 

        # LABEL: _ChooseABoxText:
        # 	text "Choose a"

        # 	line "<PKMN> BOX.@"

        # 	text_end

        # 

        # LABEL: _EvolvedText:
        # 	text_ram wStringBuffer

        # 	text " evolved"

        # 	done

        # 

        # LABEL: _IntoText:
        # 	text_start

        # 	line "into @"

        # 	text_ram wNameBuffer

        # 	text "!"

        # 	done

        # 

        # LABEL: _StoppedEvolvingText:
        # 	text "Huh? @"

        # 	text_ram wStringBuffer

        # 	text_start

        # 	line "stopped evolving!"

        # 	prompt

        # 

        # LABEL: _IsEvolvingText:
        # 	text "What? @"

        # 	text_ram wStringBuffer

        # 	text_start

        # 	line "is evolving!"

        # 	done

        # 

        # LABEL: _FellAsleepText:
        # 	text "<TARGET>"

        # 	line "fell asleep!"

        # 	prompt

        # 

        # LABEL: _AlreadyAsleepText:
        # 	text "<TARGET>'s"

        # 	line "already asleep!"

        # 	prompt

        # 

        # LABEL: _PoisonedText:
        # 	text "<TARGET>"

        # 	line "was poisoned!"

        # 	prompt

        # 

        # LABEL: _BadlyPoisonedText:
        # 	text "<TARGET>'s"

        # 	line "badly poisoned!"

        # 	prompt

        # 

        # LABEL: _BurnedText:
        # 	text "<TARGET>"

        # 	line "was burned!"

        # 	prompt

        # 

        # LABEL: _FrozenText:
        # 	text "<TARGET>"

        # 	line "was frozen solid!"

        # 	prompt

        # 

        # LABEL: _FireDefrostedText:
        # 	text "Fire defrosted"

        # 	line "<TARGET>!"

        # 	prompt

        # 

        # LABEL: _MonsStatsRoseText:
        # 	text "<USER>'s"

        # 	line "@"

        # 	text_ram wStringBuffer

        # 	text "@"

        # 	text_end

        # 

        # LABEL: _GreatlyRoseText:
        # 	text "<SCROLL>greatly@"

        # 	text_end

        # 

        # LABEL: _RoseText:
        # 	text " rose!"

        # 	prompt

        # 

        # LABEL: _MonsStatsFellText:
        # 	text "<TARGET>'s"

        # 	line "@"

        # 	text_ram wStringBuffer

        # 	text "@"

        # 	text_end

        # 

        # LABEL: _GreatlyFellText:
        # 	text "<SCROLL>greatly@"

        # 	text_end

        # 

        # LABEL: _FellText:
        # 	text " fell!"

        # 	prompt

        # 

        # LABEL: _RanFromBattleText:
        # 	text "<USER>"

        # 	line "ran from battle!"

        # 	prompt

        # 

        # LABEL: _RanAwayScaredText:
        # 	text "<TARGET>"

        # 	line "ran away scared!"

        # 	prompt

        # 

        # LABEL: _WasBlownAwayText:
        # 	text "<TARGET>"

        # 	line "was blown away!"

        # 	prompt

        # 

        # LABEL: _ChargeMoveEffectText:
        # 	text "<USER>@"

        # 	text_end

        # 

        # LABEL: _MadeWhirlwindText:
        # 	text_start

        # 	line "made a whirlwind!"

        # 	prompt

        # 

        # LABEL: _TookInSunlightText:
        # 	text_start

        # 	line "took in sunlight!"

        # 	prompt

        # 

        # LABEL: _LoweredItsHeadText:
        # 	text_start

        # 	line "lowered its head!"

        # 	prompt

        # 

        # LABEL: _SkyAttackGlowingText:
        # 	text_start

        # 	line "is glowing!"

        # 	prompt

        # 

        # LABEL: _FlewUpHighText:
        # 	text_start

        # 	line "flew up high!"

        # 	prompt

        # 

        # LABEL: _DugAHoleText:
        # 	text_start

        # 	line "dug a hole!"

        # 	prompt

        # 

        # LABEL: _BecameConfusedText:
        # 	text "<TARGET>"

        # 	line "became confused!"

        # 	prompt

        # 

        # LABEL: _MimicLearnedMoveText:
        # 	text "<USER>"

        # 	line "learned"

        # 	cont "@"

        # 	text_ram wNameBuffer

        # 	text "!"

        # 	prompt

        # 

        # LABEL: _MoveWasDisabledText:
        # 	text "<TARGET>'s"

        # 	line "@"

        # 	text_ram wNameBuffer

        # 	text " was"

        # 	cont "disabled!"

        # 	prompt

        # 

        # LABEL: _NothingHappenedText:
        # 	text "Nothing happened!"

        # 	prompt

        # 

        # LABEL: _NoEffectText:
        # 	text "No effect!"

        # 	prompt

        # 

        # LABEL: _ButItFailedText:
        # 	text "But, it failed! "

        # 	prompt

        # 

        # LABEL: _DidntAffectText:
        # 	text "It didn't affect"

        # 	line "<TARGET>!"

        # 	prompt

        # 

        # LABEL: _IsUnaffectedText:
        # 	text "<TARGET>"

        # 	line "is unaffected!"

        # 	prompt

        # 

        # LABEL: _ParalyzedMayNotAttackText:
        # 	text "<TARGET>'s"

        # 	line "paralyzed! It may"

        # 	cont "not attack!"

        # 	prompt

        # 

        # LABEL: _SubstituteText:
        # 	text "It created a"

        # 	line "SUBSTITUTE!"

        # 	prompt

        # 

        # LABEL: _HasSubstituteText:
        # 	text "<USER>"

        # 	line "has a SUBSTITUTE!"

        # 	prompt

        # 

        # LABEL: _TooWeakSubstituteText:
        # 	text "Too weak to make"

        # 	line "a SUBSTITUTE!"

        # 	prompt

        # 

        # LABEL: _CoinsScatteredText:
        # 	text "Coins scattered"

        # 	line "everywhere!"

        # 	prompt

        # 

        # LABEL: _GettingPumpedText:
        # 	text "<USER>'s"

        # 	line "getting pumped!"

        # 	prompt

        # 

        # LABEL: _WasSeededText:
        # 	text "<TARGET>"

        # 	line "was seeded!"

        # 	prompt

        # 

        # LABEL: _EvadedAttackText:
        # 	text "<TARGET>"

        # 	line "evaded attack!"

        # 	prompt

        # 

        # LABEL: _HitWithRecoilText:
        # 	text "<USER>'s"

        # 	line "hit with recoil!"

        # 	prompt

        # 

        # LABEL: _ConvertedTypeText:
        # 	text "Converted type to"

        # 	line "<TARGET>'s!"

        # 	prompt

        # 

        # LABEL: _StatusChangesEliminatedText:
        # 	text "All STATUS changes"

        # 	line "are eliminated!"

        # 	prompt

        # 

        # LABEL: _StartedSleepingEffect:
        # 	text "<USER>"

        # 	line "started sleeping!"

        # 	done

        # 

        # LABEL: _FellAsleepBecameHealthyText:
        # 	text "<USER>"

        # 	line "fell asleep and"

        # 	cont "became healthy!"

        # 	done

        # 

        # LABEL: _RegainedHealthText:
        # 	text "<USER>"

        # 	line "regained health!"

        # 	prompt

        # 

        # LABEL: _TransformedText:
        # 	text "<USER>"

        # 	line "transformed into"

        # 	cont "@"

        # 	text_ram wNameBuffer

        # 	text "!"

        # 	prompt

        # 

        # LABEL: _LightScreenProtectedText:
        # 	text "<USER>'s"

        # 	line "protected against"

        # 	cont "special attacks!"

        # 	prompt

        # 

        # LABEL: _ReflectGainedArmorText:
        # 	text "<USER>"

        # 	line "gained armor!"

        # 	prompt

        # 

        # LABEL: _ShroudedInMistText:
        # 	text "<USER>'s"

        # 	line "shrouded in mist!"

        # 	prompt

        # 

        # LABEL: _SuckedHealthText:
        # 	text "Sucked health from"

        # 	line "<TARGET>!"

        # 	prompt

        # 

        # LABEL: _DreamWasEatenText:
        # 	text "<TARGET>'s"

        # 	line "dream was eaten!"

        # 	prompt

        # 

        # LABEL: _TradeCenterOpponentText:
        # 	text "!"

        # 	done

        # 

        # LABEL: _ColosseumOpponentText:
        # 	text "!"

        # 	done


