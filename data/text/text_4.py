class Z80_data_text_text_4:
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
        # LABEL: _PokemartGreetingText:
        # 	text "Hi there!"

        # 	next "May I help you?"

        # 	done

        # 

        # LABEL: _PokemonFaintedText:
        # 	text_ram wNameBuffer

        # 	text_start

        # 	line "fainted!"

        # 	done

        # 

        # LABEL: _PlayerBlackedOutText:
        # 	text "<PLAYER> is out of"

        # 	line "useable #MON!"

        # 

        # 	para "<PLAYER> blacked"

        # 	line "out!"

        # 	prompt

        # 

        # LABEL: _RepelWoreOffText:
        # 	text "REPEL's effect"

        # 	line "wore off."

        # 	done

        # 

        # LABEL: _PokemartBuyingGreetingText:
        # 	text "Take your time."

        # 	done

        # 

        # LABEL: _PokemartTellBuyPriceText:
        # 	text_ram wStringBuffer

        # 	text "?"

        # 	line "That will be"

        # 	cont "¥@"

        # 	text_bcd hMoney, 3 | LEADING_ZEROES | LEFT_ALIGN

        # 	text ". OK?"

        # 	done

        # 

        # LABEL: _PokemartBoughtItemText:
        # 	text "Here you are!"

        # 	line "Thank you!"

        # 	prompt

        # 

        # LABEL: _PokemartNotEnoughMoneyText:
        # 	text "You don't have"

        # 	line "enough money."

        # 	prompt

        # 

        # LABEL: _PokemartItemBagFullText:
        # 	text "You can't carry"

        # 	line "any more items."

        # 	prompt

        # 

        # LABEL: _PokemonSellingGreetingText:
        # 	text "What would you"

        # 	line "like to sell?"

        # 	done

        # 

        # LABEL: _PokemartTellSellPriceText:
        # 	text "I can pay you"

        # 	line "¥@"

        # 	text_bcd hMoney, 3 | LEADING_ZEROES | LEFT_ALIGN

        # 	text " for that."

        # 	done

        # 

        # LABEL: _PokemartItemBagEmptyText:
        # 	text "You don't have"

        # 	line "anything to sell."

        # 	prompt

        # 

        # LABEL: _PokemartUnsellableItemText:
        # 	text "I can't put a"

        # 	line "price on that."

        # 	prompt

        # 

        # LABEL: _PokemartThankYouText:
        # 	text "Thank you!"

        # 	done

        # 

        # LABEL: _PokemartAnythingElseText:
        # 	text "Is there anything"

        # 	line "else I can do?"

        # 	done

        # 

        # LABEL: _LearnedMove1Text:
        # 	text_ram wLearnMoveMonName

        # 	text " learned"

        # 	line "@"

        # 	text_ram wStringBuffer

        # 	text "!@"

        # 	text_end

        # 

        # LABEL: _WhichMoveToForgetText:
        # 	text "Which move should"

        # 	next "be forgotten?"

        # 	done

        # 

        # LABEL: _AbandonLearningText:
        # 	text "Abandon learning"

        # 	line "@"

        # 	text_ram wStringBuffer

        # 	text "?"

        # 	done

        # 

        # LABEL: _DidNotLearnText:
        # 	text_ram wLearnMoveMonName

        # 	text_start

        # 	line "did not learn"

        # 	cont "@"

        # 	text_ram wStringBuffer

        # 	text "!"

        # 	prompt

        # 

        # LABEL: _TryingToLearnText:
        # 	text_ram wLearnMoveMonName

        # 	text " is"

        # 	line "trying to learn"

        # 	cont "@"

        # 	text_ram wStringBuffer

        # 	text "!"

        # 

        # 	para "But, @"

        # 	text_ram wLearnMoveMonName

        # 	text_start

        # 	line "can't learn more"

        # 	cont "than 4 moves!"

        # 

        # 	para "Delete an older"

        # 	line "move to make room"

        # 	cont "for @"

        # 	text_ram wStringBuffer

        # 	text "?"

        # 	done

        # 

        # LABEL: _OneTwoAndText:
        # 	text "1, 2 and...@"

        # 	text_end

        # 

        # LABEL: _PoofText:
        # 	text " Poof!@"

        # 	text_end

        # 

        # LABEL: _ForgotAndText:
        # 	text_start

        # 	para "@"

        # 	text_ram wLearnMoveMonName

        # 	text " forgot"

        # 	line "@"

        # 	text_ram wNameBuffer

        # 	text "!"

        # 

        # 	para "And..."

        # 	prompt

        # 

        # LABEL: _HMCantDeleteText:
        # 	text "HM techniques"

        # 	line "can't be deleted!"

        # 	prompt

        # 

        # LABEL: _PokemonCenterWelcomeText:
        # 	text "Welcome to our"

        # 	line "#MON CENTER!"

        # 

        # 	para "We heal your"

        # 	line "#MON back to"

        # 	cont "perfect health!"

        # 	prompt

        # 

        # LABEL: _ShallWeHealYourPokemonText:
        # 	text "Shall we heal your"

        # 	line "#MON?"

        # 	done

        # 

        # LABEL: _NeedYourPokemonText:
        # 	text "OK. We'll need"

        # 	line "your #MON."

        # 	done

        # 

        # LABEL: _PokemonFightingFitText:
        # 	text "Thank you!"

        # 	line "Your #MON are"

        # 	cont "fighting fit!"

        # 	prompt

        # 

        # LABEL: _PokemonCenterFarewellText:
        # 	text "We hope to see"

        # 	line "you again!"

        # 	done

        # 

        # LABEL: _CableClubNPCAreaReservedFor2FriendsLinkedByCableText:
        # 	text "This area is"

        # 	line "reserved for 2"

        # 	cont "friends who are"

        # 	cont "linked by cable."

        # 	done

        # 

        # LABEL: _CableClubNPCWelcomeText:
        # 	text "Welcome to the"

        # 	line "Cable Club!"

        # 	done

        # 

        # LABEL: _CableClubNPCPleaseApplyHereHaveToSaveText:
        # 	text "Please apply here."

        # 

        # 	para "Before opening"

        # 	line "the link, we have"

        # 	cont "to save the game."

        # 	done

        # 

        # LABEL: _CableClubNPCPleaseWaitText:
        # 	text "Please wait.@"

        # 	text_end

        # 

        # LABEL: _CableClubNPCLinkClosedBecauseOfInactivityText:
        # 	vc_patch Change_link_closed_inactivity_message

        # IF DEF(_RED_VC) || DEF(_BLUE_VC)

        # 	text "Please come again!"

        # 	done

        # 	text_start

        # 	db   "osed because of"

        # 	cont "inactivity."

        # ELSE

        # 	text "The link has been"

        # 	line "closed because of"

        # 	cont "inactivity."

        # ENDC

        # 	vc_patch_end

        # 

        # 	para "Please contact"

        # 	line "your friend and"

        # 	cont "come again!"

        # 	done


