class Z80_text_CeruleanCity:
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
        # LABEL: _CeruleanCityRivalPreBattleText:
        # 	text "<RIVAL>: Yo!"

        # 	line "<PLAYER>!"

        # 

        # 	para "You're still"

        # 	line "struggling along"

        # 	cont "back here?"

        # 

        # 	para "I'm doing great!"

        # 	line "I caught a bunch"

        # 	cont "of strong and"

        # 	cont "smart #MON!"

        # 

        # 	para "Here, let me see"

        # 	line "what you caught,"

        # 	cont "<PLAYER>!"

        # 	done

        # 

        # LABEL: _CeruleanCityRivalDefeatedText:
        # 	text "Hey!"

        # 	line "Take it easy!"

        # 	cont "You won already!"

        # 	prompt

        # 

        # LABEL: _CeruleanCityRivalVictoryText:
        # 	text "Heh!"

        # 	line "You're no match"

        # 	cont "for my genius!"

        # 	prompt

        # 

        # LABEL: _CeruleanCityRivalIWentToBillsText:
        # 	text "<RIVAL>: Hey,"

        # 	line "guess what?"

        # 

        # 	para "I went to BILL's"

        # 	line "and got him to"

        # 	cont "show me his rare"

        # 	cont "#MON!"

        # 

        # 	para "That added a lot"

        # 	line "of pages to my"

        # 	cont "#DEX!"

        # 

        # 	para "After all, BILL's"

        # 	line "world famous as a"

        # 	cont "#MANIAC!"

        # 

        # 	para "He invented the"

        # 	line "#MON Storage"

        # 	cont "System on PC!"

        # 

        # 	para "Since you're using"

        # 	line "his system, go"

        # 	cont "thank him!"

        # 

        # 	para "Well, I better"

        # 	line "get rolling!"

        # 	cont "Smell ya later!"

        # 	done

        # 

        # LABEL: _CeruleanCityRocketText:
        # 	text "Hey! Stay out!"

        # 	line "It's not your"

        # 	cont "yard! Huh? Me?"

        # 

        # 	para "I'm an innocent"

        # 	line "bystander! Don't"

        # 	cont "you believe me?"

        # 	done

        # 

        # LABEL: _CeruleanCityRocketReceivedTM28Text:
        # 	text "<PLAYER> recovered"

        # 	line "TM28!@"

        # 	text_end

        # 

        # LABEL: _CeruleanCityRocketIBetterGetMovingText:
        # 	text_start

        # 

        # 	para "I better get"

        # 	line "moving! Bye!@"

        # 	text_end

        # 

        # LABEL: _CeruleanCityRocketTM28NoRoomText:
        # 	text "Make room for"

        # 	line "this!"

        # 

        # 	para "I can't run until"

        # 	line "I give it to you!"

        # 	done

        # 

        # LABEL: _CeruleanCityRocketIGiveUpText:
        # 	text "Stop!"

        # 	line "I give up! I'll"

        # 	cont "leave quietly!"

        # 	prompt

        # 

        # LABEL: _CeruleanCityRocketIllReturnTheTMText:
        # 	text "OK! I'll return"

        # 	line "the TM I stole!"

        # 	prompt

        # 

        # LABEL: _CeruleanCityCooltrainerMText:
        # 	text "You're a trainer"

        # 	line "too? Collecting,"

        # 	cont "fighting, it's a"

        # 	cont "tough life."

        # 	done

        # 

        # LABEL: _CeruleanCitySuperNerd1Text:
        # 	text "That bush in"

        # 	line "front of the shop"

        # 	cont "is in the way."

        # 

        # 	para "There might be a"

        # 	line "way around."

        # 	done

        # 

        # LABEL: _CeruleanCitySuperNerd2Text:
        # 	text "You're making an"

        # 	line "encyclopedia on"

        # 	cont "#MON? That"

        # 	cont "sounds amusing."

        # 	done

        # 

        # LABEL: _CeruleanCityGuardText:
        # 	text "The people here"

        # 	line "were robbed."

        # 

        # 	para "It's obvious that"

        # 	line "TEAM ROCKET is"

        # 	cont "behind this most"

        # 	cont "heinous crime!"

        # 

        # 	para "Even our POLICE"

        # 	line "force has trouble"

        # 	cont "with the ROCKETs!"

        # 	done

        # 

        # LABEL: _CeruleanCityCooltrainerF1SlowbroUseSonicboomText:
        # 	text "OK! SLOWBRO!"

        # 	line "Use SONICBOOM!"

        # 	cont "Come on, SLOWBRO"

        # 	cont "pay attention!"

        # 	done

        # 

        # LABEL: _CeruleanCityCooltrainerF1SlowbroPunchText:
        # 	text "SLOWBRO punch!"

        # 	line "No! You blew it"

        # 	cont "again!"

        # 	done

        # 

        # LABEL: _CeruleanCityCooltrainerF1SlowbroWithdrawText:
        # 	text "SLOWBRO, WITHDRAW!"

        # 	line "No! That's wrong!"

        # 

        # 	para "It's so hard to"

        # 	line "control #MON!"

        # 

        # 	para "Your #MON's"

        # 	line "obedience depends"

        # 	cont "on your abilities"

        # 	cont "as a trainer!"

        # 	done

        # 

        # LABEL: _CeruleanCitySlowbroTookASnoozeText:
        # 	text "SLOWBRO took a"

        # 	line "snooze..."

        # 	done

        # 

        # LABEL: _CeruleanCitySlowbroIsLoafingAroundText:
        # 	text "SLOWBRO is"

        # 	line "loafing around..."

        # 	done

        # 

        # LABEL: _CeruleanCitySlowbroTurnedAwayText:
        # 	text "SLOWBRO turned"

        # 	line "away..."

        # 	done

        # 

        # LABEL: _CeruleanCitySlowbroIgnoredOrdersText:
        # 	text "SLOWBRO"

        # 	line "ignored orders..."

        # 	done

        # 

        # LABEL: _CeruleanCityCooltrainerF2Text:
        # 	text "I want a bright"

        # 	line "red BICYCLE!"

        # 

        # 	para "I'll keep it at"

        # 	line "home, so it won't"

        # 	cont "get dirty!"

        # 	done

        # 

        # LABEL: _CeruleanCitySuperNerd3Text:
        # 	text "This is CERULEAN"

        # 	line "CAVE! Horribly"

        # 	cont "strong #MON"

        # 	cont "live in there!"

        # 

        # 	para "The #MON LEAGUE"

        # 	line "champion is the"

        # 	cont "only person who"

        # 	cont "is allowed in!"

        # 	done

        # 

        # LABEL: _CeruleanCitySignText:
        # 	text "CERULEAN CITY"

        # 	line "A Mysterious,"

        # 	cont "Blue Aura"

        # 	cont "Surrounds It"

        # 	done

        # 

        # LABEL: _CeruleanCityTrainerTipsText:
        # 	text "TRAINER TIPS"

        # 

        # 	para "Pressing B Button"

        # 	line "during evolution"

        # 	cont "cancels the whole"

        # 	cont "process."

        # 	done

        # 

        # LABEL: _CeruleanCityBikeShopSign:
        # 	text "Grass and caves"

        # 	line "handled easily!"

        # 	cont "BIKE SHOP"

        # 	done

        # 

        # LABEL: _CeruleanCityGymSign:
        # 	text "CERULEAN CITY"

        # 	line "#MON GYM"

        # 	cont "LEADER: MISTY"

        # 

        # 	para "The Tomboyish"

        # 	line "Mermaid!"

        # 	done


