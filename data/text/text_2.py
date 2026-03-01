class Z80_data_text_text_2:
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
        # LABEL: _AIBattleWithdrawText:
        # 	text_ram wTrainerName

        # 	text " with-"

        # 	line "drew @"

        # 	text_ram wEnemyMonNick

        # 	text "!"

        # 	prompt

        # 

        # LABEL: _AIBattleUseItemText:
        # 	text_ram wTrainerName

        # 	text_start

        # 	line "used @"

        # 	text_ram wNameBuffer

        # 	text_start

        # 	cont "on @"

        # 	text_ram wEnemyMonNick

        # 	text "!"

        # 	prompt

        # 

        # LABEL: _TradeWentToText:
        # 	text_ram wStringBuffer

        # 	text " went"

        # 	line "to @"

        # 	text_ram wLinkEnemyTrainerName

        # 	text "."

        # 	done

        # 

        # LABEL: _TradeForText:
        # 	text "For <PLAYER>'s"

        # 	line "@"

        # 	text_ram wStringBuffer

        # 	text ","

        # 	done

        # 

        # LABEL: _TradeSendsText:
        # 	text_ram wLinkEnemyTrainerName

        # 	text " sends"

        # 	line "@"

        # 	text_ram wNameBuffer

        # 	text "."

        # 	done

        # 

        # LABEL: _TradeWavesFarewellText:
        # 	text_ram wLinkEnemyTrainerName

        # 	text " waves"

        # 	line "farewell as"

        # 	done

        # 

        # LABEL: _TradeTransferredText:
        # 	text_ram wNameBuffer

        # 	text " is"

        # 	line "transferred."

        # 	done

        # 

        # LABEL: _TradeTakeCareText:
        # 	text "Take good care of"

        # 	line "@"

        # 	text_ram wNameBuffer

        # 	text "."

        # 	done

        # 

        # LABEL: _TradeWillTradeText:
        # 	text_ram wLinkEnemyTrainerName

        # 	text " will"

        # 	line "trade @"

        # 	text_ram wNameBuffer

        # 	text_start

        # 	done

        # 

        # LABEL: _TradeforText:
        # 	text "for <PLAYER>'s"

        # 	line "@"

        # 	text_ram wStringBuffer

        # 	text "."

        # 	done

        # 

        # LABEL: _PlaySlotMachineText:
        # 	text "A slot machine!"

        # 	line "Want to play?"

        # 	done

        # 

        # LABEL: _OutOfCoinsSlotMachineText:
        # 	text "Darn!"

        # 	line "Ran out of coins!"

        # 	done

        # 

        # LABEL: _BetHowManySlotMachineText:
        # 	text "Bet how many"

        # 	line "coins?"

        # 	done

        # 

        # LABEL: _StartSlotMachineText:
        # 	text "Start!"

        # 	done

        # 

        # LABEL: _NotEnoughCoinsSlotMachineText:
        # 	text "Not enough"

        # 	line "coins!"

        # 	prompt

        # 

        # LABEL: _OneMoreGoSlotMachineText:
        # 	text "One more "

        # 	line "go?"

        # 	done

        # 

        # LABEL: _LinedUpText:
        # 	text " lined up!"

        # 	line "Scored @"

        # 	text_ram wStringBuffer

        # 	text " coins!"

        # 	done

        # 

        # LABEL: _NotThisTimeText:
        # 	text "Not this time!"

        # 	prompt

        # 

        # LABEL: _YeahText:
        # 	text "Yeah!@"

        # 	text_end

        # 

        # LABEL: _DexSeenOwnedText:
        # 	text "#DEX   Seen:@"

        # 	text_decimal wDexRatingNumMonsSeen, 1, 3

        # 	text_start

        # 	line "         Owned:@"

        # 	text_decimal wDexRatingNumMonsOwned, 1, 3

        # 	text_end

        # 

        # LABEL: _DexRatingText:
        # 	text "#DEX Rating<COLON>"

        # 	done

        # 

        # LABEL: _GymStatueText1:
        # 	text_ram wGymCityName

        # 	text_start

        # 	line "#MON GYM"

        # 	cont "LEADER: @"

        # 	text_ram wGymLeaderName

        # 	text_start

        # 

        # 	para "WINNING TRAINERS:"

        # 	line "<RIVAL>"

        # 	done

        # 

        # LABEL: _GymStatueText2:
        # 	text_ram wGymCityName

        # 	text_start

        # 	line "#MON GYM"

        # 	cont "LEADER: @"

        # 	text_ram wGymLeaderName

        # 	text_start

        # 

        # 	para "WINNING TRAINERS:"

        # 	line "<RIVAL>"

        # 	cont "<PLAYER>"

        # 	done

        # 

        # LABEL: _ViridianCityPokecenterGuyText:
        # 	text "#MON CENTERs"

        # 	line "heal your tired,"

        # 	cont "hurt or fainted"

        # 	cont "#MON!"

        # 	done

        # 

        # LABEL: _PewterCityPokecenterGuyText:
        # 	text "Yawn!"

        # 

        # 	para "When JIGGLYPUFF"

        # 	line "sings, #MON"

        # 	cont "get drowsy..."

        # 

        # 	para "...Me too..."

        # 	line "Snore..."

        # 	done

        # 

        # LABEL: _CeruleanPokecenterGuyText:
        # 	text "BILL has lots of"

        # 	line "#MON!"

        # 

        # 	para "He collects rare"

        # 	line "ones too!"

        # 	done

        # 

        # LABEL: _LavenderPokecenterGuyText:
        # 	text "CUBONEs wear"

        # 	line "skulls, right?"

        # 

        # 	para "People will pay a"

        # 	line "lot for one!"

        # 	done

        # 

        # LABEL: _MtMoonPokecenterBenchGuyText:
        # 	text "If you have too"

        # 	line "many #MON, you"

        # 	cont "should store them"

        # 	cont "via PC!"

        # 	done

        # 

        # LABEL: _RockTunnelPokecenterGuyText:
        # 	text "I heard that"

        # 	line "GHOSTs haunt"

        # 	cont "LAVENDER TOWN!"

        # 	done

        # 

        # LABEL: _UnusedBenchGuyText1:
        # 	text "I wish I could"

        # 	line "catch #MON."

        # 	done

        # 

        # LABEL: _UnusedBenchGuyText2:
        # 	text "I'm tired from"

        # 	line "all the fun..."

        # 	done

        # 

        # LABEL: _UnusedBenchGuyText3:
        # 	text "SILPH's manager"

        # 	line "is hiding in the"

        # 	cont "SAFARI ZONE."

        # 	done

        # 

        # LABEL: _VermilionPokecenterGuyText:
        # 	text "It is true that a"

        # 	line "higher level"

        # 	cont "#MON will be"

        # 	cont "more powerful..."

        # 

        # 	para "But, all #MON"

        # 	line "will have weak"

        # 	cont "points against"

        # 	cont "specific types."

        # 

        # 	para "So, there is no"

        # 	line "universally"

        # 	cont "strong #MON."

        # 	done

        # 

        # LABEL: _CeladonCityPokecenterGuyText:
        # 	text "If I had a BIKE,"

        # 	line "I would go to"

        # 	cont "CYCLING ROAD!"

        # 	done

        # 

        # LABEL: _FuchsiaCityPokecenterGuyText:
        # 	text "If you're studying "

        # 	line "#MON, visit"

        # 	cont "the SAFARI ZONE."

        # 

        # 	para "It has all sorts"

        # 	line "of rare #MON."

        # 	done

        # 

        # LABEL: _CinnabarPokecenterGuyText:
        # 	text "#MON can still"

        # 	line "learn techniques"

        # 	cont "after canceling"

        # 	cont "evolution."

        # 

        # 	para "Evolution can wait"

        # 	line "until new moves"

        # 	cont "have been learned."

        # 	done

        # 

        # LABEL: _SaffronCityPokecenterGuyText1:
        # 	text "It would be great"

        # 	line "if the ELITE FOUR"

        # 	cont "came and stomped"

        # 	cont "TEAM ROCKET!"

        # 	done

        # 

        # LABEL: _SaffronCityPokecenterGuyText2:
        # 	text "TEAM ROCKET took"

        # 	line "off! We can go"

        # 	cont "out safely again!"

        # 	cont "That's great!"

        # 	done

        # 

        # LABEL: _CeladonCityHotelText:
        # 	text "My sis brought me"

        # 	line "on this vacation!"

        # 	done

        # 

        # LABEL: _BookcaseText:
        # 	text "Crammed full of"

        # 	line "#MON books!"

        # 	done

        # 

        # LABEL: _NewBicycleText:
        # 	text "A shiny new"

        # 	line "BICYCLE!"

        # 	done

        # 

        # LABEL: _PushStartText:
        # 	text "Push START to"

        # 	line "open the MENU!"

        # 	done

        # 

        # LABEL: _SaveOptionText:
        # 	text "The SAVE option is"

        # 	line "on the MENU"

        # 	cont "screen."

        # 	done

        # 

        # LABEL: _StrengthsAndWeaknessesText:
        # 	text "All #MON types"

        # 	line "have strong and"

        # 	cont "weak points"

        # 	cont "against others."

        # 	done

        # 

        # LABEL: _TimesUpText:
        # 	text "PA: Ding-dong!"

        # 

        # 	para "Time's up!"

        # 	prompt

        # 

        # LABEL: _GameOverText:
        # 	text "PA: Your SAFARI"

        # 	line "GAME is over!"

        # 	done

        # 

        # LABEL: _CinnabarGymQuizIntroText:
        # 	text "#MON Quiz!"

        # 

        # 	para "Get it right and"

        # 	line "the door opens to"

        # 	cont "the next room!"

        # 

        # 	para "Get it wrong and"

        # 	line "face a trainer!"

        # 

        # 	para "If you want to"

        # 	line "conserve your"

        # 	cont "#MON for the"

        # 	cont "GYM LEADER..."

        # 

        # 	para "Then get it right!"

        # 	line "Here we go!"

        # 	prompt

        # 

        # LABEL: _CinnabarQuizQuestionsText1:
        # 	text "CATERPIE evolves"

        # 	line "into BUTTERFREE?"

        # 	done

        # 

        # LABEL: _CinnabarQuizQuestionsText2:
        # 	text "There are 9"

        # 	line "certified #MON"

        # 	cont "LEAGUE BADGEs?"

        # 	done

        # 

        # LABEL: _CinnabarQuizQuestionsText3:
        # 	text "POLIWAG evolves 3"

        # 	line "times?"

        # 	done

        # 

        # LABEL: _CinnabarQuizQuestionsText4:
        # 	text "Are thunder moves"

        # 	line "effective against"

        # 	cont "ground element-"

        # 	cont "type #MON?"

        # 	done

        # 

        # LABEL: _CinnabarQuizQuestionsText5:
        # 	text "#MON of the"

        # 	line "same kind and"

        # 	cont "level are not"

        # 	cont "identical?"

        # 	done

        # 

        # LABEL: _CinnabarQuizQuestionsText6:
        # 	text "TM28 contains"

        # 	line "TOMBSTONER?"

        # 	done

        # 

        # LABEL: _CinnabarGymQuizCorrectText:
        # 	text "You're absolutely"

        # 	line "correct!"

        # 

        # 	para "Go on through!@"

        # 	text_end

        # 

        # LABEL: _CinnabarGymQuizIncorrectText:
        # 	text "Sorry! Bad call!"

        # 	prompt

        # 

        # LABEL: _MagazinesText:
        # 	text "#MON magazines!"

        # 

        # 	para "#MON notebooks!"

        # 

        # 	para "#MON graphs!"

        # 	done

        # 

        # LABEL: _BillsHouseMonitorText:
        # 	text "TELEPORTER is"

        # 	line "displayed on the"

        # 	cont "PC monitor."

        # 	done

        # 

        # LABEL: _BillsHouseInitiatedText:
        # 	text "<PLAYER> initiated"

        # 	line "TELEPORTER's Cell"

        # 	cont "Separator!@"

        # 	text_end

        # 

        # LABEL: _BillsHousePokemonListText1:
        # 	text "BILL's favorite"

        # 	line "#MON list!"

        # 	prompt

        # 

        # LABEL: _BillsHousePokemonListText2:
        # 	text "Which #MON do"

        # 	line "you want to see?"

        # 	done

        # 

        # LABEL: _OakLabEmailText:
        # 	text "There's an e-mail"

        # 	line "message here!"

        # 

        # 	para "..."

        # 

        # 	para "Calling all"

        # 	line "#MON trainers!"

        # 

        # 	para "The elite trainers"

        # 	line "of #MON LEAGUE"

        # 	cont "are ready to take"

        # 	cont "on all comers!"

        # 

        # 	para "Bring your best"

        # 	line "#MON and see"

        # 	cont "how you rate as a"

        # 	cont "trainer!"

        # 

        # 	para "#MON LEAGUE HQ"

        # 	line "INDIGO PLATEAU"

        # 

        # 	para "PS: PROF.OAK,"

        # 	line "please visit us!"

        # 	cont "..."

        # 	done

        # 

        # LABEL: _GameCornerCoinCaseText:
        # 	text "A COIN CASE is"

        # 	line "required!"

        # 	done

        # 

        # LABEL: _GameCornerNoCoinsText:
        # 	text "You don't have"

        # 	line "any coins!"

        # 	done

        # 

        # LABEL: _GameCornerOutOfOrderText:
        # 	text "OUT OF ORDER"

        # 	line "This is broken."

        # 	done

        # 

        # LABEL: _GameCornerOutToLunchText:
        # 	text "OUT TO LUNCH"

        # 	line "This is reserved."

        # 	done

        # 

        # LABEL: _GameCornerSomeonesKeysText:
        # 	text "Someone's keys!"

        # 	line "They'll be back."

        # 	done

        # 

        # LABEL: _JustAMomentText:
        # 	text "Just a moment."

        # 	done

        # 

        # LABEL: TMNotebookText:
        # 	text "It's a pamphlet"

        # 	line "on TMs."

        # 

        # 	para "..."

        # 

        # 	para "There are 50 TMs"

        # 	line "in all."

        # 

        # 	para "There are also 5"

        # 	line "HMs that can be"

        # 	cont "used repeatedly."

        # 

        # 	para "SILPH CO.@"

        # 	text_end

        # 

        # LABEL: _TurnPageText:
        # 	text "Turn the page?"

        # 	done

        # 

        # LABEL: _ViridianSchoolNotebookText5:
        # 	text "GIRL: Hey! Don't"

        # 	line "look at my notes!@"

        # 	text_end

        # 

        # LABEL: _ViridianSchoolNotebookText1:
        # 	text "Looked at the"

        # 	line "notebook!"

        # 

        # 	para "First page..."

        # 

        # 	para "# BALLs are"

        # 	line "used to catch"

        # 	cont "#MON."

        # 

        # 	para "Up to 6 #MON"

        # 	line "can be carried."

        # 

        # 	para "People who raise"

        # 	line "and make #MON"

        # 	cont "fight are called"

        # 	cont "#MON trainers."

        # 	prompt

        # 

        # LABEL: _ViridianSchoolNotebookText2:
        # 	text "Second page..."

        # 

        # 	para "A healthy #MON"

        # 	line "may be hard to"

        # 	cont "catch, so weaken"

        # 	cont "it first!"

        # 

        # 	para "Poison, burns and"

        # 	line "other damage are"

        # 	cont "effective!"

        # 	prompt

        # 

        # LABEL: _ViridianSchoolNotebookText3:
        # 	text "Third page..."

        # 

        # 	para "#MON trainers"

        # 	line "seek others to"

        # 	cont "engage in #MON"

        # 	cont "fights."

        # 

        # 	para "Battles are"

        # 	line "constantly fought"

        # 	cont "at #MON GYMs."

        # 	prompt

        # 

        # LABEL: _ViridianSchoolNotebookText4:
        # 	text "Fourth page..."

        # 

        # 	para "The goal for"

        # 	line "#MON trainers"

        # 	cont "is to beat the "

        # 	cont "top 8 #MON"

        # 	cont "GYM LEADERs."

        # 

        # 	para "Do so to earn the"

        # 	line "right to face..."

        # 

        # 	para "The ELITE FOUR of"

        # 	line "#MON LEAGUE!"

        # 	prompt

        # 

        # LABEL: _EnemiesOnEverySideText:
        # 	text "Enemies on every"

        # 	line "side!"

        # 	done

        # 

        # LABEL: _WhatGoesAroundComesAroundText:
        # 	text "What goes around"

        # 	line "comes around!"

        # 	done

        # 

        # LABEL: _FightingDojoText:
        # 	text "FIGHTING DOJO"

        # 	done

        # 

        # LABEL: _IndigoPlateauHQText:
        # 	text "INDIGO PLATEAU"

        # 	line "#MON LEAGUE HQ"

        # 	done

        # 

        # LABEL: _RedBedroomSNESText:
        # 	text "<PLAYER> is"

        # 	line "playing the SNES!"

        # 	cont "...Okay!"

        # 	cont "It's time to go!"

        # 	done

        # 

        # LABEL: _Route15UpstairsBinocularsText:
        # 	text "Looked into the"

        # 	line "binoculars..."

        # 

        # 	para "A large, shining"

        # 	line "bird is flying"

        # 	cont "toward the sea."

        # 	done

        # 

        # LABEL: _AerodactylFossilText:
        # 	text "AERODACTYL Fossil"

        # 	line "A primitive and"

        # 	cont "rare #MON."

        # 	done

        # 

        # LABEL: _KabutopsFossilText:
        # 	text "KABUTOPS Fossil"

        # 	line "A primitive and"

        # 	cont "rare #MON."

        # 	done

        # 

        # LABEL: _LinkCableHelpText1:
        # 	text "TRAINER TIPS"

        # 

        # 	para "Using a Game Link"

        # 	line "Cable"

        # 	prompt

        # 

        # LABEL: _LinkCableHelpText2:
        # 	text "Which heading do"

        # 	line "you want to read?"

        # 	done

        # 

        # LABEL: _LinkCableInfoText1:
        # 	text "When you have"

        # 	line "linked your GAME"

        # 	cont "BOY with another"

        # 	cont "GAME BOY, talk to"

        # 	cont "the attendant on"

        # 	cont "the right in any"

        # 	cont "#MON CENTER."

        # 	prompt

        # 

        # LABEL: _LinkCableInfoText2:
        # 	text "COLOSSEUM lets"

        # 	line "you play against"

        # 	cont "a friend."

        # 	prompt

        # 

        # LABEL: _LinkCableInfoText3:
        # 	text "TRADE CENTER is"

        # 	line "used for trading"

        # 	cont "#MON."

        # 	prompt

        # 

        # LABEL: _ViridianSchoolBlackboardText1:
        # 	text "The blackboard"

        # 	line "describes #MON"

        # 	cont "STATUS changes"

        # 	cont "during battles."

        # 	prompt

        # 

        # LABEL: _ViridianSchoolBlackboardText2:
        # 	text "Which heading do"

        # 	line "you want to read?"

        # 	done

        # 

        # LABEL: _ViridianBlackboardSleepText:
        # 	text "A #MON can't"

        # 	line "attack if it's"

        # 	cont "asleep!"

        # 

        # 	para "#MON will stay"

        # 	line "asleep even after"

        # 	cont "battles."

        # 

        # 	para "Use AWAKENING to"

        # 	line "wake them up!"

        # 	prompt

        # 

        # LABEL: _ViridianBlackboardPoisonText:
        # 	text "When poisoned, a"

        # 	line "#MON's health"

        # 	cont "steadily drops."

        # 

        # 	para "Poison lingers"

        # 	line "after battles."

        # 

        # 	para "Use an ANTIDOTE"

        # 	line "to cure poison!"

        # 	prompt

        # 

        # LABEL: _ViridianBlackboardPrlzText:
        # 	text "Paralysis could"

        # 	line "make #MON"

        # 	cont "moves misfire!"

        # 

        # 	para "Paralysis remains"

        # 	line "after battles."

        # 

        # 	para "Use PARLYZ HEAL"

        # 	line "for treatment!"

        # 	prompt

        # 

        # LABEL: _ViridianBlackboardBurnText:
        # 	text "A burn reduces"

        # 	line "power and speed."

        # 	cont "It also causes"

        # 	cont "ongoing damage."

        # 

        # 	para "Burns remain"

        # 	line "after battles."

        # 

        # 	para "Use BURN HEAL to"

        # 	line "cure a burn!"

        # 	prompt

        # 

        # LABEL: _ViridianBlackboardFrozenText:
        # 	text "If frozen, a"

        # 	line "#MON becomes"

        # 	cont "totally immobile!"

        # 

        # 	para "It stays frozen"

        # 	line "even after the"

        # 	cont "battle ends."

        # 

        # 	para "Use ICE HEAL to"

        # 	line "thaw out #MON!"

        # 	prompt

        # 

        # LABEL: _VermilionGymTrashText:
        # 	text "Nope, there's"

        # 	line "only trash here."

        # 	done

        # 

        # LABEL: _VermilionGymTrashSuccessText1:
        # 	text "Hey! There's a"

        # 	line "switch under the"

        # 	cont "trash!"

        # 	cont "Turn it on!"

        # 

        # 	para "The 1st electric"

        # 	line "lock opened!@"

        # 	text_end

        # 

        # LABEL: _VermilionGymTrashSuccessText2:
        # 	text "Hey! There's"

        # 	line "another switch"

        # 	cont "under the trash!"

        # 	cont "Turn it on!"

        # 	prompt

        # 

        # LABEL: _VermilionGymTrashSuccessText3:
        # 	text "The 2nd electric"

        # 	line "lock opened!"

        # 

        # 	para "The motorized door"

        # 	line "opened!@"

        # 	text_end

        # 

        # LABEL: _VermilionGymTrashFailText:
        # 	text "Nope! There's"

        # 	line "only trash here."

        # 	cont "Hey! The electric"

        # 	cont "locks were reset!@"

        # 	text_end

        # 

        # LABEL: _FoundHiddenItemText:
        # 	text "<PLAYER> found"

        # 	line "@"

        # 	text_ram wNameBuffer

        # 	text "!@"

        # 	text_end

        # 

        # LABEL: _HiddenItemBagFullText:
        # 	text "But, <PLAYER> has"

        # 	line "no more room for"

        # 	cont "other items!"

        # 	done

        # 

        # LABEL: _FoundHiddenCoinsText:
        # 	text "<PLAYER> found"

        # 	line "@"

        # 	text_bcd hCoins, 2 | LEADING_ZEROES | LEFT_ALIGN

        # 	text " coins!@"

        # 	text_end

        # 

        # LABEL: _FoundHiddenCoins2Text:
        # 	text "<PLAYER> found"

        # 	line "@"

        # 	text_bcd hCoins, 2 | LEADING_ZEROES | LEFT_ALIGN

        # 	text " coins!@"

        # 	text_end

        # 

        # LABEL: _DroppedHiddenCoinsText:
        # 	text_start

        # 	para "Oops! Dropped"

        # 	line "some coins!"

        # 	done

        # 

        # LABEL: _IndigoPlateauStatuesText1:
        # 	text "INDIGO PLATEAU"

        # 	prompt

        # 

        # LABEL: _IndigoPlateauStatuesText2:
        # 	text "The ultimate goal"

        # 	line "of trainers!"

        # 	cont "#MON LEAGUE HQ"

        # 	done

        # 

        # LABEL: _IndigoPlateauStatuesText3:
        # 	text "The highest"

        # 	line "#MON authority"

        # 	cont "#MON LEAGUE HQ"

        # 	done

        # 

        # LABEL: _PokemonBooksText:
        # 	text "Crammed full of"

        # 	line "#MON books!"

        # 	done

        # 

        # LABEL: _DiglettSculptureText:
        # 	text "It's a sculpture"

        # 	line "of DIGLETT."

        # 	done

        # 

        # LABEL: _ElevatorText:
        # 	text "This is an"

        # 	line "elevator."

        # 	done

        # 

        # LABEL: _TownMapText:
        # 	text "A TOWN MAP.@"

        # 	text_end

        # 

        # LABEL: _PokemonStuffText:
        # 	text "Wow! Tons of"

        # 	line "#MON stuff!"

        # 	done

        # 

        # LABEL: _OutOfSafariBallsText:
        # 	text "PA: Ding-dong!"

        # 

        # 	para "You are out of"

        # 	line "SAFARI BALLs!"

        # 	prompt

        # 

        # LABEL: _WildRanText:
        # 	text "Wild @"

        # 	text_ram wEnemyMonNick

        # 	text_start

        # 	line "ran!"

        # 	prompt

        # 

        # LABEL: _EnemyRanText:
        # 	text "Enemy @"

        # 	text_ram wEnemyMonNick

        # 	text_start

        # 	line "ran!"

        # 	prompt

        # 

        # LABEL: _HurtByPoisonText:
        # 	text "<USER>'s"

        # 	line "hurt by poison!"

        # 	prompt

        # 

        # LABEL: _HurtByBurnText:
        # 	text "<USER>'s"

        # 	line "hurt by the burn!"

        # 	prompt

        # 

        # LABEL: _HurtByLeechSeedText:
        # 	text "LEECH SEED saps"

        # 	line "<USER>!"

        # 	prompt

        # 

        # LABEL: _EnemyMonFaintedText:
        # 	text "Enemy @"

        # 	text_ram wEnemyMonNick

        # 	text_start

        # 	line "fainted!"

        # 	prompt

        # 

        # LABEL: _MoneyForWinningText:
        # 	text "<PLAYER> got ¥@"

        # 	text_bcd wAmountMoneyWon, 3 | LEADING_ZEROES | LEFT_ALIGN

        # 	text_start

        # 	line "for winning!"

        # 	prompt

        # 

        # LABEL: _TrainerDefeatedText:
        # 	text "<PLAYER> defeated"

        # 	line "@"

        # 	text_ram wTrainerName

        # 	text "!"

        # 	prompt

        # 

        # LABEL: _PlayerMonFaintedText:
        # 	text_ram wBattleMonNick

        # 	text_start

        # 	line "fainted!"

        # 	prompt

        # 

        # LABEL: _UseNextMonText:
        # 	text "Use next #MON?"

        # 	done

        # 

        # LABEL: _Rival1WinText:
        # 	text "<RIVAL>: Yeah! Am"

        # 	line "I great or what?"

        # 	prompt

        # 

        # LABEL: _PlayerBlackedOutText2:
        # 	text "<PLAYER> is out of"

        # 	line "useable #MON!"

        # 

        # 	para "<PLAYER> blacked"

        # 	line "out!"

        # 	prompt

        # 

        # LABEL: _LinkBattleLostText:
        # 	text "<PLAYER> lost to"

        # 	line "@"

        # 	text_ram wTrainerName

        # 	text "!"

        # 	prompt

        # 

        # LABEL: _TrainerAboutToUseText:
        # 	text_ram wTrainerName

        # 	text " is"

        # 	line "about to use"

        # 	cont "@"

        # 	text_ram wEnemyMonNick

        # 	text "!"

        # 

        # 	para "Will <PLAYER>"

        # 	line "change #MON?"

        # 	done

        # 

        # LABEL: _TrainerSentOutText:
        # 	text_ram wTrainerName

        # 	text " sent"

        # 	line "out @"

        # 	text_ram wEnemyMonNick

        # 	text "!"

        # 	done

        # 

        # LABEL: _NoWillText:
        # 	text "There's no will"

        # 	line "to fight!"

        # 	prompt

        # 

        # LABEL: _CantEscapeText:
        # 	text "Can't escape!"

        # 	prompt

        # 

        # LABEL: _NoRunningText:
        # 	text "No! There's no"

        # 	line "running from a"

        # 	cont "trainer battle!"

        # 	prompt

        # 

        # LABEL: _GotAwayText:
        # 	text "Got away safely!"

        # 	prompt

        # 

        # LABEL: _ItemsCantBeUsedHereText:
        # 	text "Items can't be"

        # 	line "used here."

        # 	prompt

        # 

        # LABEL: _AlreadyOutText:
        # 	text_ram wBattleMonNick

        # 	text " is"

        # 	line "already out!"

        # 	prompt

        # 

        # LABEL: _MoveNoPPText:
        # 	text "No PP left for"

        # 	line "this move!"

        # 	prompt

        # 

        # LABEL: _MoveDisabledText:
        # 	text "The move is"

        # 	line "disabled!"

        # 	prompt

        # 

        # LABEL: _NoMovesLeftText:
        # 	text_ram wBattleMonNick

        # 	text " has no"

        # 	line "moves left!"

        # 	done

        # 

        # LABEL: _MultiHitText:
        # 	text "Hit the enemy"

        # 	line "@"

        # 	text_decimal wPlayerNumHits, 1, 1

        # 	text " times!"

        # 	prompt

        # 

        # LABEL: _ScaredText:
        # 	text_ram wBattleMonNick

        # 	text " is too"

        # 	line "scared to move!"

        # 	prompt

        # 

        # LABEL: _GetOutText:
        # 	text "GHOST: Get out..."

        # 	line "Get out..."

        # 	prompt

        # 

        # LABEL: _FastAsleepText:
        # 	text "<USER>"

        # 	line "is fast asleep!"

        # 	prompt

        # 

        # LABEL: _WokeUpText:
        # 	text "<USER>"

        # 	line "woke up!"

        # 	prompt

        # 

        # LABEL: _IsFrozenText:
        # 	text "<USER>"

        # 	line "is frozen solid!"

        # 	prompt

        # 

        # LABEL: _FullyParalyzedText:
        # 	text "<USER>'s"

        # 	line "fully paralyzed!"

        # 	prompt

        # 

        # LABEL: _FlinchedText:
        # 	text "<USER>"

        # 	line "flinched!"

        # 	prompt

        # 

        # LABEL: _MustRechargeText:
        # 	text "<USER>"

        # 	line "must recharge!"

        # 	prompt

        # 

        # LABEL: _DisabledNoMoreText:
        # 	text "<USER>'s"

        # 	line "disabled no more!"

        # 	prompt

        # 

        # LABEL: _IsConfusedText:
        # 	text "<USER>"

        # 	line "is confused!"

        # 	prompt

        # 

        # LABEL: _HurtItselfText:
        # 	text "It hurt itself in"

        # 	line "its confusion!"

        # 	prompt

        # 

        # LABEL: _ConfusedNoMoreText:
        # 	text "<USER>'s"

        # 	line "confused no more!"

        # 	prompt

        # 

        # LABEL: _SavingEnergyText:
        # 	text "<USER>"

        # 	line "is saving energy!"

        # 	prompt

        # 

        # LABEL: _UnleashedEnergyText:
        # 	text "<USER>"

        # 	line "unleashed energy!"

        # 	prompt

        # 

        # LABEL: _ThrashingAboutText:
        # 	text "<USER>'s"

        # 	line "thrashing about!"

        # 	done

        # 

        # LABEL: _AttackContinuesText:
        # 	text "<USER>'s"

        # 	line "attack continues!"

        # 	done

        # 

        # LABEL: _CantMoveText:
        # 	text "<USER>"

        # 	line "can't move!"

        # 	prompt

        # 

        # LABEL: _MoveIsDisabledText:
        # 	text "<USER>'s"

        # 	line "@"

        # 	text_ram wNameBuffer

        # 	text " is"

        # 	cont "disabled!"

        # 	prompt

        # 

        # LABEL: _MonName1Text:
        # 	text "<USER>@"

        # 	text_end

        # 

        # LABEL: _Used1Text:
        # 	text_start

        # 	line "used @"

        # 	text_end

        # 

        # LABEL: _Used2Text:
        # 	text_start

        # 	line "used @"

        # 	text_end

        # 

        # LABEL: _InsteadText:
        # 	text "instead,"

        # 	cont "@"

        # 	text_end

        # 

        # LABEL: _MoveNameText:
        # 	text_ram wStringBuffer

        # 	text "@"

        # 

        # LABEL: _ExclamationPoint1Text:
        # 	text "!"

        # 	done

        # 

        # LABEL: _ExclamationPoint2Text:
        # 	text "!"

        # 	done

        # 

        # LABEL: _ExclamationPoint3Text:
        # 	text "!"

        # 	done

        # 

        # LABEL: _ExclamationPoint4Text:
        # 	text "!"

        # 	done

        # 

        # LABEL: _ExclamationPoint5Text:
        # 	text "!"

        # 	done

        # 

        # LABEL: _AttackMissedText:
        # 	text "<USER>'s"

        # 	line "attack missed!"

        # 	prompt

        # 

        # LABEL: _KeptGoingAndCrashedText:
        # 	text "<USER>"

        # 	line "kept going and"

        # 	cont "crashed!"

        # 	prompt

        # 

        # LABEL: _UnaffectedText:
        # 	text "<TARGET>'s"

        # 	line "unaffected!"

        # 	prompt

        # 

        # LABEL: _DoesntAffectMonText:
        # 	text "It doesn't affect"

        # 	line "<TARGET>!"

        # 	prompt

        # 

        # LABEL: _CriticalHitText:
        # 	text "Critical hit!"

        # 	prompt

        # 

        # LABEL: _OHKOText:
        # 	text "One-hit KO!"

        # 	prompt

        # 

        # LABEL: _LoafingAroundText:
        # 	text_ram wBattleMonNick

        # 	text " is"

        # 	line "loafing around."

        # 	prompt

        # 

        # LABEL: _BeganToNapText:
        # 	text_ram wBattleMonNick

        # 	text " began"

        # 	line "to nap!"

        # 	prompt

        # 

        # LABEL: _WontObeyText:
        # 	text_ram wBattleMonNick

        # 	text " won't"

        # 	line "obey!"

        # 	prompt

        # 

        # LABEL: _TurnedAwayText:
        # 	text_ram wBattleMonNick

        # 	text " turned"

        # 	line "away!"

        # 	prompt

        # 

        # LABEL: _IgnoredOrdersText:
        # 	text_ram wBattleMonNick

        # 	text_start

        # 	line "ignored orders!"

        # 	prompt

        # 

        # LABEL: _SubstituteTookDamageText:
        # 	text "The SUBSTITUTE"

        # 	line "took damage for"

        # 	cont "<TARGET>!"

        # 	prompt

        # 

        # LABEL: _SubstituteBrokeText:
        # 	text "<TARGET>'s"

        # 	line "SUBSTITUTE broke!"

        # 	prompt

        # 

        # LABEL: _BuildingRageText:
        # 	text "<USER>'s"

        # 	line "RAGE is building!"

        # 	prompt

        # 

        # LABEL: _MirrorMoveFailedText:
        # 	text "The MIRROR MOVE"

        # 	next "failed!"

        # 	prompt

        # 

        # LABEL: _HitXTimesText:
        # 	text "Hit @"

        # 	text_decimal wEnemyNumHits, 1, 1

        # 	text " times!"

        # 	prompt

        # 

        # LABEL: _GainedText:
        # 	text_ram wNameBuffer

        # 	text " gained"

        # 	line "@"

        # 	text_end

        # 

        # LABEL: _WithExpAllText:
        # 	text "with EXP.ALL,"

        # 	cont "@"

        # 	text_end

        # 

        # LABEL: _BoostedText:
        # 	text "a boosted"

        # 	cont "@"

        # 	text_end

        # 

        # LABEL: _ExpPointsText:
        # 	text_decimal wExpAmountGained, 2, 4

        # 	text " EXP. Points!"

        # 	prompt

        # 

        # LABEL: _GrewLevelText:
        # 	text_ram wNameBuffer

        # 	text " grew"

        # 	line "to level @"

        # 	text_decimal wCurEnemyLevel, 1, 3

        # 	text "!@"

        # 	text_end

        # 

        # LABEL: _WildMonAppearedText:
        # 	text "Wild @"

        # 	text_ram wEnemyMonNick

        # 	text_start

        # 	line "appeared!"

        # 	prompt

        # 

        # LABEL: _HookedMonAttackedText:
        # 	text "The hooked"

        # 	line "@"

        # 	text_ram wEnemyMonNick

        # 	text_start

        # 	cont "attacked!"

        # 	prompt

        # 

        # LABEL: _EnemyAppearedText:
        # 	text_ram wEnemyMonNick

        # 	text_start

        # 	line "appeared!"

        # 	prompt

        # 

        # LABEL: _TrainerWantsToFightText:
        # 	text_ram wTrainerName

        # 	text " wants"

        # 	line "to fight!"

        # 	prompt

        # 

        # LABEL: _UnveiledGhostText:
        # 	text "SILPH SCOPE"

        # 	line "unveiled the"

        # 	cont "GHOST's identity!"

        # 	prompt

        # 

        # LABEL: _GhostCantBeIDdText:
        # 	text "Darn! The GHOST"

        # 	line "can't be ID'd!"

        # 	prompt

        # 

        # LABEL: _GoText:
        # 	text "Go! @"

        # 	text_end

        # 

        # LABEL: _DoItText:
        # 	text "Do it! @"

        # 	text_end

        # 

        # LABEL: _GetmText:
        # 	text "Get'm! @"

        # 	text_end

        # 

        # LABEL: _EnemysWeakText:
        # 	text "The enemy's weak!"

        # 	line "Get'm! @"

        # 	text_end

        # 

        # LABEL: _PlayerMon1Text:
        # 	text_ram wBattleMonNick

        # 	text "!"

        # 	done

        # 

        # LABEL: _PlayerMon2Text:
        # 	text_ram wBattleMonNick

        # 	text " @"

        # 	text_end

        # 

        # LABEL: _EnoughText:
        # 	text "enough!@"

        # 	text_end

        # 

        # LABEL: _OKExclamationText:
        # 	text "OK!@"

        # 	text_end

        # 

        # LABEL: _GoodText:
        # 	text "good!@"

        # 	text_end

        # 

        # LABEL: _ComeBackText:
        # 	text_start

        # 	line "Come back!"

        # 	done

        # 

        # LABEL: _SuperEffectiveText:
        # 	text "It's super"

        # 	line "effective!"

        # 	prompt

        # 

        # LABEL: _NotVeryEffectiveText:
        # 	text "It's not very"

        # 	line "effective..."

        # 	prompt

        # 

        # LABEL: _SafariZoneEatingText:
        # 	text "Wild @"

        # 	text_ram wEnemyMonNick

        # 	text_start

        # 	line "is eating!"

        # 	prompt

        # 

        # LABEL: _SafariZoneAngryText:
        # 	text "Wild @"

        # 	text_ram wEnemyMonNick

        # 	text_start

        # 	line "is angry!"

        # 	prompt

        # 

        # ; money related

        # LABEL: _PickUpPayDayMoneyText:
        # 	text "<PLAYER> picked up"

        # 	line "¥@"

        # 	text_bcd wTotalPayDayMoney, 3 | LEADING_ZEROES | LEFT_ALIGN

        # 	text "!"

        # 	prompt

        # 

        # LABEL: _ClearSaveDataText:
        # 	text "Clear all saved"

        # 	line "data?"

        # 	done

        # 

        # LABEL: _WhichFloorText:
        # 	text "Which floor do"

        # 	line "you want? "

        # 	done

        # 

        # LABEL: _PartyMenuNormalText:
        # 	text "Choose a #MON."

        # 	done

        # 

        # LABEL: _PartyMenuItemUseText:
        # 	text "Use item on which"

        # 	line "#MON?"

        # 	done

        # 

        # LABEL: _PartyMenuBattleText:
        # 	text "Bring out which"

        # 	line "#MON?"

        # 	done

        # 

        # LABEL: _PartyMenuUseTMText:
        # 	text "Use TM on which"

        # 	line "#MON?"

        # 	done

        # 

        # LABEL: _PartyMenuSwapMonText:
        # 	text "Move #MON"

        # 	line "where?"

        # 	done

        # 

        # LABEL: _PotionText:
        # 	text_ram wNameBuffer

        # 	text_start

        # 	line "recovered by @"

        # 	text_decimal wHPBarHPDifference, 2, 3

        # 	text "!"

        # 	done

        # 

        # LABEL: _AntidoteText:
        # 	text_ram wNameBuffer

        # 	text " was"

        # 	line "cured of poison!"

        # 	done

        # 

        # LABEL: _ParlyzHealText:
        # 	text_ram wNameBuffer

        # 	text "'s"

        # 	line "rid of paralysis!"

        # 	done

        # 

        # LABEL: _BurnHealText:
        # 	text_ram wNameBuffer

        # 	text "'s"

        # 	line "burn was healed!"

        # 	done

        # 

        # LABEL: _IceHealText:
        # 	text_ram wNameBuffer

        # 	text " was"

        # 	line "defrosted!"

        # 	done

        # 

        # LABEL: _AwakeningText:
        # 	text_ram wNameBuffer

        # 	text_start

        # 	line "woke up!"

        # 	done

        # 

        # LABEL: _FullHealText:
        # 	text_ram wNameBuffer

        # 	text "'s"

        # 	line "health returned!"

        # 	done

        # 

        # LABEL: _ReviveText:
        # 	text_ram wNameBuffer

        # 	text_start

        # 	line "is revitalized!"

        # 	done

        # 

        # LABEL: _RareCandyText:
        # 	text_ram wNameBuffer

        # 	text " grew"

        # 	line "to level @"

        # 	text_decimal wCurEnemyLevel, 1, 3

        # 	text "!@"

        # 	text_end

        # 

        # LABEL: _TurnedOnPC1Text:
        # 	text "<PLAYER> turned on"

        # 	line "the PC."

        # 	prompt

        # 

        # LABEL: _AccessedBillsPCText:
        # 	text "Accessed BILL's"

        # 	line "PC."

        # 

        # 	para "Accessed #MON"

        # 	line "Storage System."

        # 	prompt

        # 

        # LABEL: _AccessedSomeonesPCText:
        # 	text "Accessed someone's"

        # 	line "PC."

        # 

        # 	para "Accessed #MON"

        # 	line "Storage System."

        # 	prompt

        # 

        # LABEL: _AccessedMyPCText:
        # 	text "Accessed my PC."

        # 

        # 	para "Accessed Item"

        # 	line "Storage System."

        # 	prompt

        # 

        # LABEL: _TurnedOnPC2Text:
        # 	text "<PLAYER> turned on"

        # 	line "the PC."

        # 	prompt

        # 

        # LABEL: _WhatDoYouWantText:
        # 	text "What do you want"

        # 	line "to do?"

        # 	done

        # 

        # LABEL: _WhatToDepositText:
        # 	text "What do you want"

        # 	line "to deposit?"

        # 	done

        # 

        # LABEL: _DepositHowManyText:
        # 	text "How many?"

        # 	done

        # 

        # LABEL: _ItemWasStoredText:
        # 	text_ram wNameBuffer

        # 	text " was"

        # 	line "stored via PC."

        # 	prompt

        # 

        # LABEL: _NothingToDepositText:
        # 	text "You have nothing"

        # 	line "to deposit."

        # 	prompt

        # 

        # LABEL: _NoRoomToStoreText:
        # 	text "No room left to"

        # 	line "store items."

        # 	prompt

        # 

        # LABEL: _WhatToWithdrawText:
        # 	text "What do you want"

        # 	line "to withdraw?"

        # 	done

        # 

        # LABEL: _WithdrawHowManyText:
        # 	text "How many?"

        # 	done

        # 

        # LABEL: _WithdrewItemText:
        # 	text "Withdrew"

        # 	line "@"

        # 	text_ram wNameBuffer

        # 	text "."

        # 	prompt

        # 

        # LABEL: _NothingStoredText:
        # 	text "There is nothing"

        # 	line "stored."

        # 	prompt

        # 

        # LABEL: _CantCarryMoreText:
        # 	text "You can't carry"

        # 	line "any more items."

        # 	prompt

        # 

        # LABEL: _WhatToTossText:
        # 	text "What do you want"

        # 	line "to toss away?"

        # 	done

        # 

        # LABEL: _TossHowManyText:
        # 	text "How many?"

        # 	done

        # 

        # LABEL: _AccessedHoFPCText:
        # 	text "Accessed #MON"

        # 	line "LEAGUE's site."

        # 

        # 	para "Accessed the HALL"

        # 	line "OF FAME List."

        # 	prompt

        # 

        # LABEL: _SwitchOnText:
        # 	text "Switch on!"

        # 	prompt

        # 

        # LABEL: _WhatText:
        # 	text "What?"

        # 	done

        # 

        # LABEL: _DepositWhichMonText:
        # 	text "Deposit which"

        # 	line "#MON?"

        # 	done

        # 

        # LABEL: _MonWasStoredText:
        # 	text_ram wStringBuffer

        # 	text " was"

        # 	line "stored in Box @"

        # 	text_ram wBoxNumString

        # 	text "."

        # 	prompt

        # 

        # LABEL: _CantDepositLastMonText:
        # 	text "You can't deposit"

        # 	line "the last #MON!"

        # 	prompt

        # 

        # LABEL: _BoxFullText:
        # 	text "Oops! This Box is"

        # 	line "full of #MON."

        # 	prompt

        # 

        # LABEL: _MonIsTakenOutText:
        # 	text_ram wStringBuffer

        # 	text " is"

        # 	line "taken out."

        # 	cont "Got @"

        # 	text_ram wStringBuffer

        # 	text "."

        # 	prompt

        # 

        # LABEL: _NoMonText:
        # 	text "What? There are"

        # 	line "no #MON here!"

        # 	prompt

        # 

        # LABEL: _CantTakeMonText:
        # 	text "You can't take"

        # 	line "any more #MON."

        # 

        # 	para "Deposit #MON"

        # 	line "first."

        # 	prompt

        # 

        # LABEL: _ReleaseWhichMonText:
        # 	text "Release which"

        # 	line "#MON?"

        # 	done

        # 

        # LABEL: _OnceReleasedText:
        # 	text "Once released,"

        # 	line "@"

        # 	text_ram wStringBuffer

        # 	text " is"

        # 	cont "gone forever. OK?"

        # 	done

        # 

        # LABEL: _MonWasReleasedText:
        # 	text_ram wStringBuffer

        # 	text " was"

        # 	line "released outside."

        # 	cont "Bye @"

        # 	text_ram wStringBuffer

        # 	text "!"

        # 	prompt

        # 

        # LABEL: _RequireCoinCaseText:
        # 	text "A COIN CASE is"

        # 	line "required!@"

        # 	text_end

        # 

        # LABEL: _ExchangeCoinsForPrizesText:
        # 	text "We exchange your"

        # 	line "coins for prizes."

        # 	prompt

        # 

        # LABEL: _WhichPrizeText:
        # 	text "Which prize do"

        # 	line "you want?"

        # 	done

        # 

        # LABEL: _HereYouGoText:
        # 	text "Here you go!@"

        # 	text_end

        # 

        # LABEL: _SoYouWantPrizeText:
        # 	text "So, you want"

        # 	line "@"

        # 	text_ram wNameBuffer

        # 	text "?"

        # 	done

        # 

        # LABEL: _SorryNeedMoreCoinsText:
        # 	text "Sorry, you need"

        # 	line "more coins.@"

        # 	text_end

        # 

        # LABEL: _OopsYouDontHaveEnoughRoomText:
        # 	text "Oops! You don't"

        # 	line "have enough room.@"

        # 	text_end

        # 

        # LABEL: _OhFineThenText:
        # 	text "Oh, fine then.@"

        # 	text_end

        # 

        # LABEL: _GetDexRatedText:
        # 	text "Want to get your"

        # 	line "#DEX rated?"

        # 	done

        # 

        # LABEL: _ClosedOaksPCText:
        # 	text "Closed link to"

        # 	line "PROF.OAK's PC.@"

        # 	text_end

        # 

        # LABEL: _AccessedOaksPCText:
        # 	text "Accessed PROF."

        # 	line "OAK's PC."

        # 

        # 	para "Accessed #DEX"

        # 	line "Rating System."

        # 	prompt

        # 

        # LABEL: _WhereWouldYouLikeText:
        # 	text "Where would you"

        # 	line "like to go?"

        # 	done

        # 

        # LABEL: _PleaseWaitText:
        # 	text "OK, please wait"

        # 	line "just a moment."

        # 	done

        # 

        # LABEL: _LinkCanceledText:
        # 	text "The link was"

        # 	line "canceled."

        # 	done

        # 

        # LABEL: _OakSpeechText1:
        # 	text "Hello there!"

        # 	line "Welcome to the"

        # 	cont "world of #MON!"

        # 

        # 	para "My name is OAK!"

        # 	line "People call me"

        # 	cont "the #MON PROF!"

        # 	prompt

        # 

        # LABEL: _OakSpeechText2A:
        # 	text "This world is"

        # 	line "inhabited by"

        # 	cont "creatures called"

        # 	cont "#MON!@"

        # 	text_end

        # 

        # LABEL: _OakSpeechText2B:
        # 	text_start

        # 

        # 	para "For some people,"

        # 	line "#MON are"

        # 	cont "pets. Others use"

        # 	cont "them for fights."

        # 

        # 	para "Myself..."

        # 

        # 	para "I study #MON"

        # 	line "as a profession."

        # 	prompt

        # 

        # LABEL: _IntroducePlayerText:
        # 	text "First, what is"

        # 	line "your name?"

        # 	prompt

        # 

        # LABEL: _IntroduceRivalText:
        # 	text "This is my grand-"

        # 	line "son. He's been"

        # 	cont "your rival since"

        # 	cont "you were a baby."

        # 

        # 	para "...Erm, what is"

        # 	line "his name again?"

        # 	prompt

        # 

        # LABEL: _OakSpeechText3:
        # 	text "<PLAYER>!"

        # 

        # 	para "Your very own"

        # 	line "#MON legend is"

        # 	cont "about to unfold!"

        # 

        # 	para "A world of dreams"

        # 	line "and adventures"

        # 	cont "with #MON"

        # 	cont "awaits! Let's go!"

        # 	done

        # 

        # LABEL: _DoYouWantToNicknameText:
        # 	text "Do you want to"

        # 	line "give a nickname"

        # 	cont "to @"

        # 	text_ram wNameBuffer

        # 	text "?"

        # 	done

        # 

        # LABEL: _YourNameIsText:
        # 	text "Right! So your"

        # 	line "name is <PLAYER>!"

        # 	prompt

        # 

        # LABEL: _HisNameIsText:
        # 	text "That's right! I"

        # 	line "remember now! His"

        # 	cont "name is <RIVAL>!"

        # 	prompt

        # 

        # LABEL: _WillBeTradedText:
        # 	text_ram wNameOfPlayerMonToBeTraded

        # 	text " and"

        # 	line "@"

        # 	text_ram wNameBuffer

        # 	text " will"

        # 	cont "be traded."

        # 	done

        # 

        # LABEL: _TextIDErrorText:
        # 	text_decimal hTextID, 1, 2

        # 	text " ERROR."

        # 	done

        # 

        # LABEL: _ContCharText:
        # 	text "<_CONT>@"

        # 	text_end


