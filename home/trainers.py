class Z80_home_trainers:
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
        # ; stores hl in [wTrainerHeaderPtr]

        # LABEL: StoreTrainerHeaderPointer:
        self.A = self.H
        # 	ld [wTrainerHeaderPtr], a

        self.A = self.L
        # 	ld [wTrainerHeaderPtr+1], a

        return
        # 

        # ; executes the current map script from the function pointer array provided in de.

        # ; a: map script index to execute (unless overridden by [wStatusFlags7] BIT_USE_CUR_MAP_SCRIPT)

        # ; hl: trainer header pointer

        # LABEL: ExecuteCurMapScriptInTable:
        # Stack operation: push af
        # Stack operation: push de
        # self.StoreTrainerHeaderPointer()
        # Stack operation: pop hl
        # Stack operation: pop af
        # Stack operation: push hl
        self.HL = wStatusFlags7
        # 	bit BIT_USE_CUR_MAP_SCRIPT, [hl]

        # 	res BIT_USE_CUR_MAP_SCRIPT, [hl]

        # Jump to z, .useProvidedIndex  #  test if map script index was overridden manually
        self.A = [wCurMapScript]
        # .useProvidedIndex

        # Stack operation: pop hl
        # 	ld [wCurMapScript], a

        # self.CallFunctionInTable()
        self.A = [wCurMapScript]
        return
        # 

        # LABEL: LoadGymLeaderAndCityName:
        # Stack operation: push de
        self.DE = wGymCityName
        self.BC = 0x11
        # self.CopyData()  #  load city name
        # Stack operation: pop hl
        self.DE = wGymLeaderName
        self.BC = 0xNAME_LENGT
        # Jump to CopyData  #  load gym leader name
        # 

        # ; reads specific information from trainer header (pointed to at wTrainerHeaderPtr)

        # ; a: offset in header data

        # ;    0 -> flag's bit (into wTrainerHeaderFlagBit)

        # ;    2 -> flag's byte ptr (into hl)

        # ;    4 -> before battle text (into hl)

        # ;    6 -> after battle text (into hl)

        # ;    8 -> end battle text (into hl)

        # LABEL: ReadTrainerHeaderInfo:
        # Stack operation: push de
        # Stack operation: push af
        self.D = 0x0
        self.E = self.A
        self.HL = wTrainerHeaderPtr
        self.A = [hli]
        self.L = [hl]
        self.H = self.A
        self.HL = (self.HL + DE) & 0xFF
        # Stack operation: pop af
        self.A = self.A & self.A
        # Jump to nz, .nonZeroOffset
        self.A = [hl]
        # 	ld [wTrainerHeaderFlagBit], a  ; store flag's bit

        # Jump to .done
        # .nonZeroOffset

        # Compare A with $2
        # Jump to z, .readPointer  #  read flag's byte ptr
        # Compare A with $4
        # Jump to z, .readPointer  #  read before battle text
        # Compare A with $6
        # Jump to z, .readPointer  #  read after battle text
        # Compare A with $8
        # Jump to z, .readPointer  #  read end battle text
        # Compare A with $a
        # Jump to nz, .done
        self.A = [hli]  #  read end battle text (2) but override the result afterwards (XXX why, bug?)
        self.D = [hl]
        self.E = self.A
        # Jump to .done
        # .readPointer

        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # .done

        # Stack operation: pop de
        return
        # 

        # LABEL: TrainerFlagAction:
        # 	predef_jump FlagActionPredef

        # 

        # LABEL: TalkToTrainer:
        # self.StoreTrainerHeaderPointer()
        self.A = 0
        # self.ReadTrainerHeaderInfo()  #  read flag's bit
        self.A = 0x2
        # self.ReadTrainerHeaderInfo()  #  read flag's byte ptr
        self.A = [wTrainerHeaderFlagBit]
        self.C = self.A
        self.B = FLAG_TEST
        # self.TrainerFlagAction()  #  read trainer's flag
        self.A = self.C
        self.A = self.A & self.A
        # Jump to z, .trainerNotYetFought  #  test trainer's flag
        self.A = 0x6
        # self.ReadTrainerHeaderInfo()  #  print after battle text
        # Jump to PrintText
        # .trainerNotYetFought

        self.A = 0x4
        # self.ReadTrainerHeaderInfo()  #  print before battle text
        # self.PrintText()
        self.A = 0xa
        # self.ReadTrainerHeaderInfo()  #  (?) does nothing apparently (maybe bug in ReadTrainerHeaderInfo)
        # Stack operation: push de
        self.A = 0x8
        # self.ReadTrainerHeaderInfo()  #  read end battle text
        # Stack operation: pop de
        # self.SaveEndBattleTextPointers()
        self.HL = wStatusFlags7
        # 	set BIT_USE_CUR_MAP_SCRIPT, [hl] ; activate map script index override (index is set below)

        self.HL = wMiscFlags
        # 	bit BIT_SEEN_BY_TRAINER, [hl]  ; test if player is already engaging the trainer (because the trainer saw the player)

        # 	ret nz

        # ; if the player talked to the trainer of his own volition

        # self.EngageMapTrainer()
        self.HL = wCurMapScript
        # 	inc [hl]      ; increment map script index before StartTrainerBattle increments it again (next script function is usually EndTrainerBattle)

        # Jump to StartTrainerBattle
        # 

        # ; checks if any trainers are seeing the player and wanting to fight

        # LABEL: CheckFightingMapTrainers:
        # IF DEF(_DEBUG)

        # self.DebugPressedOrHeldB()
        # Jump to nz, .trainerNotEngaging
        # ENDC

        # self.CheckForEngagingTrainers()
        self.A = [wSpriteIndex]
        # Compare A with $ff
        # Jump to nz, .trainerEngaging
        # IF DEF(_DEBUG)

        # .trainerNotEngaging

        # ENDC

        self.A = 0
        # 	ld [wSpriteIndex], a

        # 	ld [wTrainerHeaderFlagBit], a

        return
        # .trainerEngaging

        self.HL = wStatusFlags7
        # 	set BIT_TRAINER_BATTLE, [hl]

        # 	ld [wEmotionBubbleSpriteIndex], a

        self.A = 0  #  EXCLAMATION_BUBBLE
        # 	ld [wWhichEmotionBubble], a

        # 	predef EmotionBubble

        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = 0
        # 	ldh [hJoyHeld], a

        # self.TrainerWalkUpToPlayer_Bank0()
        self.HL = wCurMapScript
        # 	inc [hl]      ; increment map script index (next script function is usually DisplayEnemyTrainerTextAndStartBattle)

        return
        # 

        # ; display the before battle text after the enemy trainer has walked up to the player's sprite

        # LABEL: DisplayEnemyTrainerTextAndStartBattle:
        self.A = [wStatusFlags5]
        self.A = self.A & 1 << BIT_SCRIPTED_NPC_MOVEMENT
        # 	ret nz ; return if the enemy trainer hasn't finished walking to the player's sprite

        # 	ld [wJoyIgnore], a

        self.A = [wSpriteIndex]
        # 	ldh [hSpriteIndex], a

        # self.DisplayTextID()
        # 	; fall through

        # 

        # LABEL: StartTrainerBattle:
        self.A = 0
        # 	ld [wJoyIgnore], a

        # self.InitBattleEnemyParameters()
        self.HL = wStatusFlags3
        # 	set BIT_TALKED_TO_TRAINER, [hl]

        # 	set BIT_PRINT_END_BATTLE_TEXT, [hl]

        self.HL = wStatusFlags4
        # 	set BIT_UNKNOWN_4_1, [hl]

        self.HL = wCurMapScript
        # 	inc [hl]        ; increment map script index (next script function is usually EndTrainerBattle)

        return
        # 

        # LABEL: EndTrainerBattle:
        self.HL = wCurrentMapScriptFlags
        # 	set BIT_CUR_MAP_LOADED_1, [hl]

        # 	set BIT_CUR_MAP_LOADED_2, [hl]

        self.HL = wStatusFlags3
        # 	res BIT_PRINT_END_BATTLE_TEXT, [hl]

        self.HL = wMiscFlags
        # 	res BIT_SEEN_BY_TRAINER, [hl] ; player is no longer engaged by any trainer

        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, ResetButtonPressedAndMapScript
        self.A = 0x2
        # self.ReadTrainerHeaderInfo()
        self.A = [wTrainerHeaderFlagBit]
        self.C = self.A
        self.B = FLAG_SET
        # self.TrainerFlagAction()  #  flag trainer as fought
        self.A = [wEnemyMonOrTrainerClass]
        # Compare A with OPP_ID_OFFSET
        # Jump to nc, .skipRemoveSprite  #  test if trainer was fought (in that case skip removing the corresponding sprite)
        self.HL = wMissableObjectList
        self.DE = 0x2
        self.A = [wSpriteIndex]
        # self.IsInArray()  #  search for sprite ID
        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]
        # 	ld [wMissableObjectIndex], a               ; load corresponding missable object index and remove it

        # 	predef HideObject

        # .skipRemoveSprite

        self.HL = wStatusFlags5
        # 	bit BIT_UNKNOWN_5_4, [hl]

        # 	res BIT_UNKNOWN_5_4, [hl]

        # 	ret nz

        # 

        # LABEL: ResetButtonPressedAndMapScript:
        self.A = 0
        # 	ld [wJoyIgnore], a

        # 	ldh [hJoyHeld], a

        # 	ldh [hJoyPressed], a

        # 	ldh [hJoyReleased], a

        # 	ld [wCurMapScript], a               ; reset battle status

        return
        # 

        # ; calls TrainerWalkUpToPlayer

        # LABEL: TrainerWalkUpToPlayer_Bank0:
        # 	farjp TrainerWalkUpToPlayer

        # 

        # ; sets opponent type and mon set/lvl based on the engaging trainer data

        # LABEL: InitBattleEnemyParameters:
        self.A = [wEngagedTrainerClass]
        # 	ld [wCurOpponent], a

        # 	ld [wEnemyMonOrTrainerClass], a

        # Compare A with OPP_ID_OFFSET
        self.A = [wEngagedTrainerSet]
        # Jump to c, .noTrainer
        # 	ld [wTrainerNo], a

        return
        # .noTrainer

        # 	ld [wCurEnemyLevel], a

        return
        # 

        # LABEL: GetSpritePosition1:
        self.HL = _GetSpritePosition1
        # Jump to SpritePositionBankswitch
        # 

        # LABEL: GetSpritePosition2:
        self.HL = _GetSpritePosition2
        # Jump to SpritePositionBankswitch
        # 

        # LABEL: SetSpritePosition1:
        self.HL = _SetSpritePosition1
        # Jump to SpritePositionBankswitch
        # 

        # LABEL: SetSpritePosition2:
        self.HL = _SetSpritePosition2
        # LABEL: SpritePositionBankswitch:
        self.B = BANK("Trainer Sight")
        # Jump to Bankswitch  #  indirect jump to one of the four functions
        # 

        # LABEL: CheckForEngagingTrainers:
        self.A = 0
        # self.ReadTrainerHeaderInfo()  #  read trainer flag's bit (unused)
        self.D = self.H  #  store trainer header address in de
        self.E = self.L
        # .trainerLoop

        # self.StoreTrainerHeaderPointer()  #  set trainer header pointer to current trainer
        self.A = [de]
        # 	ld [wSpriteIndex], a                     ; store trainer flag's bit

        # 	ld [wTrainerHeaderFlagBit], a

        # Compare A with -1
        # 	ret z

        self.A = 0x2
        # self.ReadTrainerHeaderInfo()  #  read trainer flag's byte ptr
        self.B = FLAG_TEST
        self.A = [wTrainerHeaderFlagBit]
        self.C = self.A
        # self.TrainerFlagAction()  #  read trainer flag
        self.A = self.C
        self.A = self.A & self.A  #  has the trainer already been defeated?
        # Jump to nz, .continue
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push hl
        self.A = 0
        # self.ReadTrainerHeaderInfo()  #  get trainer header pointer
        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]  #  read trainer engage distance
        # Stack operation: pop hl
        # 	ld [wTrainerEngageDistance], a

        self.A = [wSpriteIndex]
        # 	swap a

        # 	ld [wTrainerSpriteOffset], a

        # 	predef TrainerEngage

        # Stack operation: pop de
        # Stack operation: pop hl
        self.A = [wTrainerSpriteOffset]
        self.A = self.A & self.A
        # 	ret nz        ; break if the trainer is engaging

        # .continue

        self.HL = 0xc
        self.HL = (self.HL + DE) & 0xFF
        self.D = self.H
        self.E = self.L
        # Jump to .trainerLoop
        # 

        # ; hl = text if the player wins

        # ; de = text if the player loses

        # LABEL: SaveEndBattleTextPointers:
        # 	ldh a, [hLoadedROMBank]

        # 	ld [wEndBattleTextRomBank], a

        self.A = self.H
        # 	ld [wEndBattleWinTextPointer], a

        self.A = self.L
        # 	ld [wEndBattleWinTextPointer + 1], a

        self.A = self.D
        # 	ld [wEndBattleLoseTextPointer], a

        self.A = self.E
        # 	ld [wEndBattleLoseTextPointer + 1], a

        return
        # 

        # ; loads data of some trainer on the current map and plays pre-battle music

        # ; [wSpriteIndex]: sprite ID of trainer who is engaged

        # LABEL: EngageMapTrainer:
        self.HL = wMapSpriteExtraData
        self.D = 0x0
        self.A = [wSpriteIndex]
        self.A = (self.A - 1) & 0xFF
        # 	add a

        self.E = self.A
        self.HL = (self.HL + DE) & 0xFF  #  seek to engaged trainer data
        self.A = [hli]  #  load trainer class
        # 	ld [wEngagedTrainerClass], a

        self.A = [hl]  #  load trainer mon set
        # 	ld [wEngagedTrainerSet], a

        # Jump to PlayTrainerMusic
        # 

        # LABEL: PrintEndBattleText:
        # Stack operation: push hl
        self.HL = wStatusFlags3
        # 	bit BIT_PRINT_END_BATTLE_TEXT, [hl]

        # 	res BIT_PRINT_END_BATTLE_TEXT, [hl]

        # Stack operation: pop hl
        # 	ret z

        # 	ldh a, [hLoadedROMBank]

        # Stack operation: push af
        self.A = [wEndBattleTextRomBank]
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # Stack operation: push hl
        # 	farcall SaveTrainerName

        self.HL = TrainerEndBattleText
        # self.PrintText()
        # Stack operation: pop hl
        # Stack operation: pop af
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # 	farcall SetEnemyTrainerToStayAndFaceAnyDirection

        # Jump to WaitForSoundToFinish
        # 

        # LABEL: GetSavedEndBattleTextPointer:
        self.A = [wBattleResult]
        self.A = self.A & self.A
        # ; won battle

        # Jump to nz, .lostBattle
        self.A = [wEndBattleWinTextPointer]
        self.H = self.A
        self.A = [wEndBattleWinTextPointer + 1]
        self.L = self.A
        return
        # .lostBattle

        self.A = [wEndBattleLoseTextPointer]
        self.H = self.A
        self.A = [wEndBattleLoseTextPointer + 1]
        self.L = self.A
        return
        # 

        # LABEL: TrainerEndBattleText:
        # 	text_far _TrainerNameText

        # 	text_asm

        # self.GetSavedEndBattleTextPointer()
        # self.TextCommandProcessor()
        # Jump to TextScriptEnd
        # 

        # ; only engage with the trainer if the player is not already

        # ; engaged with another trainer

        # ; XXX unused?

        # LABEL: CheckIfAlreadyEngaged:
        self.A = [wMiscFlags]
        # 	bit BIT_SEEN_BY_TRAINER, a

        # 	ret nz

        # self.EngageMapTrainer()
        self.A = 0
        return
        # 

        # LABEL: PlayTrainerMusic:
        self.A = [wEngagedTrainerClass]
        # Compare A with OPP_RIVAL1
        # 	ret z

        # Compare A with OPP_RIVAL2
        # 	ret z

        # Compare A with OPP_RIVAL3
        # 	ret z

        self.A = [wGymLeaderNo]
        self.A = self.A & self.A
        # 	ret nz

        self.A = 0
        # 	ld [wAudioFadeOutControl], a

        self.A = SFX_STOP_ALL_MUSIC
        # self.PlaySound()
        self.A = BANK(Music_MeetEvilTrainer)
        # 	ld [wAudioROMBank], a

        # 	ld [wAudioSavedROMBank], a

        self.A = [wEngagedTrainerClass]
        self.B = self.A
        self.HL = EvilTrainerList
        # .evilTrainerListLoop

        self.A = [hli]
        # Compare A with $ff
        # Jump to z, .noEvilTrainer
        # Compare A with b
        # Jump to nz, .evilTrainerListLoop
        self.A = MUSIC_MEET_EVIL_TRAINER
        # Jump to .PlaySound
        # .noEvilTrainer

        self.HL = FemaleTrainerList
        # .femaleTrainerListLoop

        self.A = [hli]
        # Compare A with $ff
        # Jump to z, .maleTrainer
        # Compare A with b
        # Jump to nz, .femaleTrainerListLoop
        self.A = MUSIC_MEET_FEMALE_TRAINER
        # Jump to .PlaySound
        # .maleTrainer

        self.A = MUSIC_MEET_MALE_TRAINER
        # .PlaySound

        # 	ld [wNewSoundID], a

        # Jump to PlaySound
        # 

        # INCLUDE "data/trainers/encounter_types.asm"


