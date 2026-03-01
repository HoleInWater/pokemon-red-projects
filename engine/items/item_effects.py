class Z80_engine_items_item_effects:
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
        # LABEL: UseItem_:
        self.A = 1
        # 	ld [wActionResultOrTookBattleTurn], a ; initialise to success value

        self.A = [wCurItem]
        # Compare A with HM01
        # Jump to nc, ItemUseTMHM
        self.HL = ItemUsePtrTable
        self.A = (self.A - 1) & 0xFF
        # 	add a

        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # Jump to hl
        # 

        # LABEL: ItemUsePtrTable
        # ; entries correspond to item ids

        # 	dw ItemUseBall       ; MASTER_BALL

        # 	dw ItemUseBall       ; ULTRA_BALL

        # 	dw ItemUseBall       ; GREAT_BALL

        # 	dw ItemUseBall       ; POKE_BALL

        # 	dw ItemUseTownMap    ; TOWN_MAP

        # 	dw ItemUseBicycle    ; BICYCLE

        # 	dw ItemUseSurfboard  ; SURFBOARD

        # 	dw ItemUseBall       ; SAFARI_BALL

        # 	dw ItemUsePokedex    ; POKEDEX

        # 	dw ItemUseEvoStone   ; MOON_STONE

        # 	dw ItemUseMedicine   ; ANTIDOTE

        # 	dw ItemUseMedicine   ; BURN_HEAL

        # 	dw ItemUseMedicine   ; ICE_HEAL

        # 	dw ItemUseMedicine   ; AWAKENING

        # 	dw ItemUseMedicine   ; PARLYZ_HEAL

        # 	dw ItemUseMedicine   ; FULL_RESTORE

        # 	dw ItemUseMedicine   ; MAX_POTION

        # 	dw ItemUseMedicine   ; HYPER_POTION

        # 	dw ItemUseMedicine   ; SUPER_POTION

        # 	dw ItemUseMedicine   ; POTION

        # 	dw ItemUseBait       ; BOULDERBADGE

        # 	dw ItemUseRock       ; CASCADEBADGE

        # 	dw UnusableItem      ; THUNDERBADGE

        # 	dw UnusableItem      ; RAINBOWBADGE

        # 	dw UnusableItem      ; SOULBADGE

        # 	dw UnusableItem      ; MARSHBADGE

        # 	dw UnusableItem      ; VOLCANOBADGE

        # 	dw UnusableItem      ; EARTHBADGE

        # 	dw ItemUseEscapeRope ; ESCAPE_ROPE

        # 	dw ItemUseRepel      ; REPEL

        # 	dw UnusableItem      ; OLD_AMBER

        # 	dw ItemUseEvoStone   ; FIRE_STONE

        # 	dw ItemUseEvoStone   ; THUNDER_STONE

        # 	dw ItemUseEvoStone   ; WATER_STONE

        # 	dw ItemUseVitamin    ; HP_UP

        # 	dw ItemUseVitamin    ; PROTEIN

        # 	dw ItemUseVitamin    ; IRON

        # 	dw ItemUseVitamin    ; CARBOS

        # 	dw ItemUseVitamin    ; CALCIUM

        # 	dw ItemUseVitamin    ; RARE_CANDY

        # 	dw UnusableItem      ; DOME_FOSSIL

        # 	dw UnusableItem      ; HELIX_FOSSIL

        # 	dw UnusableItem      ; SECRET_KEY

        # 	dw UnusableItem      ; ITEM_2C

        # 	dw UnusableItem      ; BIKE_VOUCHER

        # 	dw ItemUseXAccuracy  ; X_ACCURACY

        # 	dw ItemUseEvoStone   ; LEAF_STONE

        # 	dw ItemUseCardKey    ; CARD_KEY

        # 	dw UnusableItem      ; NUGGET

        # 	dw UnusableItem      ; ITEM_32

        # 	dw ItemUsePokeDoll   ; POKE_DOLL

        # 	dw ItemUseMedicine   ; FULL_HEAL

        # 	dw ItemUseMedicine   ; REVIVE

        # 	dw ItemUseMedicine   ; MAX_REVIVE

        # 	dw ItemUseGuardSpec  ; GUARD_SPEC

        # 	dw ItemUseSuperRepel ; SUPER_REPEL

        # 	dw ItemUseMaxRepel   ; MAX_REPEL

        # 	dw ItemUseDireHit    ; DIRE_HIT

        # 	dw UnusableItem      ; COIN

        # 	dw ItemUseMedicine   ; FRESH_WATER

        # 	dw ItemUseMedicine   ; SODA_POP

        # 	dw ItemUseMedicine   ; LEMONADE

        # 	dw UnusableItem      ; S_S_TICKET

        # 	dw UnusableItem      ; GOLD_TEETH

        # 	dw ItemUseXStat      ; X_ATTACK

        # 	dw ItemUseXStat      ; X_DEFEND

        # 	dw ItemUseXStat      ; X_SPEED

        # 	dw ItemUseXStat      ; X_SPECIAL

        # 	dw ItemUseCoinCase   ; COIN_CASE

        # 	dw ItemUseOaksParcel ; OAKS_PARCEL

        # 	dw ItemUseItemfinder ; ITEMFINDER

        # 	dw UnusableItem      ; SILPH_SCOPE

        # 	dw ItemUsePokeFlute  ; POKE_FLUTE

        # 	dw UnusableItem      ; LIFT_KEY

        # 	dw UnusableItem      ; EXP_ALL

        # 	dw ItemUseOldRod     ; OLD_ROD

        # 	dw ItemUseGoodRod    ; GOOD_ROD

        # 	dw ItemUseSuperRod   ; SUPER_ROD

        # 	dw ItemUsePPUp       ; PP_UP

        # 	dw ItemUsePPRestore  ; ETHER

        # 	dw ItemUsePPRestore  ; MAX_ETHER

        # 	dw ItemUsePPRestore  ; ELIXER

        # 	dw ItemUsePPRestore  ; MAX_ELIXER

        # 

        # LABEL: ItemUseBall
        # 

        # ; Balls can't be used out of battle.

        self.A = [wIsInBattle]
        self.A = self.A & self.A
        # Jump to z, ItemUseNotTime
        # 

        # ; Balls can't catch trainers' Pokémon.

        self.A = (self.A - 1) & 0xFF
        # Jump to nz, ThrowBallAtTrainerMon
        # 

        # ; If this is for the old man battle, skip checking if the party & box are full.

        self.A = [wBattleType]
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .canUseBall
        # 

        self.A = [wPartyCount]  #  is party full?
        # Compare A with PARTY_LENGTH
        # Jump to nz, .canUseBall
        self.A = [wBoxCount]  #  is box full?
        # Compare A with MONS_PER_BOX
        # Jump to z, BoxFullCannotThrowBall
        # 

        # .canUseBall

        self.A = 0
        # 	ld [wCapturedMonSpecies], a

        # 

        self.A = [wBattleType]
        # Compare A with BATTLE_TYPE_SAFARI
        # Jump to nz, .skipSafariZoneCode
        # 

        # .safariZone

        self.HL = wNumSafariBalls
        # 	dec [hl] ; remove a Safari Ball

        # 

        # .skipSafariZoneCode

        # self.RunDefaultPaletteCommand()
        # 

        self.A = 0x43  #  successful capture value
        # 	ld [wPokeBallAnimData], a

        # 

        # self.LoadScreenTilesFromBuffer1()
        self.HL = ItemUseText00
        # self.PrintText()
        # 

        # ; If the player is fighting an unidentified ghost, set the value that indicates

        # ; the Pokémon can't be caught and skip the capture calculations.

        # 	callfar IsGhostBattle

        self.B = 0x10  #  can't be caught value
        # Jump to z, .setAnimData
        # 

        self.A = [wBattleType]
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .notOldManBattle
        # 

        # .oldManBattle

        self.HL = wGrassRate
        self.DE = wPlayerName
        self.BC = 0xNAME_LENGT
        # self.CopyData()  #  save the player's name in the Wild Monster data (part of the Cinnabar Island Missingno. glitch)
        # Jump to .captured
        # 

        # .notOldManBattle

        # ; If the player is fighting the ghost Marowak, set the value that indicates the

        # ; Pokémon can't be caught and skip the capture calculations.

        self.A = [wCurMap]
        # Compare A with POKEMON_TOWER_6F
        # Jump to nz, .loop
        self.A = [wEnemyMonSpecies2]
        # Compare A with RESTLESS_SOUL
        self.B = 0x10  #  can't be caught value
        # Jump to z, .setAnimData
        # 

        # ; Get the first random number. Let it be called Rand1.

        # ; Rand1 must be within a certain range according the kind of ball being thrown.

        # ; The ranges are as follows.

        # ; Poké Ball:         [0, 255]

        # ; Great Ball:        [0, 200]

        # ; Ultra/Safari Ball: [0, 150]

        # ; Loop until an acceptable number is found.

        # 

        # .loop

        # self.Random()
        self.B = self.A
        # 

        # ; Get the item ID.

        self.HL = wCurItem
        self.A = [hl]
        # 

        # ; The Master Ball always succeeds.

        # Compare A with MASTER_BALL
        # Jump to z, .captured
        # 

        # ; Anything will do for the basic Poké Ball.

        # Compare A with POKE_BALL
        # Jump to z, .checkForAilments
        # 

        # ; If it's a Great/Ultra/Safari Ball and Rand1 is greater than 200, try again.

        self.A = 200
        # Compare A with b
        # Jump to c, .loop
        # 

        # ; Less than or equal to 200 is good enough for a Great Ball.

        self.A = [hl]
        # Compare A with GREAT_BALL
        # Jump to z, .checkForAilments
        # 

        # ; If it's an Ultra/Safari Ball and Rand1 is greater than 150, try again.

        self.A = 150
        # Compare A with b
        # Jump to c, .loop
        # 

        # .checkForAilments

        # ; Pokémon can be caught more easily with a status ailment.

        # ; Depending on the status ailment, a certain value will be subtracted from

        # ; Rand1. Let this value be called Status.

        # ; The larger Status is, the more easily the Pokémon can be caught.

        # ; no status ailment:     Status = 0

        # ; Burn/Paralysis/Poison: Status = 12

        # ; Freeze/Sleep:          Status = 25

        # ; If Status is greater than Rand1, the Pokémon will be caught for sure.

        self.A = [wEnemyMonStatus]
        self.A = self.A & self.A
        # Jump to z, .skipAilmentValueSubtraction  #  no ailments
        self.A = self.A & (1 << FRZ) | SLP_MASK
        self.C = 12
        # Jump to z, .notFrozenOrAsleep
        self.C = 25
        # .notFrozenOrAsleep

        self.A = self.B
        self.A = (self.A - self.C) & 0xFF
        # Jump to c, .captured
        self.B = self.A
        # 

        # .skipAilmentValueSubtraction

        # Stack operation: push bc  #  save (Rand1 - Status)
        # 

        # ; Calculate MaxHP * 255.

        self.A = 0
        # 	ldh [hMultiplicand], a

        self.HL = wEnemyMonMaxHP
        self.A = [hli]
        # 	ldh [hMultiplicand + 1], a

        self.A = [hl]
        # 	ldh [hMultiplicand + 2], a

        self.A = 255
        # 	ldh [hMultiplier], a

        # self.Multiply()
        # 

        # ; Determine BallFactor. It's 8 for Great Balls and 12 for the others.

        self.A = [wCurItem]
        # Compare A with GREAT_BALL
        self.A = 12
        # Jump to nz, .skip1
        self.A = 8
        # 

        # .skip1

        # ; Note that the results of all division operations are floored.

        # 

        # ; Calculate (MaxHP * 255) / BallFactor.

        # 	ldh [hDivisor], a

        self.B = 4  #  number of bytes in dividend
        # self.Divide()
        # 

        # ; Divide the enemy's current HP by 4. HP is not supposed to exceed 999 so

        # ; the result should fit in a. If the division results in a quotient of 0,

        # ; change it to 1.

        self.HL = wEnemyMonHP
        self.A = [hli]
        self.B = self.A
        self.A = [hl]
        # 	srl b

        # 	rr a

        # 	srl b

        # 	rr a

        self.A = self.A & self.A
        # Jump to nz, .skip2
        self.A = (self.A + 1) & 0xFF
        # 

        # .skip2

        # ; Let W = ((MaxHP * 255) / BallFactor) / max(HP / 4, 1). Calculate W.

        # 	ldh [hDivisor], a

        self.B = 4
        # self.Divide()
        # 

        # ; If W > 255, store 255 in [hQuotient + 3].

        # ; Let X = min(W, 255) = [hQuotient + 3].

        # 	ldh a, [hQuotient + 2]

        self.A = self.A & self.A
        # Jump to z, .skip3
        self.A = 255
        # 	ldh [hQuotient + 3], a

        # 

        # .skip3

        # Stack operation: pop bc  #  b = Rand1 - Status
        # 

        # ; If Rand1 - Status > CatchRate, the ball fails to capture the Pokémon.

        self.A = [wEnemyMonActualCatchRate]
        # Compare A with b
        # Jump to c, .failedToCapture
        # 

        # ; If W > 255, the ball captures the Pokémon.

        # 	ldh a, [hQuotient + 2]

        self.A = self.A & self.A
        # Jump to nz, .captured
        # 

        # self.Random()  #  Let this random number be called Rand2.
        # 

        # ; If Rand2 > X, the ball fails to capture the Pokémon.

        self.B = self.A
        # 	ldh a, [hQuotient + 3]

        # Compare A with b
        # Jump to c, .failedToCapture
        # 

        # .captured

        # Jump to .skipShakeCalculations
        # 

        # .failedToCapture

        # 	ldh a, [hQuotient + 3]

        # 	ld [wPokeBallCaptureCalcTemp], a ; Save X.

        # 

        # ; Calculate CatchRate * 100.

        self.A = 0
        # 	ldh [hMultiplicand], a

        # 	ldh [hMultiplicand + 1], a

        self.A = [wEnemyMonActualCatchRate]
        # 	ldh [hMultiplicand + 2], a

        self.A = 100
        # 	ldh [hMultiplier], a

        # self.Multiply()
        # 

        # ; Determine BallFactor2.

        # ; Poké Ball:         BallFactor2 = 255

        # ; Great Ball:        BallFactor2 = 200

        # ; Ultra/Safari Ball: BallFactor2 = 150

        self.A = [wCurItem]
        self.B = 255
        # Compare A with POKE_BALL
        # Jump to z, .skip4
        self.B = 200
        # Compare A with GREAT_BALL
        # Jump to z, .skip4
        self.B = 150
        # Compare A with ULTRA_BALL
        # Jump to z, .skip4
        # 

        # .skip4

        # ; Let Y = (CatchRate * 100) / BallFactor2. Calculate Y.

        self.A = self.B
        # 	ldh [hDivisor], a

        self.B = 4
        # self.Divide()
        # 

        # ; If Y > 255, there are 3 shakes.

        # ; Note that this shouldn't be possible.

        # ; The maximum value of Y is (255 * 100) / 150 = 170.

        # 	ldh a, [hQuotient + 2]

        self.A = self.A & self.A
        self.B = 0x63  #  3 shakes
        # Jump to nz, .setAnimData
        # 

        # ; Calculate X * Y.

        self.A = [wPokeBallCaptureCalcTemp]
        # 	ldh [hMultiplier], a

        # self.Multiply()
        # 

        # ; Calculate (X * Y) / 255.

        self.A = 255
        # 	ldh [hDivisor], a

        self.B = 4
        # self.Divide()
        # 

        # ; Determine Status2.

        # ; no status ailment:     Status2 = 0

        # ; Burn/Paralysis/Poison: Status2 = 5

        # ; Freeze/Sleep:          Status2 = 10

        self.A = [wEnemyMonStatus]
        self.A = self.A & self.A
        # Jump to z, .skip5
        self.A = self.A & (1 << FRZ) | SLP_MASK
        self.B = 5
        # Jump to z, .addAilmentValue
        self.B = 10
        # 

        # .addAilmentValue

        # ; If the Pokémon has a status ailment, add Status2.

        # 	ldh a, [hQuotient + 3]

        # 	add b

        # 	ldh [hQuotient + 3], a

        # 

        # .skip5

        # ; Finally determine the number of shakes.

        # ; Let Z = ((X * Y) / 255) + Status2 = [hQuotient + 3].

        # ; The number of shakes depend on the range Z is in.

        # ; 0  ≤ Z < 10: 0 shakes (the ball misses)

        # ; 10 ≤ Z < 30: 1 shake

        # ; 30 ≤ Z < 70: 2 shakes

        # ; 70 ≤ Z:      3 shakes

        # 	ldh a, [hQuotient + 3]

        # Compare A with 10
        self.B = 0x20
        # Jump to c, .setAnimData
        # Compare A with 30
        self.B = 0x61
        # Jump to c, .setAnimData
        # Compare A with 70
        self.B = 0x62
        # Jump to c, .setAnimData
        self.B = 0x63
        # 

        # .setAnimData

        self.A = self.B
        # 	ld [wPokeBallAnimData], a

        # 

        # .skipShakeCalculations

        self.C = 20
        # self.DelayFrames()
        # 

        # ; Do the animation.

        self.A = TOSS_ANIM
        # 	ld [wAnimationID], a

        self.A = 0
        # 	ldh [hWhoseTurn], a

        # 	ld [wAnimationType], a

        # 	ld [wDamageMultipliers], a

        self.A = [wWhichPokemon]
        # Stack operation: push af
        self.A = [wCurItem]
        # Stack operation: push af
        # 	predef MoveAnimation

        # Stack operation: pop af
        # 	ld [wCurItem], a

        # Stack operation: pop af
        # 	ld [wWhichPokemon], a

        # 

        # ; Determine the message to display from the animation.

        self.A = [wPokeBallAnimData]
        # Compare A with $10
        self.HL = ItemUseBallText00
        # Jump to z, .printMessage
        # Compare A with $20
        self.HL = ItemUseBallText01
        # Jump to z, .printMessage
        # Compare A with $61
        self.HL = ItemUseBallText02
        # Jump to z, .printMessage
        # Compare A with $62
        self.HL = ItemUseBallText03
        # Jump to z, .printMessage
        # Compare A with $63
        self.HL = ItemUseBallText04
        # Jump to z, .printMessage
        # 

        # ; Save current HP.

        self.HL = wEnemyMonHP
        self.A = [hli]
        # Stack operation: push af
        self.A = [hli]
        # Stack operation: push af
        # 

        # ; Save status ailment.

        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]
        # Stack operation: push af
        # 

        # Stack operation: push hl
        # 

        # ; Bug: If the Pokémon is transformed, the Pokémon is assumed to be a Ditto.

        # ; This is a bug because a wild Pokémon could have used Transform via

        # ; Mirror Move even though the only wild Pokémon that knows Transform is Ditto.

        self.HL = wEnemyBattleStatus3
        # 	bit TRANSFORMED, [hl]

        # Jump to z, .notTransformed
        self.A = DITTO
        # 	ld [wEnemyMonSpecies2], a

        # Jump to .skip6
        # 

        # .notTransformed

        # ; If the Pokémon is not transformed, set the transformed bit and copy the

        # ; DVs to wTransformedEnemyMonOriginalDVs so that LoadEnemyMonData won't generate

        # ; new DVs.

        # 	set TRANSFORMED, [hl]

        self.HL = wTransformedEnemyMonOriginalDVs
        self.A = [wEnemyMonDVs]
        # 	ld [hli], a

        self.A = [wEnemyMonDVs + 1]
        # 	ld [hl], a

        # 

        # .skip6

        self.A = [wCurPartySpecies]
        # Stack operation: push af
        self.A = [wEnemyMonSpecies2]
        # 	ld [wCurPartySpecies], a

        self.A = [wEnemyMonLevel]
        # 	ld [wCurEnemyLevel], a

        # 	callfar LoadEnemyMonData

        # Stack operation: pop af
        # 	ld [wCurPartySpecies], a

        # Stack operation: pop hl
        # Stack operation: pop af
        # 	ld [hld], a

        self.HL = (self.HL - 1) & 0xFF
        # Stack operation: pop af
        # 	ld [hld], a

        # Stack operation: pop af
        # 	ld [hl], a

        self.A = [wEnemyMonSpecies]
        # 	ld [wCapturedMonSpecies], a

        # 	ld [wCurPartySpecies], a

        # 	ld [wPokedexNum], a

        self.A = [wBattleType]
        self.A = (self.A - 1) & 0xFF  #  is this the old man battle?
        # Jump to z, .oldManCaughtMon  #  if so, don't give the player the caught Pokémon
        # 

        self.HL = ItemUseBallText05
        # self.PrintText()
        # 

        # ; Add the caught Pokémon to the Pokédex.

        # 	predef IndexToPokedex

        self.A = [wPokedexNum]
        self.A = (self.A - 1) & 0xFF
        self.C = self.A
        self.B = FLAG_TEST
        self.HL = wPokedexOwned
        # 	predef FlagActionPredef

        self.A = self.C
        # Stack operation: push af
        self.A = [wPokedexNum]
        self.A = (self.A - 1) & 0xFF
        self.C = self.A
        self.B = FLAG_SET
        # 	predef FlagActionPredef

        # Stack operation: pop af
        # 

        self.A = self.A & self.A  #  was the Pokémon already in the Pokédex?
        # Jump to nz, .skipShowingPokedexData  #  if so, don't show the Pokédex data
        # 

        self.HL = ItemUseBallText06
        # self.PrintText()
        # self.ClearSprites()
        self.A = [wEnemyMonSpecies]
        # 	ld [wPokedexNum], a

        # 	predef ShowPokedexData

        # 

        # .skipShowingPokedexData

        self.A = [wPartyCount]
        # Compare A with PARTY_LENGTH  #  is party full?
        # Jump to z, .sendToBox
        self.A = 0  #  PLAYER_PARTY_DATA
        # 	ld [wMonDataLocation], a

        # self.ClearSprites()
        # self.AddPartyMon()
        # Jump to .done
        # 

        # .sendToBox

        # self.ClearSprites()
        # self.SendNewMonToBox()
        self.HL = ItemUseBallText07
        # 	CheckEvent EVENT_MET_BILL

        # Jump to nz, .printTransferredToPCText
        self.HL = ItemUseBallText08
        # .printTransferredToPCText

        # self.PrintText()
        # Jump to .done
        # 

        # .oldManCaughtMon

        self.HL = ItemUseBallText05
        # 

        # .printMessage

        # self.PrintText()
        # self.ClearSprites()
        # 

        # .done

        self.A = [wBattleType]
        self.A = self.A & self.A  #  is this the old man battle?
        # 	ret nz ; if so, don't remove a ball from the bag

        # 

        # ; Remove a ball from the bag.

        self.HL = wNumBagItems
        self.A = (self.A + 1) & 0xFF
        # 	ld [wItemQuantity], a

        # Jump to RemoveItemFromInventory
        # 

        # LABEL: ItemUseBallText00
        # ;"It dodged the thrown ball!"

        # ;"This pokemon can't be caught"

        # 	text_far _ItemUseBallText00

        # 	text_end

        # LABEL: ItemUseBallText01
        # ;"You missed the pokemon!"

        # 	text_far _ItemUseBallText01

        # 	text_end

        # LABEL: ItemUseBallText02
        # ;"Darn! The pokemon broke free!"

        # 	text_far _ItemUseBallText02

        # 	text_end

        # LABEL: ItemUseBallText03
        # ;"Aww! It appeared to be caught!"

        # 	text_far _ItemUseBallText03

        # 	text_end

        # LABEL: ItemUseBallText04
        # ;"Shoot! It was so close too!"

        # 	text_far _ItemUseBallText04

        # 	text_end

        # LABEL: ItemUseBallText05
        # ;"All right! {MonName} was caught!"

        # ;play sound

        # 	text_far _ItemUseBallText05

        # 	sound_caught_mon

        # 	text_promptbutton

        # 	text_end

        # LABEL: ItemUseBallText07
        # ;"X was transferred to Bill's PC"

        # 	text_far _ItemUseBallText07

        # 	text_end

        # LABEL: ItemUseBallText08
        # ;"X was transferred to someone's PC"

        # 	text_far _ItemUseBallText08

        # 	text_end

        # 

        # LABEL: ItemUseBallText06
        # ;"New DEX data will be added..."

        # ;play sound

        # 	text_far _ItemUseBallText06

        # 	sound_dex_page_added

        # 	text_promptbutton

        # 	text_end

        # 

        # LABEL: ItemUseTownMap
        self.A = [wIsInBattle]
        self.A = self.A & self.A
        # Jump to nz, ItemUseNotTime
        # 	farjp DisplayTownMap

        # 

        # LABEL: ItemUseBicycle
        self.A = [wIsInBattle]
        self.A = self.A & self.A
        # Jump to nz, ItemUseNotTime
        self.A = [wWalkBikeSurfState]
        # 	ld [wWalkBikeSurfStateCopy], a

        # Compare A with 2  #  is the player surfing?
        # Jump to z, ItemUseNotTime
        self.A = (self.A - 1) & 0xFF  #  is player already bicycling?
        # Jump to nz, .tryToGetOnBike
        # .getOffBike

        # self.ItemUseReloadOverworldData()
        self.A = 0
        # 	ld [wWalkBikeSurfState], a ; change player state to walking

        # self.PlayDefaultMusic()  #  play walking music
        self.HL = GotOffBicycleText
        # Jump to .printText
        # .tryToGetOnBike

        # self.IsBikeRidingAllowed()
        # Jump to nc, NoCyclingAllowedHere
        # self.ItemUseReloadOverworldData()
        self.A = 0  #  no keys pressed
        # 	ldh [hJoyHeld], a ; current joypad state

        self.A = (self.A + 1) & 0xFF
        # 	ld [wWalkBikeSurfState], a ; change player state to bicycling

        self.HL = GotOnBicycleText
        # self.PlayDefaultMusic()  #  play bike riding music
        # .printText

        # Jump to PrintText
        # 

        # ; indirectly used by SURF in StartMenu_Pokemon.surf

        # LABEL: ItemUseSurfboard
        self.A = [wWalkBikeSurfState]
        # 	ld [wWalkBikeSurfStateCopy], a

        # Compare A with 2  #  is the player already surfing?
        # Jump to z, .tryToStopSurfing
        # .tryToSurf

        # self.IsNextTileShoreOrWater()
        # Jump to c, SurfingAttemptFailed
        self.HL = TilePairCollisionsWater
        # self.CheckForTilePairCollisions()
        # Jump to c, SurfingAttemptFailed
        # .surf

        # self..makePlayerMoveForward()
        self.HL = wStatusFlags5
        # 	set BIT_SCRIPTED_MOVEMENT_STATE, [hl]

        self.A = 2
        # 	ld [wWalkBikeSurfState], a ; change player state to surfing

        # self.PlayDefaultMusic()  #  play surfing music
        self.HL = SurfingGotOnText
        # Jump to PrintText
        # .tryToStopSurfing

        self.A = 0
        # 	ldh [hSpriteIndex], a

        self.D = 16  #  talking range in pixels (normal range)
        # self.IsSpriteInFrontOfPlayer2()
        # 	res BIT_FACE_PLAYER, [hl]

        # 	ldh a, [hSpriteIndex]

        self.A = self.A & self.A  #  is there a sprite in the way?
        # Jump to nz, .cannotStopSurfing
        self.HL = TilePairCollisionsWater
        # self.CheckForTilePairCollisions()
        # Jump to c, .cannotStopSurfing
        self.HL = wTilesetCollisionPtr  #  pointer to list of passable tiles
        self.A = [hli]
        self.H = [hl]
        self.L = self.A  #  hl now points to passable tiles
        self.A = [wTileInFrontOfPlayer]  #  tile in front of the player
        self.B = self.A
        # .passableTileLoop

        self.A = [hli]
        # Compare A with b
        # Jump to z, .stopSurfing
        # Compare A with $ff
        # Jump to nz, .passableTileLoop
        # .cannotStopSurfing

        self.HL = SurfingNoPlaceToGetOffText
        # Jump to PrintText
        # .stopSurfing

        # self..makePlayerMoveForward()
        self.HL = wStatusFlags5
        # 	set BIT_SCRIPTED_MOVEMENT_STATE, [hl]

        self.A = 0
        # 	ld [wWalkBikeSurfState], a ; change player state to walking

        self.A = (self.A - 1) & 0xFF
        # 	ld [wJoyIgnore], a

        # self.PlayDefaultMusic()  #  play walking music
        # Jump to LoadWalkingPlayerSpriteGraphics
        # ; uses a simulated button press to make the player move forward

        # .makePlayerMoveForward

        self.A = [wPlayerDirection]  #  direction the player is going
        # 	bit PLAYER_DIR_BIT_UP, a

        self.B = PAD_UP
        # Jump to nz, .storeSimulatedButtonPress
        # 	bit PLAYER_DIR_BIT_DOWN, a

        self.B = PAD_DOWN
        # Jump to nz, .storeSimulatedButtonPress
        # 	bit PLAYER_DIR_BIT_LEFT, a

        self.B = PAD_LEFT
        # Jump to nz, .storeSimulatedButtonPress
        self.B = PAD_RIGHT
        # .storeSimulatedButtonPress

        self.A = self.B
        # 	ld [wSimulatedJoypadStatesEnd], a

        self.A = 0
        # 	ld [wUnusedSimulatedJoypadStatesMask], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [wSimulatedJoypadStatesIndex], a

        return
        # 

        # LABEL: SurfingGotOnText
        # 	text_far _SurfingGotOnText

        # 	text_end

        # 

        # LABEL: SurfingNoPlaceToGetOffText
        # 	text_far _SurfingNoPlaceToGetOffText

        # 	text_end

        # 

        # LABEL: ItemUsePokedex
        # 	predef_jump ShowPokedexMenu

        # 

        # LABEL: ItemUseEvoStone
        self.A = [wIsInBattle]
        self.A = self.A & self.A
        # Jump to nz, ItemUseNotTime
        self.A = [wWhichPokemon]
        # Stack operation: push af
        self.A = [wCurItem]
        # 	ld [wEvoStoneItemID], a

        # Stack operation: push af
        self.A = EVO_STONE_PARTY_MENU
        # 	ld [wPartyMenuTypeOrMessageID], a

        self.A = 0xff
        # 	ld [wUpdateSpritesEnabled], a

        # self.DisplayPartyMenu()
        # Stack operation: pop bc
        # Jump to c, .canceledItemUse
        self.A = self.B
        # 	ld [wCurPartySpecies], a

        self.A = TRUE
        # 	ld [wForceEvolution], a

        self.A = SFX_HEAL_AILMENT
        # self.PlaySoundWaitForCurrent()
        # self.WaitForSoundToFinish()
        # 	callfar TryEvolvingMon ; try to evolve pokemon

        self.A = [wEvolutionOccurred]
        self.A = self.A & self.A
        # Jump to z, .noEffect
        # Stack operation: pop af
        # 	ld [wWhichPokemon], a

        self.HL = wNumBagItems
        self.A = 1  #  remove 1 stone
        # 	ld [wItemQuantity], a

        # Jump to RemoveItemFromInventory
        # .noEffect

        # self.ItemUseNoEffect()
        # .canceledItemUse

        self.A = 0
        # 	ld [wActionResultOrTookBattleTurn], a ; item not used

        # Stack operation: pop af
        return
        # 

        # LABEL: ItemUseVitamin
        self.A = [wIsInBattle]
        self.A = self.A & self.A
        # Jump to nz, ItemUseNotTime
        # 

        # LABEL: ItemUseMedicine
        self.A = [wPartyCount]
        self.A = self.A & self.A
        # Jump to z, .emptyParty
        self.A = [wWhichPokemon]
        # Stack operation: push af
        self.A = [wCurItem]
        # Stack operation: push af
        self.A = USE_ITEM_PARTY_MENU
        # 	ld [wPartyMenuTypeOrMessageID], a

        self.A = 0xff
        # 	ld [wUpdateSpritesEnabled], a

        self.A = [wPseudoItemID]
        self.A = self.A & self.A  #  using Softboiled?
        # Jump to z, .notUsingSoftboiled
        # ; if using softboiled

        # self.GoBackToPartyMenu()
        # Jump to .getPartyMonDataAddress
        # .emptyParty

        self.HL = .emptyPartyText
        self.A = 0
        # 	ld [wActionResultOrTookBattleTurn], a ; item use failed

        # Jump to PrintText
        # .emptyPartyText

        # 	text "You don't have"

        # 	line "any #MON!"

        # 	prompt

        # .notUsingSoftboiled

        # self.DisplayPartyMenu()
        # .getPartyMonDataAddress

        # Jump to c, .canceledItemUse
        self.HL = wPartyMons
        self.BC = wPartyMon2 - wPartyMon1
        self.A = [wWhichPokemon]
        # self.AddNTimes()
        self.A = [wWhichPokemon]
        # 	ld [wUsedItemOnWhichPokemon], a

        self.D = self.A
        self.A = [wCurPartySpecies]
        self.E = self.A
        # 	ld [wCurSpecies], a

        # Stack operation: pop af
        # 	ld [wCurItem], a

        # Stack operation: pop af
        # 	ld [wWhichPokemon], a

        self.A = [wPseudoItemID]
        self.A = self.A & self.A  #  using Softboiled?
        # Jump to z, .checkItemType
        # ; if using softboiled

        self.A = [wWhichPokemon]
        # Compare A with d  #  is the pokemon trying to use softboiled on itself?
        # Jump to z, ItemUseMedicine  #  if so, force another choice
        # .checkItemType

        self.A = [wCurItem]
        # Compare A with REVIVE
        # Jump to nc, .healHP  #  if it's a Revive or Max Revive
        # Compare A with FULL_HEAL
        # Jump to z, .cureStatusAilment  #  if it's a Full Heal
        # Compare A with HP_UP
        # Jump to nc, .useVitamin  #  if it's a vitamin or Rare Candy
        # Compare A with FULL_RESTORE
        # Jump to nc, .healHP  #  if it's a Full Restore or one of the potions
        # ; fall through if it's one of the status-specific healing items

        # .cureStatusAilment

        self.BC = wPartyMon1Status - wPartyMon1
        self.HL = (self.HL + BC) & 0xFF  #  hl now points to status
        self.A = [wCurItem]
        # 	lb bc, ANTIDOTE_MSG, 1 << PSN

        # Compare A with ANTIDOTE
        # Jump to z, .checkMonStatus
        # 	lb bc, BURN_HEAL_MSG, 1 << BRN

        # Compare A with BURN_HEAL
        # Jump to z, .checkMonStatus
        # 	lb bc, ICE_HEAL_MSG, 1 << FRZ

        # Compare A with ICE_HEAL
        # Jump to z, .checkMonStatus
        # 	lb bc, AWAKENING_MSG, SLP_MASK

        # Compare A with AWAKENING
        # Jump to z, .checkMonStatus
        # 	lb bc, PARALYZ_HEAL_MSG, 1 << PAR

        # Compare A with PARLYZ_HEAL
        # Jump to z, .checkMonStatus
        # 	lb bc, FULL_HEAL_MSG, $ff ; Full Heal

        # .checkMonStatus

        self.A = [hl]  #  pokemon's status
        self.A = self.A & self.C  #  does the pokemon have a status ailment the item can cure?
        # Jump to z, .healingItemNoEffect
        # ; if the pokemon has a status the item can heal

        self.A = 0
        # 	ld [hl], a ; remove the status ailment in the party data

        self.A = self.B
        # 	ld [wPartyMenuTypeOrMessageID], a ; the message to display for the item used

        self.A = [wPlayerMonNumber]
        # Compare A with d  #  is pokemon the item was used on active in battle?
        # Jump to nz, .doneHealing
        # ; if it is active in battle

        self.A = 0
        # 	ld [wBattleMonStatus], a ; remove the status ailment in the in-battle pokemon data

        # Stack operation: push hl
        self.HL = wPlayerBattleStatus3
        # 	res BADLY_POISONED, [hl] ; heal Toxic status

        # Stack operation: pop hl
        self.BC = wPartyMon1Stats - wPartyMon1Status
        self.HL = (self.HL + BC) & 0xFF  #  hl now points to party stats
        self.DE = wBattleMonStats
        self.BC = NUM_STATS * 2
        # self.CopyData()  #  copy party stats to in-battle stat data
        # 	predef DoubleOrHalveSelectedStats

        # Jump to .doneHealing
        # .healHP

        self.HL = (self.HL + 1) & 0xFF  #  hl = address of current HP
        self.A = [hli]
        self.B = self.A
        # 	ld [wHPBarOldHP+1], a

        self.A = [hl]
        self.C = self.A
        # 	ld [wHPBarOldHP], a ; current HP stored at wHPBarOldHP (2 bytes, big-endian)

        self.A = self.A | self.B
        # Jump to nz, .notFainted
        # .fainted

        self.A = [wCurItem]
        # Compare A with REVIVE
        # Jump to z, .updateInBattleFaintedData
        # Compare A with MAX_REVIVE
        # Jump to z, .updateInBattleFaintedData
        # Jump to .healingItemNoEffect
        # .updateInBattleFaintedData

        self.A = [wIsInBattle]
        self.A = self.A & self.A
        # Jump to z, .compareCurrentHPToMaxHP
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        self.A = [wUsedItemOnWhichPokemon]
        self.C = self.A
        self.HL = wPartyFoughtCurrentEnemyFlags
        self.B = FLAG_TEST
        # 	predef FlagActionPredef

        self.A = self.C
        self.A = self.A & self.A
        # Jump to z, .next
        self.A = [wUsedItemOnWhichPokemon]
        self.C = self.A
        self.HL = wPartyGainExpFlags
        self.B = FLAG_SET
        # 	predef FlagActionPredef

        # .next

        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        # Jump to .compareCurrentHPToMaxHP
        # .notFainted

        self.A = [wCurItem]
        # Compare A with REVIVE
        # Jump to z, .healingItemNoEffect
        # Compare A with MAX_REVIVE
        # Jump to z, .healingItemNoEffect
        # .compareCurrentHPToMaxHP

        # Stack operation: push hl
        # Stack operation: push bc
        self.BC = wPartyMon1MaxHP - (wPartyMon1HP + 1)
        self.HL = (self.HL + BC) & 0xFF  #  hl now points to max HP
        # Stack operation: pop bc
        self.A = [hli]
        # Compare A with b
        # Jump to nz, .skipComparingLSB  #  no need to compare the LSB's if the MSB's don't match
        self.A = [hl]
        # Compare A with c
        # .skipComparingLSB

        # Stack operation: pop hl
        # Jump to nz, .notFullHP
        # .fullHP ; if the pokemon's current HP equals its max HP

        self.A = [wCurItem]
        # Compare A with FULL_RESTORE
        # Jump to nz, .healingItemNoEffect
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.A = [hld]  #  status ailment
        self.A = self.A & self.A  #  does the pokemon have a status ailment?
        # Jump to z, .healingItemNoEffect
        self.A = FULL_HEAL
        # 	ld [wCurItem], a

        self.HL = (self.HL - 1) & 0xFF
        self.HL = (self.HL - 1) & 0xFF
        self.HL = (self.HL - 1) & 0xFF
        # Jump to .cureStatusAilment
        # .notFullHP ; if the pokemon's current HP doesn't equal its max HP

        self.A = 0
        # 	ld [wLowHealthAlarm], a ;disable low health alarm

        # 	ld [wChannelSoundIDs + CHAN5], a

        # Stack operation: push hl
        # Stack operation: push de
        self.BC = wPartyMon1MaxHP - (wPartyMon1HP + 1)
        self.HL = (self.HL + BC) & 0xFF  #  hl now points to max HP
        self.A = [hli]
        # 	ld [wHPBarMaxHP+1], a

        self.A = [hl]
        # 	ld [wHPBarMaxHP], a ; max HP stored at wHPBarMaxHP (2 bytes, big-endian)

        self.A = [wPseudoItemID]
        self.A = self.A & self.A  #  using Softboiled?
        # Jump to z, .notUsingSoftboiled2
        # ; if using softboiled

        self.HL = wHPBarMaxHP
        self.A = [hli]
        # Stack operation: push af
        self.A = [hli]
        # Stack operation: push af
        self.A = [hli]
        # Stack operation: push af
        self.A = [hl]
        # Stack operation: push af
        self.HL = wPartyMon1MaxHP
        self.A = [wWhichPokemon]
        self.BC = wPartyMon2 - wPartyMon1
        # self.AddNTimes()
        self.A = [hli]
        # 	ld [wHPBarMaxHP + 1], a

        # 	ldh [hDividend], a

        self.A = [hl]
        # 	ld [wHPBarMaxHP], a

        # 	ldh [hDividend + 1], a

        self.A = 5
        # 	ldh [hDivisor], a

        self.B = 2  #  number of bytes
        # self.Divide()  #  get 1/5 of max HP of pokemon that used Softboiled
        self.BC = (wPartyMon1HP + 1) - (wPartyMon1MaxHP + 1)
        self.HL = (self.HL + BC) & 0xFF  #  hl now points to LSB of current HP of pokemon that used Softboiled
        # ; subtract 1/5 of max HP from current HP of pokemon that used Softboiled

        # 	ldh a, [hQuotient + 3]

        # Stack operation: push af
        self.B = self.A
        self.A = [hl]
        # 	ld [wHPBarOldHP], a

        self.A = (self.A - self.B) & 0xFF
        # 	ld [hld], a

        # 	ld [wHPBarNewHP], a

        # 	ldh a, [hQuotient + 2]

        self.B = self.A
        self.A = [hl]
        # 	ld [wHPBarOldHP+1], a

        # 	sbc b

        # 	ld [hl], a

        # 	ld [wHPBarNewHP+1], a

        # 	hlcoord 4, 1

        self.A = [wWhichPokemon]
        self.BC = 0x2 * SCREEN_WIDT
        # self.AddNTimes()  #  calculate coordinates of HP bar of pokemon that used Softboiled
        self.A = SFX_HEAL_HP
        # self.PlaySoundWaitForCurrent()
        # 	ldh a, [hUILayoutFlags]

        # 	set BIT_PARTY_MENU_HP_BAR, a

        # 	ldh [hUILayoutFlags], a

        self.A = 0x02
        # 	ld [wHPBarType], a

        # 	predef UpdateHPBar2 ; animate HP bar decrease of pokemon that used Softboiled

        # 	ldh a, [hUILayoutFlags]

        # 	res BIT_PARTY_MENU_HP_BAR, a

        # 	ldh [hUILayoutFlags], a

        # Stack operation: pop af
        self.B = self.A  #  store heal amount (1/5 of max HP)
        self.HL = wHPBarOldHP + 1
        # Stack operation: pop af
        # 	ld [hld], a

        # Stack operation: pop af
        # 	ld [hld], a

        # Stack operation: pop af
        # 	ld [hld], a

        # Stack operation: pop af
        # 	ld [hl], a

        # Jump to .addHealAmount
        # .notUsingSoftboiled2

        self.A = [wCurItem]
        # Compare A with SODA_POP
        self.B = 60  #  Soda Pop heal amount
        # Jump to z, .addHealAmount
        self.B = 80  #  Lemonade heal amount
        # Jump to nc, .addHealAmount
        # Compare A with FRESH_WATER
        self.B = 50  #  Fresh Water heal amount
        # Jump to z, .addHealAmount
        # Compare A with SUPER_POTION
        self.B = 200  #  Hyper Potion heal amount
        # Jump to c, .addHealAmount
        self.B = 50  #  Super Potion heal amount
        # Jump to z, .addHealAmount
        self.B = 20  #  Potion heal amount
        # .addHealAmount

        # Stack operation: pop de
        # Stack operation: pop hl
        self.A = [hl]
        # 	add b

        # 	ld [hld], a

        # 	ld [wHPBarNewHP], a

        self.A = [hl]
        # 	ld [wHPBarNewHP+1], a

        # Jump to nc, .noCarry
        # 	inc [hl]

        self.A = [hl]
        # 	ld [wHPBarNewHP + 1], a

        # .noCarry

        # Stack operation: push de
        self.HL = (self.HL + 1) & 0xFF
        self.D = self.H
        self.E = self.L  #  de now points to current HP
        self.HL = (wPartyMon1MaxHP + 1) - (wPartyMon1HP + 1)
        self.HL = (self.HL + DE) & 0xFF  #  hl now points to max HP
        self.A = [wCurItem]
        # Compare A with REVIVE
        # Jump to z, .setCurrentHPToHalfMaxHP
        self.A = [hld]
        self.B = self.A
        self.A = [de]
        self.A = (self.A - self.B) & 0xFF
        self.DE = (self.DE - 1) & 0xFF
        self.B = [hl]
        self.A = [de]
        # 	sbc b

        # Jump to nc, .setCurrentHPToMaxHp  #  if current HP exceeds max HP after healing
        self.A = [wCurItem]
        # Compare A with HYPER_POTION
        # Jump to c, .setCurrentHPToMaxHp  #  if using a Full Restore or Max Potion
        # Compare A with MAX_REVIVE
        # Jump to z, .setCurrentHPToMaxHp  #  if using a Max Revive
        # Jump to .updateInBattleData
        # .setCurrentHPToHalfMaxHP

        self.HL = (self.HL - 1) & 0xFF
        self.DE = (self.DE - 1) & 0xFF
        self.A = [hli]
        # 	srl a

        # 	ld [de], a

        # 	ld [wHPBarNewHP+1], a

        self.A = [hl]
        # 	rr a

        self.DE = (self.DE + 1) & 0xFF
        # 	ld [de], a

        # 	ld [wHPBarNewHP], a

        self.DE = (self.DE - 1) & 0xFF
        # Jump to .doneHealingPartyHP
        # .setCurrentHPToMaxHp

        self.A = [hli]
        # 	ld [de], a

        # 	ld [wHPBarNewHP+1], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hl]
        # 	ld [de], a

        # 	ld [wHPBarNewHP], a

        self.DE = (self.DE - 1) & 0xFF
        # .doneHealingPartyHP ; done updating the pokemon's current HP in the party data structure

        self.A = [wCurItem]
        # Compare A with FULL_RESTORE
        # Jump to nz, .updateInBattleData
        self.BC = wPartyMon1Status - (wPartyMon1MaxHP + 1)
        self.HL = (self.HL + BC) & 0xFF
        self.A = 0
        # 	ld [hl], a ; remove the status ailment in the party data

        # .updateInBattleData

        self.H = self.D
        self.L = self.E
        # Stack operation: pop de
        self.A = [wPlayerMonNumber]
        # Compare A with d  #  is pokemon the item was used on active in battle?
        # Jump to nz, .calculateHPBarCoords
        # ; copy party HP to in-battle HP

        self.A = [hli]
        # 	ld [wBattleMonHP], a

        self.A = [hld]
        # 	ld [wBattleMonHP + 1], a

        self.A = [wCurItem]
        # Compare A with FULL_RESTORE
        # Jump to nz, .calculateHPBarCoords
        self.A = 0
        # 	ld [wBattleMonStatus], a ; remove the status ailment in the in-battle pokemon data

        # .calculateHPBarCoords

        # 	hlcoord 4, -1

        self.BC = 0x2 * SCREEN_WIDT
        self.D = (self.D + 1) & 0xFF
        # .calculateHPBarCoordsLoop

        self.HL = (self.HL + BC) & 0xFF
        self.D = (self.D - 1) & 0xFF
        # Jump to nz, .calculateHPBarCoordsLoop
        # Jump to .doneHealing
        # .healingItemNoEffect

        # self.ItemUseNoEffect()
        # Jump to .done
        # .doneHealing

        self.A = [wPseudoItemID]
        self.A = self.A & self.A  #  using Softboiled?
        # Jump to nz, .skipRemovingItem  #  no item to remove if using Softboiled
        # Stack operation: push hl
        # self.RemoveUsedItem()
        # Stack operation: pop hl
        # .skipRemovingItem

        self.A = [wCurItem]
        # Compare A with FULL_RESTORE
        # Jump to c, .playStatusAilmentCuringSound
        # Compare A with FULL_HEAL
        # Jump to z, .playStatusAilmentCuringSound
        self.A = SFX_HEAL_HP
        # self.PlaySoundWaitForCurrent()
        # 	ldh a, [hUILayoutFlags]

        # 	set BIT_PARTY_MENU_HP_BAR, a

        # 	ldh [hUILayoutFlags], a

        self.A = 0x02
        # 	ld [wHPBarType], a

        # 	predef UpdateHPBar2 ; animate the HP bar lengthening

        # 	ldh a, [hUILayoutFlags]

        # 	res BIT_PARTY_MENU_HP_BAR, a

        # 	ldh [hUILayoutFlags], a

        self.A = REVIVE_MSG
        # 	ld [wPartyMenuTypeOrMessageID], a

        self.A = [wCurItem]
        # Compare A with REVIVE
        # Jump to z, .showHealingItemMessage
        # Compare A with MAX_REVIVE
        # Jump to z, .showHealingItemMessage
        self.A = POTION_MSG
        # 	ld [wPartyMenuTypeOrMessageID], a

        # Jump to .showHealingItemMessage
        # .playStatusAilmentCuringSound

        self.A = SFX_HEAL_AILMENT
        # self.PlaySoundWaitForCurrent()
        # .showHealingItemMessage

        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # self.ClearScreen()
        self.A = (self.A - 1) & 0xFF
        # 	ld [wUpdateSpritesEnabled], a

        # self.RedrawPartyMenu()  #  redraws the party menu and displays the message
        self.A = 1
        # 	ldh [hAutoBGTransferEnabled], a

        self.C = 50
        # self.DelayFrames()
        # self.WaitForTextScrollButtonPress()
        # Jump to .done
        # .canceledItemUse

        self.A = 0
        # 	ld [wActionResultOrTookBattleTurn], a ; item use failed

        # Stack operation: pop af
        # Stack operation: pop af
        # .done

        self.A = [wPseudoItemID]
        self.A = self.A & self.A  #  using Softboiled?
        # 	ret nz ; if so, return

        # self.GBPalWhiteOut()
        # self.z, RunDefaultPaletteCommand()
        self.A = [wIsInBattle]
        self.A = self.A & self.A
        # 	ret nz

        # Jump to ReloadMapData
        # .useVitamin

        # Stack operation: push hl
        self.A = [hl]
        # 	ld [wCurSpecies], a

        # 	ld [wPokedexNum], a

        self.BC = wPartyMon1Level - wPartyMon1
        self.HL = (self.HL + BC) & 0xFF  #  hl now points to level
        self.A = [hl]  #  a = level
        # 	ld [wCurEnemyLevel], a ; store level

        # self.GetMonHeader()
        # Stack operation: push de
        self.A = self.D
        self.HL = wPartyMonNicks
        # self.GetPartyMonName()
        # Stack operation: pop de
        # Stack operation: pop hl
        self.A = [wCurItem]
        # Compare A with RARE_CANDY
        # Jump to z, .useRareCandy
        # Stack operation: push hl
        self.A = (self.A - HP_UP) & 0xFF
        # 	add a

        self.BC = wPartyMon1HPExp - wPartyMon1
        self.HL = (self.HL + BC) & 0xFF
        # 	add l

        self.L = self.A
        # Jump to nc, .noCarry2
        self.H = (self.H + 1) & 0xFF
        # .noCarry2

        self.A = 10
        self.B = self.A
        self.A = [hl]  #  a = MSB of stat experience of the appropriate stat
        # Compare A with 100  #  is there already at least 25600 (256 * 100) stat experience?
        # Jump to nc, .vitaminNoEffect  #  if so, vitamins can't add any more
        # 	add b ; add 2560 (256 * 10) stat experience

        # Jump to nc, .noCarry3  #  a carry should be impossible here, so this will always jump
        self.A = 255
        # .noCarry3

        # 	ld [hl], a

        # Stack operation: pop hl
        # self..recalculateStats()
        self.HL = VitaminStats
        self.A = [wCurItem]
        self.A = (self.A - HP_UP - 1) & 0xFF
        self.C = self.A
        # .statNameLoop ; loop to get the address of the name of the stat the vitamin increases

        self.C = (self.C - 1) & 0xFF
        # Jump to z, .gotStatName
        # .statNameInnerLoop

        self.A = [hli]
        self.B = self.A
        self.A = 0x50
        # Compare A with b
        # Jump to nz, .statNameInnerLoop
        # Jump to .statNameLoop
        # .gotStatName

        self.DE = wStringBuffer
        self.BC = 10
        # self.CopyData()  #  copy the stat's name to wStringBuffer
        self.A = SFX_HEAL_AILMENT
        # self.PlaySound()
        self.HL = VitaminStatRoseText
        # self.PrintText()
        # Jump to RemoveUsedItem
        # .vitaminNoEffect

        # Stack operation: pop hl
        self.HL = VitaminNoEffectText
        # self.PrintText()
        # Jump to GBPalWhiteOut
        # .recalculateStats

        self.BC = wPartyMon1Stats - wPartyMon1
        self.HL = (self.HL + BC) & 0xFF
        self.D = self.H
        self.E = self.L  #  de now points to stats
        self.BC = (wPartyMon1Exp + 2) - wPartyMon1Stats
        self.HL = (self.HL + BC) & 0xFF  #  hl now points to LSB of experience
        self.B = 1
        # Jump to CalcStats  #  recalculate stats
        # .useRareCandy

        # Stack operation: push hl
        self.BC = wPartyMon1Level - wPartyMon1
        self.HL = (self.HL + BC) & 0xFF  #  hl now points to level
        self.A = [hl]  #  a = level
        # Compare A with MAX_LEVEL
        # Jump to z, .vitaminNoEffect  #  can't raise level above 100
        self.A = (self.A + 1) & 0xFF
        # 	ld [hl], a ; store incremented level

        # 	ld [wCurEnemyLevel], a

        # Stack operation: push hl
        # Stack operation: push de
        self.D = self.A
        # 	callfar CalcExperience ; calculate experience for next level and store it at hExperience

        # Stack operation: pop de
        # Stack operation: pop hl
        self.BC = wPartyMon1Exp - wPartyMon1Level
        self.HL = (self.HL + BC) & 0xFF  #  hl now points to MSB of experience
        # ; update experience to minimum for new level

        # 	ldh a, [hExperience]

        # 	ld [hli], a

        # 	ldh a, [hExperience + 1]

        # 	ld [hli], a

        # 	ldh a, [hExperience + 2]

        # 	ld [hl], a

        # Stack operation: pop hl
        self.A = [wWhichPokemon]
        # Stack operation: push af
        self.A = [wCurItem]
        # Stack operation: push af
        # Stack operation: push de
        # Stack operation: push hl
        self.BC = wPartyMon1MaxHP - wPartyMon1
        self.HL = (self.HL + BC) & 0xFF  #  hl now points to MSB of max HP
        self.A = [hli]
        self.B = self.A
        self.C = [hl]
        # Stack operation: pop hl
        # Stack operation: push bc
        # Stack operation: push hl
        # self..recalculateStats()
        # Stack operation: pop hl
        self.BC = (wPartyMon1MaxHP + 1) - wPartyMon1
        self.HL = (self.HL + BC) & 0xFF  #  hl now points to LSB of max HP
        # Stack operation: pop bc
        self.A = [hld]
        self.A = (self.A - self.C) & 0xFF
        self.C = self.A
        self.A = [hl]
        # 	sbc b

        self.B = self.A  #  bc = the amount of max HP gained from leveling up
        # ; add the amount gained to the current HP

        self.DE = (wPartyMon1HP + 1) - wPartyMon1MaxHP
        self.HL = (self.HL + DE) & 0xFF  #  hl now points to LSB of current HP
        self.A = [hl]
        # 	add c

        # 	ld [hld], a

        self.A = [hl]
        # 	adc b

        # 	ld [hl], a

        self.A = RARE_CANDY_MSG
        # 	ld [wPartyMenuTypeOrMessageID], a

        # self.RedrawPartyMenu()
        # Stack operation: pop de
        self.A = self.D
        # 	ld [wWhichPokemon], a

        self.A = self.E
        # 	ld [wPokedexNum], a

        self.A = 0  #  PLAYER_PARTY_DATA
        # 	ld [wMonDataLocation], a

        # self.LoadMonData()
        self.D = 0x01
        # 	callfar PrintStatsBox ; display new stats text box

        # self.WaitForTextScrollButtonPress()  #  wait for button press
        self.A = 0  #  PLAYER_PARTY_DATA
        # 	ld [wMonDataLocation], a

        # 	predef LearnMoveFromLevelUp ; learn level up move, if any

        self.A = 0
        # 	ld [wForceEvolution], a

        # 	callfar TryEvolvingMon ; evolve pokemon, if appropriate

        self.A = 0x01
        # 	ld [wUpdateSpritesEnabled], a

        # Stack operation: pop af
        # 	ld [wCurItem], a

        # Stack operation: pop af
        # 	ld [wWhichPokemon], a

        # Jump to RemoveUsedItem
        # 

        # LABEL: VitaminStatRoseText
        # 	text_far _VitaminStatRoseText

        # 	text_end

        # 

        # LABEL: VitaminNoEffectText
        # 	text_far _VitaminNoEffectText

        # 	text_end

        # 

        # INCLUDE "data/battle/stat_names.asm"

        # 

        # ; for BOULDERBADGE when used from the

        # ; ITEM window, which corresponds to

        # ; SAFARI_BAIT during Safari Game encounters

        # LABEL: ItemUseBait
        self.HL = ThrewBaitText
        # self.PrintText()
        self.HL = wEnemyMonActualCatchRate  #  catch rate
        # 	srl [hl] ; halve catch rate

        self.A = BAIT_ANIM
        self.HL = wSafariBaitFactor  #  bait factor
        self.DE = wSafariEscapeFactor  #  escape factor
        # Jump to BaitRockCommon
        # 

        # ; for CASCADEBADGE when used from the

        # ; ITEM window, which corresponds to

        # ; SAFARI_ROCK during Safari Game encounters

        # LABEL: ItemUseRock
        self.HL = ThrewRockText
        # self.PrintText()
        self.HL = wEnemyMonActualCatchRate  #  catch rate
        self.A = [hl]
        # 	add a ; double catch rate

        # Jump to nc, .noCarry
        self.A = 0xff
        # .noCarry

        # 	ld [hl], a

        self.A = ROCK_ANIM
        self.HL = wSafariEscapeFactor  #  escape factor
        self.DE = wSafariBaitFactor  #  bait factor
        # 

        # LABEL: BaitRockCommon
        # 	ld [wAnimationID], a

        self.A = 0
        # 	ld [wAnimationType], a

        # 	ldh [hWhoseTurn], a

        # 	ld [de], a ; zero escape factor (for bait), zero bait factor (for rock)

        # .randomLoop ; loop until a random number less than 5 is generated

        # self.Random()
        self.A = self.A & 7
        # Compare A with 5
        # Jump to nc, .randomLoop
        self.A = (self.A + 1) & 0xFF  #  increment the random number, giving a range from 1 to 5 inclusive
        self.B = self.A
        self.A = [hl]
        # 	add b ; increase bait factor (for bait), increase escape factor (for rock)

        # Jump to nc, .noCarry
        self.A = 0xff
        # .noCarry

        # 	ld [hl], a

        # 	predef MoveAnimation ; do animation

        self.C = 70
        # Jump to DelayFrames
        # 

        # LABEL: ThrewBaitText
        # 	text_far _ThrewBaitText

        # 	text_end

        # 

        # LABEL: ThrewRockText
        # 	text_far _ThrewRockText

        # 	text_end

        # 

        # ; indirectly used by DIG in StartMenu_Pokemon.dig

        # LABEL: ItemUseEscapeRope
        self.A = [wIsInBattle]
        self.A = self.A & self.A
        # Jump to nz, .notUsable
        self.A = [wCurMap]
        # Compare A with AGATHAS_ROOM
        # Jump to z, .notUsable
        self.A = [wCurMapTileset]
        self.B = self.A
        self.HL = EscapeRopeTilesets
        # .loop

        self.A = [hli]
        # Compare A with $ff
        # Jump to z, .notUsable
        # Compare A with b
        # Jump to nz, .loop
        self.HL = wStatusFlags6
        # 	set BIT_FLY_WARP, [hl]

        # 	set BIT_ESCAPE_WARP, [hl]

        self.HL = wStatusFlags4
        # 	res BIT_NO_BATTLES, [hl]

        # 	ResetEvent EVENT_IN_SAFARI_ZONE

        self.A = 0
        # 	ld [wNumSafariBalls], a

        # 	ld [wSafariZoneGateCurScript], a ; SCRIPT_SAFARIZONEGATE_DEFAULT

        self.A = (self.A + 1) & 0xFF
        # 	ld [wEscapedFromBattle], a

        # 	ld [wActionResultOrTookBattleTurn], a ; item used

        self.A = [wPseudoItemID]
        self.A = self.A & self.A  #  using Dig?
        # 	ret nz ; if so, return

        # self.ItemUseReloadOverworldData()
        self.C = 30
        # self.DelayFrames()
        # Jump to RemoveUsedItem
        # .notUsable

        # Jump to ItemUseNotTime
        # 

        # INCLUDE "data/tilesets/escape_rope_tilesets.asm"

        # 

        # LABEL: ItemUseRepel
        self.B = 100
        # 

        # LABEL: ItemUseRepelCommon
        self.A = [wIsInBattle]
        self.A = self.A & self.A
        # Jump to nz, ItemUseNotTime
        self.A = self.B
        # 	ld [wRepelRemainingSteps], a

        # Jump to PrintItemUseTextAndRemoveItem
        # 

        # ; handles X Accuracy item

        # LABEL: ItemUseXAccuracy
        self.A = [wIsInBattle]
        self.A = self.A & self.A
        # Jump to z, ItemUseNotTime
        self.HL = wPlayerBattleStatus2
        # 	set USING_X_ACCURACY, [hl] ; X Accuracy bit

        # Jump to PrintItemUseTextAndRemoveItem
        # 

        # ; This function is bugged and never works. It always jumps to ItemUseNotTime.

        # ; The Card Key is handled in a different way.

        # LABEL: ItemUseCardKey
        self.A = 0
        # 	ld [wUnusedCardKeyGateID], a

        # self.GetTileAndCoordsInFrontOfPlayer()
        self.A = [GetTileAndCoordsInFrontOfPlayer]
        # Compare A with $18
        # Jump to nz, .next0
        self.HL = CardKeyTable1
        # Jump to .next1
        # .next0

        # Compare A with $24
        # Jump to nz, .next2
        self.HL = CardKeyTable2
        # Jump to .next1
        # .next2

        # Compare A with $5e
        # Jump to nz, ItemUseNotTime
        self.HL = CardKeyTable3
        # .next1

        self.A = [wCurMap]
        self.B = self.A
        # .loop

        self.A = [hli]
        # Compare A with -1
        # Jump to z, ItemUseNotTime
        # Compare A with b
        # Jump to nz, .nextEntry1
        self.A = [hli]
        # Compare A with d
        # Jump to nz, .nextEntry2
        self.A = [hli]
        # Compare A with e
        # Jump to nz, .nextEntry3
        self.A = [hl]
        # 	ld [wUnusedCardKeyGateID], a

        # Jump to .done
        # .nextEntry1

        self.HL = (self.HL + 1) & 0xFF
        # .nextEntry2

        self.HL = (self.HL + 1) & 0xFF
        # .nextEntry3

        self.HL = (self.HL + 1) & 0xFF
        # Jump to .loop
        # .done

        self.HL = ItemUseText00
        # self.PrintText()
        self.HL = wStatusFlags1
        # 	set BIT_UNUSED_CARD_KEY, [hl] ; never checked

        return
        # 

        # INCLUDE "data/events/card_key_coords.asm"

        # 

        # LABEL: ItemUsePokeDoll
        self.A = [wIsInBattle]
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, ItemUseNotTime
        self.A = 0x01
        # 	ld [wEscapedFromBattle], a

        # Jump to PrintItemUseTextAndRemoveItem
        # 

        # LABEL: ItemUseGuardSpec
        self.A = [wIsInBattle]
        self.A = self.A & self.A
        # Jump to z, ItemUseNotTime
        self.HL = wPlayerBattleStatus2
        # 	set PROTECTED_BY_MIST, [hl] ; Mist bit

        # Jump to PrintItemUseTextAndRemoveItem
        # 

        # LABEL: ItemUseSuperRepel
        self.B = 200
        # Jump to ItemUseRepelCommon
        # 

        # LABEL: ItemUseMaxRepel
        self.B = 250
        # Jump to ItemUseRepelCommon
        # 

        # LABEL: ItemUseDireHit
        self.A = [wIsInBattle]
        self.A = self.A & self.A
        # Jump to z, ItemUseNotTime
        self.HL = wPlayerBattleStatus2
        # 	set GETTING_PUMPED, [hl] ; Focus Energy bit

        # Jump to PrintItemUseTextAndRemoveItem
        # 

        # LABEL: ItemUseXStat
        self.A = [wIsInBattle]
        self.A = self.A & self.A
        # Jump to nz, .inBattle
        # self.ItemUseNotTime()
        self.A = 2
        # 	ld [wActionResultOrTookBattleTurn], a ; item not used

        return
        # .inBattle

        self.HL = wPlayerMoveNum
        self.A = [hli]
        # Stack operation: push af  #  save [wPlayerMoveNum]
        self.A = [hl]
        # Stack operation: push af  #  save [wPlayerMoveEffect]
        # Stack operation: push hl
        self.A = [wCurItem]
        self.A = (self.A - X_ATTACK - ATTACK_UP1_EFFECT) & 0xFF
        # 	ld [hl], a ; store player move effect

        # self.PrintItemUseTextAndRemoveItem()
        self.A = XSTATITEM_ANIM  #  X stat item animation ID
        # 	ld [wPlayerMoveNum], a

        # self.LoadScreenTilesFromBuffer1()  #  restore saved screen
        # self.Delay3()
        self.A = 0
        # 	ldh [hWhoseTurn], a ; set turn to player's turn

        # 	farcall StatModifierUpEffect ; do stat increase move

        # Stack operation: pop hl
        # Stack operation: pop af
        # 	ld [hld], a ; restore [wPlayerMoveEffect]

        # Stack operation: pop af
        # 	ld [hl], a ; restore [wPlayerMoveNum]

        return
        # 

        # LABEL: ItemUsePokeFlute
        self.A = [wIsInBattle]
        self.A = self.A & self.A
        # Jump to nz, .inBattle
        # ; if not in battle

        # self.ItemUseReloadOverworldData()
        self.A = [wCurMap]
        # Compare A with ROUTE_12
        # Jump to nz, .notRoute12
        # 	CheckEvent EVENT_BEAT_ROUTE12_SNORLAX

        # Jump to nz, .noSnorlaxToWakeUp
        # ; if the player hasn't beaten Route 12 Snorlax

        self.HL = Route12SnorlaxFluteCoords
        # self.ArePlayerCoordsInArray()
        # Jump to nc, .noSnorlaxToWakeUp
        self.HL = PlayedFluteHadEffectText
        # self.PrintText()
        # 	SetEvent EVENT_FIGHT_ROUTE12_SNORLAX

        return
        # .notRoute12

        # Compare A with ROUTE_16
        # Jump to nz, .noSnorlaxToWakeUp
        # 	CheckEvent EVENT_BEAT_ROUTE16_SNORLAX

        # Jump to nz, .noSnorlaxToWakeUp
        # ; if the player hasn't beaten Route 16 Snorlax

        self.HL = Route16SnorlaxFluteCoords
        # self.ArePlayerCoordsInArray()
        # Jump to nc, .noSnorlaxToWakeUp
        self.HL = PlayedFluteHadEffectText
        # self.PrintText()
        # 	SetEvent EVENT_FIGHT_ROUTE16_SNORLAX

        return
        # .noSnorlaxToWakeUp

        self.HL = PlayedFluteNoEffectText
        # Jump to PrintText
        # .inBattle

        self.A = 0
        # 	ld [wWereAnyMonsAsleep], a

        self.B = ~SLP_MASK
        self.HL = wPartyMon1Status
        # self.WakeUpEntireParty()
        self.A = [wIsInBattle]
        self.A = (self.A - 1) & 0xFF  #  is it a trainer battle?
        # Jump to z, .skipWakingUpEnemyParty
        # ; if it's a trainer battle

        self.HL = wEnemyMon1Status
        # self.WakeUpEntireParty()
        # .skipWakingUpEnemyParty

        self.HL = wBattleMonStatus
        self.A = [hl]
        self.A = self.A & self.B  #  remove Sleep status
        # 	ld [hl], a

        self.HL = wEnemyMonStatus
        self.A = [hl]
        self.A = self.A & self.B  #  remove Sleep status
        # 	ld [hl], a

        # self.LoadScreenTilesFromBuffer2()  #  restore saved screen
        self.A = [wWereAnyMonsAsleep]
        self.A = self.A & self.A  #  were any pokemon asleep before playing the flute?
        self.HL = PlayedFluteNoEffectText
        # Jump to z, PrintText  #  if no pokemon were asleep
        # ; if some pokemon were asleep

        self.HL = PlayedFluteHadEffectText
        # self.PrintText()
        self.A = [wLowHealthAlarm]
        self.A = self.A & $80
        # Jump to nz, .skipMusic
        # self.WaitForSoundToFinish()  #  wait for sound to end
        # 	farcall Music_PokeFluteInBattle ; play in-battle pokeflute music

        # .musicWaitLoop ; wait for music to finish playing

        self.A = [wChannelSoundIDs + CHAN7]
        self.A = self.A & self.A  #  music off?
        # Jump to nz, .musicWaitLoop
        # .skipMusic

        self.HL = FluteWokeUpText
        # Jump to PrintText
        # 

        # ; wakes up all party pokemon

        # ; INPUT:

        # ; hl must point to status of first pokemon in party (player's or enemy's)

        # ; b must equal ~SLP

        # ; [wWereAnyMonsAsleep] should be initialized to 0

        # ; OUTPUT:

        # ; [wWereAnyMonsAsleep]: set to 1 if any pokemon were asleep

        # LABEL: WakeUpEntireParty
        self.DE = 44
        self.C = 6
        # .loop

        self.A = [hl]
        # Stack operation: push af
        self.A = self.A & SLP_MASK
        # Jump to z, .notAsleep
        self.A = 1
        # 	ld [wWereAnyMonsAsleep], a ; indicate that a pokemon had to be woken up

        # .notAsleep

        # Stack operation: pop af
        self.A = self.A & self.B  #  remove Sleep status
        # 	ld [hl], a

        self.HL = (self.HL + DE) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: Route12SnorlaxFluteCoords
        # 	dbmapcoord  9, 62 ; one space West of Snorlax

        # 	dbmapcoord 10, 61 ; one space North of Snorlax

        # 	dbmapcoord 10, 63 ; one space South of Snorlax

        # 	dbmapcoord 11, 62 ; one space East of Snorlax

        # 	db -1 ; end

        # 

        # LABEL: Route16SnorlaxFluteCoords
        # 	dbmapcoord 27, 10 ; one space East of Snorlax

        # 	dbmapcoord 25, 10 ; one space West of Snorlax

        # 	db -1 ; end

        # 

        # LABEL: PlayedFluteNoEffectText
        # 	text_far _PlayedFluteNoEffectText

        # 	text_end

        # 

        # LABEL: FluteWokeUpText
        # 	text_far _FluteWokeUpText

        # 	text_end

        # 

        # LABEL: PlayedFluteHadEffectText
        # 	text_far _PlayedFluteHadEffectText

        # 	text_promptbutton

        # 	text_asm

        self.A = [wIsInBattle]
        self.A = self.A & self.A
        # Jump to nz, .done
        # ; play out-of-battle pokeflute music

        self.A = SFX_STOP_ALL_MUSIC
        # self.PlaySound()
        self.A = SFX_POKEFLUTE
        self.C = BANK(SFX_Pokeflute)
        # self.PlayMusic()
        # .musicWaitLoop ; wait for music to finish playing

        self.A = [wChannelSoundIDs + CHAN3]
        # Compare A with SFX_POKEFLUTE
        # Jump to z, .musicWaitLoop
        # self.PlayDefaultMusic()  #  start playing normal music again
        # .done

        # Jump to TextScriptEnd  #  end text
        # 

        # LABEL: ItemUseCoinCase
        self.A = [wIsInBattle]
        self.A = self.A & self.A
        # Jump to nz, ItemUseNotTime
        self.HL = CoinCaseNumCoinsText
        # Jump to PrintText
        # 

        # LABEL: CoinCaseNumCoinsText
        # 	text_far _CoinCaseNumCoinsText

        # 	text_end

        # 

        # LABEL: ItemUseOldRod
        # self.FishingInit()
        # Jump to c, ItemUseNotTime
        # 	lb bc, 5, MAGIKARP

        self.A = 0x1  #  set bite
        # Jump to RodResponse
        # 

        # LABEL: ItemUseGoodRod
        # self.FishingInit()
        # Jump to c, ItemUseNotTime
        # .RandomLoop

        # self.Random()
        # 	srl a

        # Jump to c, .SetBite
        self.A = self.A & %11
        # Compare A with 2
        # Jump to nc, .RandomLoop
        # 	; choose which monster appears

        self.HL = GoodRodMons
        # 	add a

        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.B = [hl]
        self.HL = (self.HL + 1) & 0xFF
        self.C = [hl]
        self.A = self.A & self.A
        # .SetBite

        self.A = 0
        # 	rla

        # 	xor 1

        # Jump to RodResponse
        # 

        # INCLUDE "data/wild/good_rod.asm"

        # 

        # LABEL: ItemUseSuperRod
        # self.FishingInit()
        # Jump to c, ItemUseNotTime
        # self.ReadSuperRodData()
        self.A = self.E
        # LABEL: RodResponse
        # 	ld [wRodResponse], a

        # 

        self.A = (self.A - 1) & 0xFF  #  is there a bite?
        # Jump to nz, .next
        # 	; if yes, store level and species data

        self.A = 1
        # 	ld [wMoveMissed], a

        self.A = self.B  #  level
        # 	ld [wCurEnemyLevel], a

        self.A = self.C  #  species
        # 	ld [wCurOpponent], a

        # 

        # .next

        self.HL = wWalkBikeSurfState
        self.A = [hl]  #  store the value in a
        # Stack operation: push af
        # Stack operation: push hl
        # 	ld [hl], 0

        # 	farcall FishingAnim

        # Stack operation: pop hl
        # Stack operation: pop af
        # 	ld [hl], a

        return
        # 

        # ; checks if fishing is possible and if so, runs initialization code common to all rods

        # ; unsets carry if fishing is possible, sets carry if not

        # LABEL: FishingInit
        self.A = [wIsInBattle]
        self.A = self.A & self.A
        # Jump to z, .notInBattle
        # 	scf ; can't fish during battle

        return
        # .notInBattle

        # self.IsNextTileShoreOrWater()
        # 	ret c

        self.A = [wWalkBikeSurfState]
        # Compare A with 2  #  Surfing?
        # Jump to z, .surfing
        # self.ItemUseReloadOverworldData()
        self.HL = ItemUseText00
        # self.PrintText()
        self.A = SFX_HEAL_AILMENT
        # self.PlaySound()
        self.C = 80
        # self.DelayFrames()
        self.A = self.A & self.A
        return
        # .surfing

        # 	scf ; can't fish when surfing

        return
        # 

        # LABEL: ItemUseOaksParcel
        # Jump to ItemUseNotYoursToUse
        # 

        # LABEL: ItemUseItemfinder
        self.A = [wIsInBattle]
        self.A = self.A & self.A
        # Jump to nz, ItemUseNotTime
        # self.ItemUseReloadOverworldData()
        # 	farcall HiddenItemNear ; check for hidden items

        self.HL = ItemfinderFoundNothingText
        # Jump to nc, .printText  #  if no hidden items
        self.C = 4
        # .loop

        self.A = SFX_HEALING_MACHINE
        # self.PlaySoundWaitForCurrent()
        self.A = SFX_PURCHASE
        # self.PlaySoundWaitForCurrent()
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        self.HL = ItemfinderFoundItemText
        # .printText

        # Jump to PrintText
        # 

        # LABEL: ItemfinderFoundItemText
        # 	text_far _ItemfinderFoundItemText

        # 	text_end

        # 

        # LABEL: ItemfinderFoundNothingText
        # 	text_far _ItemfinderFoundNothingText

        # 	text_end

        # 

        # LABEL: ItemUsePPUp
        self.A = [wIsInBattle]
        self.A = self.A & self.A
        # Jump to nz, ItemUseNotTime
        # 

        # LABEL: ItemUsePPRestore
        self.A = [wWhichPokemon]
        # Stack operation: push af
        self.A = [wCurItem]
        # 	ld [wPPRestoreItem], a

        # .chooseMon

        self.A = 0
        # 	ld [wUpdateSpritesEnabled], a

        self.A = USE_ITEM_PARTY_MENU
        # 	ld [wPartyMenuTypeOrMessageID], a

        # self.DisplayPartyMenu()
        # Jump to nc, .chooseMove
        # Jump to .itemNotUsed
        # .chooseMove

        self.A = [wPPRestoreItem]
        # Compare A with ELIXER
        # Jump to nc, .useElixir  #  if Elixir or Max Elixir
        self.A = 0x02
        # 	ld [wMoveMenuType], a

        self.HL = RaisePPWhichTechniqueText
        self.A = [wPPRestoreItem]
        # Compare A with ETHER  #  is it a PP Up?
        # Jump to c, .printWhichTechniqueMessage  #  if so, print the raise PP message
        self.HL = RestorePPWhichTechniqueText  #  otherwise, print the restore PP message
        # .printWhichTechniqueMessage

        # self.PrintText()
        self.A = 0
        # 	ld [wPlayerMoveListIndex], a

        # 	callfar MoveSelectionMenu ; move selection menu

        self.A = 0
        # 	ld [wPlayerMoveListIndex], a

        # Jump to nz, .chooseMon
        self.HL = wPartyMon1Moves
        self.BC = wPartyMon2 - wPartyMon1
        # self.GetSelectedMoveOffset()
        # Stack operation: push hl
        self.A = [hl]
        # 	ld [wNamedObjectIndex], a

        # self.GetMoveName()
        # self.CopyToStringBuffer()
        # Stack operation: pop hl
        self.A = [wPPRestoreItem]
        # Compare A with ETHER
        # Jump to nc, .useEther  #  if Ether or Max Ether
        # .usePPUp

        self.BC = wPartyMon1PP - wPartyMon1Moves
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]  #  move PP
        # Compare A with 3 << 6  #  have 3 PP Ups already been used?
        # Jump to c, .PPNotMaxedOut
        self.HL = PPMaxedOutText
        # self.PrintText()
        # Jump to .chooseMove
        # .PPNotMaxedOut

        self.A = [hl]
        # 	add 1 << 6 ; increase PP Up count by 1

        # 	ld [hl], a

        self.A = 1  #  1 PP Up used
        # 	ld [wUsingPPUp], a

        # self.RestoreBonusPP()  #  add the bonus PP to current PP
        self.HL = PPIncreasedText
        # self.PrintText()
        # .done

        # Stack operation: pop af
        # 	ld [wWhichPokemon], a

        # self.GBPalWhiteOut()
        # self.RunDefaultPaletteCommand()
        # Jump to RemoveUsedItem
        # .afterRestoringPP ; after using a (Max) Ether/Elixir

        self.A = [wWhichPokemon]
        self.B = self.A
        self.A = [wPlayerMonNumber]
        # Compare A with b  #  is the pokemon whose PP was restored active in battle?
        # Jump to nz, .skipUpdatingInBattleData
        self.HL = wPartyMon1PP
        self.BC = wPartyMon2 - wPartyMon1
        # self.AddNTimes()
        self.DE = wBattleMonPP
        self.BC = 4
        # self.CopyData()  #  copy party data to in-battle data
        # .skipUpdatingInBattleData

        self.A = SFX_HEAL_AILMENT
        # self.PlaySound()
        self.HL = PPRestoredText
        # self.PrintText()
        # Jump to .done
        # .useEther

        # self..restorePP()
        # Jump to nz, .afterRestoringPP
        # Jump to .noEffect
        # ; unsets zero flag if PP was restored, sets zero flag if not

        # ; however, this is bugged for Max Ethers and Max Elixirs (see below)

        # .restorePP

        self.A = 0  #  PLAYER_PARTY_DATA
        # 	ld [wMonDataLocation], a

        # self.GetMaxPP()
        self.HL = wPartyMon1Moves
        self.BC = wPartyMon2 - wPartyMon1
        # self.GetSelectedMoveOffset()
        self.BC = wPartyMon1PP - wPartyMon1Moves
        self.HL = (self.HL + BC) & 0xFF  #  hl now points to move's PP
        self.A = [wMaxPP]
        self.B = self.A
        self.A = [wPPRestoreItem]
        # Compare A with MAX_ETHER
        # Jump to z, .fullyRestorePP
        self.A = [hl]  #  move PP
        self.A = self.A & PP_MASK
        # Compare A with b  #  does current PP equal max PP?
        # 	ret z ; if so, return

        # 	add 10 ; increase current PP by 10

        # ; b holds the max PP amount and b will hold the new PP amount.

        # ; So, if the new amount meets or exceeds the max amount,

        # ; cap the amount to the max amount by leaving b unchanged.

        # ; Otherwise, store the new amount in b.

        # Compare A with b  #  does the new amount meet or exceed the maximum?
        # Jump to nc, .storeNewAmount
        self.B = self.A
        # .storeNewAmount

        self.A = [hl]  #  move PP
        self.A = self.A & PP_UP_MASK
        # 	add b

        # 	ld [hl], a

        return
        # .fullyRestorePP

        self.A = [hl]  #  move PP
        # ; Bug: This code doesn't mask out the upper two bits, which are used to count

        # ; how many PP Ups have been used on the move.

        # ; So, Max Ethers and Max Elixirs will not be detected as having no effect on

        # ; a move with full PP if the move has had any PP Ups used on it.

        # Compare A with b  #  does current PP equal max PP?
        # 	ret z

        # Jump to .storeNewAmount
        # .useElixir

        # ; decrement the item ID so that ELIXER becomes ETHER and MAX_ELIXER becomes MAX_ETHER

        self.HL = wPPRestoreItem
        # 	dec [hl]

        # 	dec [hl]

        self.A = 0
        self.HL = wCurrentMenuItem
        # 	ld [hli], a

        # 	ld [hl], a ; zero the counter for number of moves that had their PP restored

        self.B = 4
        # ; loop through each move and restore PP

        # .elixirLoop

        # Stack operation: push bc
        self.HL = wPartyMon1Moves
        self.BC = wPartyMon2 - wPartyMon1
        # self.GetSelectedMoveOffset()
        self.A = [hl]
        self.A = self.A & self.A  #  does the current slot have a move?
        # Jump to z, .nextMove
        # self..restorePP()
        # Jump to z, .nextMove
        # ; if some PP was restored

        self.HL = wTileBehindCursor  #  counter for number of moves that had their PP restored
        # 	inc [hl]

        # .nextMove

        self.HL = wCurrentMenuItem
        # 	inc [hl]

        # Stack operation: pop bc
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .elixirLoop
        self.A = [wTileBehindCursor]
        self.A = self.A & self.A  #  did any moves have their PP restored?
        # Jump to nz, .afterRestoringPP
        # .noEffect

        # self.ItemUseNoEffect()
        # .itemNotUsed

        # self.GBPalWhiteOut()
        # self.RunDefaultPaletteCommand()
        # Stack operation: pop af
        self.A = 0
        # 	ld [wActionResultOrTookBattleTurn], a ; item use failed

        return
        # 

        # LABEL: RaisePPWhichTechniqueText
        # 	text_far _RaisePPWhichTechniqueText

        # 	text_end

        # 

        # LABEL: RestorePPWhichTechniqueText
        # 	text_far _RestorePPWhichTechniqueText

        # 	text_end

        # 

        # LABEL: PPMaxedOutText
        # 	text_far _PPMaxedOutText

        # 	text_end

        # 

        # LABEL: PPIncreasedText
        # 	text_far _PPIncreasedText

        # 	text_end

        # 

        # LABEL: PPRestoredText
        # 	text_far _PPRestoredText

        # 	text_end

        # 

        # ; for items that can't be used from the Item menu

        # LABEL: UnusableItem
        # Jump to ItemUseNotTime
        # 

        # LABEL: ItemUseTMHM
        self.A = [wIsInBattle]
        self.A = self.A & self.A
        # Jump to nz, ItemUseNotTime
        self.A = [wCurItem]
        self.A = (self.A - TM01) & 0xFF  #  underflows below 0 for HM items (before TM items)
        # Stack operation: push af
        # Jump to nc, .skipAdding
        # 	add NUM_TMS + NUM_HMS ; adjust HM IDs to come after TM IDs

        # .skipAdding

        self.A = (self.A + 1) & 0xFF
        # 	ld [wTempTMHM], a

        # 	predef TMToMove ; get move ID from TM/HM ID

        self.A = [wTempTMHM]
        # 	ld [wMoveNum], a

        # self.GetMoveName()
        # self.CopyToStringBuffer()
        # Stack operation: pop af
        self.HL = BootedUpTMText
        # Jump to nc, .printBootedUpMachineText
        self.HL = BootedUpHMText
        # .printBootedUpMachineText

        # self.PrintText()
        self.HL = TeachMachineMoveText
        # self.PrintText()
        # 	hlcoord 14, 7

        # 	lb bc, 8, 15

        self.A = TWO_OPTION_MENU
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()  #  yes/no menu
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to z, .useMachine
        self.A = 2
        # 	ld [wActionResultOrTookBattleTurn], a ; item not used

        return
        # .useMachine

        self.A = [wWhichPokemon]
        # Stack operation: push af
        self.A = [wCurItem]
        # Stack operation: push af
        # .chooseMon

        self.HL = wStringBuffer
        self.DE = wTempMoveNameBuffer
        self.BC = ITEM_NAME_LENGTH + 1
        # self.CopyData()  #  save the move name because DisplayPartyMenu will overwrite it
        self.A = 0xff
        # 	ld [wUpdateSpritesEnabled], a

        self.A = TMHM_PARTY_MENU
        # 	ld [wPartyMenuTypeOrMessageID], a

        # self.DisplayPartyMenu()
        # Stack operation: push af
        self.HL = wTempMoveNameBuffer
        self.DE = wStringBuffer
        self.BC = ITEM_NAME_LENGTH + 1
        # self.CopyData()
        # Stack operation: pop af
        # Jump to nc, .checkIfAbleToLearnMove
        # ; if the player canceled teaching the move

        # Stack operation: pop af
        # Stack operation: pop af
        # self.GBPalWhiteOutWithDelay3()
        # self.ClearSprites()
        # self.RunDefaultPaletteCommand()
        # Jump to LoadScreenTilesFromBuffer1  #  restore saved screen
        # .checkIfAbleToLearnMove

        # 	predef CanLearnTM ; check if the pokemon can learn the move

        # Stack operation: push bc
        self.A = [wWhichPokemon]
        self.HL = wPartyMonNicks
        # self.GetPartyMonName()
        # Stack operation: pop bc
        self.A = self.C
        self.A = self.A & self.A  #  can the pokemon learn the move?
        # Jump to nz, .checkIfAlreadyLearnedMove
        # ; if the pokemon can't learn the move

        self.A = SFX_DENIED
        # self.PlaySoundWaitForCurrent()
        self.HL = MonCannotLearnMachineMoveText
        # self.PrintText()
        # Jump to .chooseMon
        # .checkIfAlreadyLearnedMove

        # 	callfar CheckIfMoveIsKnown ; check if the pokemon already knows the move

        # Jump to c, .chooseMon
        # 	predef LearnMove ; teach move

        # Stack operation: pop af
        # 	ld [wCurItem], a

        # Stack operation: pop af
        # 	ld [wWhichPokemon], a

        self.A = self.B
        self.A = self.A & self.A
        # 	ret z

        self.A = [wCurItem]
        # self.IsItemHM()
        # 	ret c

        # Jump to RemoveUsedItem
        # 

        # LABEL: BootedUpTMText
        # 	text_far _BootedUpTMText

        # 	text_end

        # 

        # LABEL: BootedUpHMText
        # 	text_far _BootedUpHMText

        # 	text_end

        # 

        # LABEL: TeachMachineMoveText
        # 	text_far _TeachMachineMoveText

        # 	text_end

        # 

        # LABEL: MonCannotLearnMachineMoveText
        # 	text_far _MonCannotLearnMachineMoveText

        # 	text_end

        # 

        # LABEL: PrintItemUseTextAndRemoveItem
        self.HL = ItemUseText00
        # self.PrintText()
        self.A = SFX_HEAL_AILMENT
        # self.PlaySound()
        # self.WaitForTextScrollButtonPress()  #  wait for button press
        # 

        # LABEL: RemoveUsedItem
        self.HL = wNumBagItems
        self.A = 1  #  one item
        # 	ld [wItemQuantity], a

        # Jump to RemoveItemFromInventory
        # 

        # LABEL: ItemUseNoEffect
        self.HL = ItemUseNoEffectText
        # Jump to ItemUseFailed
        # 

        # LABEL: ItemUseNotTime
        self.HL = ItemUseNotTimeText
        # Jump to ItemUseFailed
        # 

        # LABEL: ItemUseNotYoursToUse
        self.HL = ItemUseNotYoursToUseText
        # Jump to ItemUseFailed
        # 

        # LABEL: ThrowBallAtTrainerMon
        # self.RunDefaultPaletteCommand()
        # self.LoadScreenTilesFromBuffer1()  #  restore saved screen
        # self.Delay3()
        self.A = TOSS_ANIM
        # 	ld [wAnimationID], a

        # 	predef MoveAnimation ; do animation

        self.HL = ThrowBallAtTrainerMonText1
        # self.PrintText()
        self.HL = ThrowBallAtTrainerMonText2
        # self.PrintText()
        # Jump to RemoveUsedItem
        # 

        # LABEL: NoCyclingAllowedHere
        self.HL = NoCyclingAllowedHereText
        # Jump to ItemUseFailed
        # 

        # LABEL: BoxFullCannotThrowBall
        self.HL = BoxFullCannotThrowBallText
        # Jump to ItemUseFailed
        # 

        # LABEL: SurfingAttemptFailed
        self.HL = NoSurfingHereText
        # 

        # LABEL: ItemUseFailed
        self.A = 0
        # 	ld [wActionResultOrTookBattleTurn], a ; item use failed

        # Jump to PrintText
        # 

        # LABEL: ItemUseNotTimeText
        # 	text_far _ItemUseNotTimeText

        # 	text_end

        # 

        # LABEL: ItemUseNotYoursToUseText
        # 	text_far _ItemUseNotYoursToUseText

        # 	text_end

        # 

        # LABEL: ItemUseNoEffectText
        # 	text_far _ItemUseNoEffectText

        # 	text_end

        # 

        # LABEL: ThrowBallAtTrainerMonText1
        # 	text_far _ThrowBallAtTrainerMonText1

        # 	text_end

        # 

        # LABEL: ThrowBallAtTrainerMonText2
        # 	text_far _ThrowBallAtTrainerMonText2

        # 	text_end

        # 

        # LABEL: NoCyclingAllowedHereText
        # 	text_far _NoCyclingAllowedHereText

        # 	text_end

        # 

        # LABEL: NoSurfingHereText
        # 	text_far _NoSurfingHereText

        # 	text_end

        # 

        # LABEL: BoxFullCannotThrowBallText
        # 	text_far _BoxFullCannotThrowBallText

        # 	text_end

        # 

        # LABEL: ItemUseText00
        # 	text_far _ItemUseText001

        # 	text_low

        # 	text_far _ItemUseText002

        # 	text_end

        # 

        # LABEL: GotOnBicycleText
        # 	text_far _GotOnBicycleText1

        # 	text_low

        # 	text_far _GotOnBicycleText2

        # 	text_end

        # 

        # LABEL: GotOffBicycleText
        # 	text_far _GotOffBicycleText1

        # 	text_low

        # 	text_far _GotOffBicycleText2

        # 	text_end

        # 

        # ; restores bonus PP (from PP Ups) when healing at a pokemon center

        # ; also, when a PP Up is used, it increases the current PP by one PP Up bonus

        # ; INPUT:

        # ; [wWhichPokemon] = index of pokemon in party

        # ; [wCurrentMenuItem] = index of move (when using a PP Up)

        # LABEL: RestoreBonusPP
        self.HL = wPartyMon1Moves
        self.BC = wPartyMon2 - wPartyMon1
        self.A = [wWhichPokemon]
        # self.AddNTimes()
        # Stack operation: push hl
        self.DE = wNormalMaxPPList - 1
        # 	predef LoadMovePPs ; loads the normal max PP of each of the pokemon's moves to wNormalMaxPPList

        # Stack operation: pop hl
        self.C = wPartyMon1PP - wPartyMon1Moves
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF  #  hl now points to move 1 PP
        self.DE = wNormalMaxPPList
        self.B = 0  #  initialize move counter to zero
        # ; loop through the pokemon's moves

        # .loop

        self.B = (self.B + 1) & 0xFF
        self.A = self.B
        # Compare A with 5  #  reached the end of the pokemon's moves?
        # 	ret z ; if so, return

        self.A = [wUsingPPUp]
        self.A = (self.A - 1) & 0xFF  #  using a PP Up?
        # Jump to nz, .skipMenuItemIDCheck
        # ; if using a PP Up, check if this is the move it's being used on

        self.A = [wCurrentMenuItem]
        self.A = (self.A + 1) & 0xFF
        # Compare A with b
        # Jump to nz, .nextMove
        # .skipMenuItemIDCheck

        self.A = [hl]
        self.A = self.A & PP_UP_MASK
        # self.nz, AddBonusPP()  #  if so, add bonus PP
        # .nextMove

        self.HL = (self.HL + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        # Jump to .loop
        # 

        # ; adds bonus PP from PP Ups to current PP

        # ; 1/5 of normal max PP (capped at 7) is added for each PP Up

        # ; INPUT:

        # ; [de] = normal max PP

        # ; [hl] = move PP

        # LABEL: AddBonusPP
        # Stack operation: push bc
        self.A = [de]  #  normal max PP of move
        # 	ldh [hDividend + 3], a

        self.A = 0
        # 	ldh [hDividend], a

        # 	ldh [hDividend + 1], a

        # 	ldh [hDividend + 2], a

        self.A = 5
        # 	ldh [hDivisor], a

        self.B = 4
        # self.Divide()
        self.A = [hl]  #  move PP
        self.B = self.A
        # 	swap a

        self.A = self.A & %00001111
        # 	srl a

        # 	srl a

        self.C = self.A  #  c = number of PP Ups used
        # .loop

        # 	ldh a, [hQuotient + 3]

        # Compare A with 8  #  is the amount greater than or equal to 8?
        # Jump to c, .addAmount
        self.A = 7  #  cap the amount at 7
        # .addAmount

        # 	add b

        self.B = self.A
        self.A = [wUsingPPUp]
        self.A = (self.A - 1) & 0xFF  #  is the player using a PP Up right now?
        # Jump to z, .done  #  if so, only add the bonus once
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        # .done

        # 	ld [hl], b

        # Stack operation: pop bc
        return
        # 

        # ; gets max PP of a pokemon's move (including PP from PP Ups)

        # ; INPUT:

        # ; [wWhichPokemon] = index of pokemon within party/box

        # ; [wMonDataLocation] = pokemon source

        # ; 00: player's party

        # ; 01: enemy's party

        # ; 02: current box

        # ; 03: daycare

        # ; 04: player's in-battle pokemon

        # ; [wCurrentMenuItem] = move index

        # ; OUTPUT:

        # ; [wMaxPP] = max PP

        # LABEL: GetMaxPP
        self.A = [wMonDataLocation]
        self.A = self.A & self.A
        self.HL = wPartyMon1Moves
        self.BC = wPartyMon2 - wPartyMon1
        # Jump to z, .sourceWithMultipleMon
        self.HL = wEnemyMon1Moves
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .sourceWithMultipleMon
        self.HL = wBoxMon1Moves
        self.BC = wBoxMon2 - wBoxMon1
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .sourceWithMultipleMon
        self.HL = wDayCareMonMoves
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .sourceWithOneMon
        self.HL = wBattleMonMoves  #  player's in-battle pokemon
        # .sourceWithOneMon

        # self.GetSelectedMoveOffset2()
        # Jump to .next
        # .sourceWithMultipleMon

        # self.GetSelectedMoveOffset()
        # .next

        self.A = [hl]
        self.A = (self.A - 1) & 0xFF
        # Stack operation: push hl
        self.HL = Moves
        self.BC = 0xMOVE_LENGT
        # self.AddNTimes()
        self.DE = wMoveData
        self.A = BANK(Moves)
        # self.FarCopyData()
        self.DE = wMoveData + MOVE_PP
        self.A = [de]
        self.B = self.A  #  b = normal max PP
        # Stack operation: pop hl
        # Stack operation: push bc
        self.BC = wPartyMon1PP - wPartyMon1Moves  #  PP offset if not player's in-battle pokemon data
        self.A = [wMonDataLocation]
        # Compare A with 4  #  player's in-battle pokemon?
        # Jump to nz, .addPPOffset
        self.BC = wBattleMonPP - wBattleMonMoves  #  PP offset if player's in-battle pokemon data
        # .addPPOffset

        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]  #  a = current PP
        self.A = self.A & PP_UP_MASK
        # Stack operation: pop bc
        self.A = self.A | self.B  #  place normal max PP in 6 lower bits of a
        # 	ASSERT wMoveData + MOVE_PP + 1 == wPPUpCountAndMaxPP

        self.H = self.D
        self.L = self.E
        self.HL = (self.HL + 1) & 0xFF  #  hl = wPPUpCountAndMaxPP
        # 	ld [hl], a

        self.A = 0  #  add the bonus for the existing PP Up count
        # 	ld [wUsingPPUp], a

        # self.AddBonusPP()  #  add bonus PP from PP Ups
        self.A = [hl]
        self.A = self.A & PP_MASK
        # 	ld [wMaxPP], a ; store max PP

        return
        # 

        # LABEL: GetSelectedMoveOffset
        self.A = [wWhichPokemon]
        # self.AddNTimes()
        # 

        # LABEL: GetSelectedMoveOffset2
        self.A = [wCurrentMenuItem]
        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        return
        # 

        # ; confirms the item toss and then tosses the item

        # ; INPUT:

        # ; hl = address of inventory (either wNumBagItems or wNumBoxItems)

        # ; [wCurItem] = item ID

        # ; [wWhichPokemon] = index of item within inventory

        # ; [wItemQuantity] = quantity to toss

        # ; OUTPUT:

        # ; clears carry flag if the item is tossed, sets carry flag if not

        # LABEL: TossItem_:
        # Stack operation: push hl
        self.A = [wCurItem]
        # self.IsItemHM()
        # Stack operation: pop hl
        # Jump to c, .tooImportantToToss
        # Stack operation: push hl
        # self.IsKeyItem_()
        self.A = [wIsKeyItem]
        # Stack operation: pop hl
        self.A = self.A & self.A
        # Jump to nz, .tooImportantToToss
        # Stack operation: push hl
        self.A = [wCurItem]
        # 	ld [wNamedObjectIndex], a

        # self.GetItemName()
        # self.CopyToStringBuffer()
        self.HL = IsItOKToTossItemText
        # self.PrintText()
        # 	hlcoord 14, 7

        # 	lb bc, 8, 15

        self.A = TWO_OPTION_MENU
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()  #  yes/no menu
        self.A = [wMenuExitMethod]
        # Compare A with CHOSE_SECOND_ITEM
        # Stack operation: pop hl
        # 	scf

        # 	ret z ; return if the player chose No

        # ; if the player chose Yes

        # Stack operation: push hl
        self.A = [wWhichPokemon]
        # self.RemoveItemFromInventory()
        self.A = [wCurItem]
        # 	ld [wNamedObjectIndex], a

        # self.GetItemName()
        # self.CopyToStringBuffer()
        self.HL = ThrewAwayItemText
        # self.PrintText()
        # Stack operation: pop hl
        self.A = self.A & self.A
        return
        # .tooImportantToToss

        # Stack operation: push hl
        self.HL = TooImportantToTossText
        # self.PrintText()
        # Stack operation: pop hl
        # 	scf

        return
        # 

        # LABEL: ThrewAwayItemText
        # 	text_far _ThrewAwayItemText

        # 	text_end

        # 

        # LABEL: IsItOKToTossItemText
        # 	text_far _IsItOKToTossItemText

        # 	text_end

        # 

        # LABEL: TooImportantToTossText
        # 	text_far _TooImportantToTossText

        # 	text_end

        # 

        # ; checks if an item is a key item

        # ; INPUT:

        # ; [wCurItem] = item ID

        # ; OUTPUT:

        # ; [wIsKeyItem] = result

        # ; 00: item is not key item

        # ; 01: item is key item

        # LABEL: IsKeyItem_:
        self.A = 0x01
        # 	ld [wIsKeyItem], a

        self.A = [wCurItem]
        # Compare A with HM01  #  is the item an HM or TM?
        # Jump to nc, .checkIfItemIsHM
        # ; if the item is not an HM or TM

        # Stack operation: push af
        self.HL = KeyItemFlags
        self.DE = wBuffer
        self.BC = 15  #  only 11 bytes are actually used
        # 	ASSERT 15 >= (NUM_ITEMS + 7) / 8

        # self.CopyData()
        # Stack operation: pop af
        self.A = (self.A - 1) & 0xFF
        self.C = self.A
        self.HL = wBuffer
        self.B = FLAG_TEST
        # 	predef FlagActionPredef

        self.A = self.C
        self.A = self.A & self.A
        # 	ret nz

        # .checkIfItemIsHM

        self.A = [wCurItem]
        # self.IsItemHM()
        # 	ret c

        self.A = 0
        # 	ld [wIsKeyItem], a

        return
        # 

        # INCLUDE "data/items/key_items.asm"

        # 

        # LABEL: SendNewMonToBox
        self.DE = wBoxCount
        self.A = [de]
        self.A = (self.A + 1) & 0xFF
        # 	ld [de], a

        self.A = [wCurPartySpecies]
        # 	ld [wCurSpecies], a

        self.C = self.A
        # .loop

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        self.B = self.A
        self.A = self.C
        self.C = self.B
        # 	ld [de], a

        # Compare A with $ff
        # Jump to nz, .loop
        # self.GetMonHeader()
        self.HL = wBoxMonOT
        self.BC = 0xNAME_LENGT
        self.A = [wBoxCount]
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .skip
        self.A = (self.A - 1) & 0xFF
        # self.AddNTimes()
        # Stack operation: push hl
        self.BC = 0xNAME_LENGT
        self.HL = (self.HL + BC) & 0xFF
        self.D = self.H
        self.E = self.L
        # Stack operation: pop hl
        self.A = [wBoxCount]
        self.A = (self.A - 1) & 0xFF
        self.B = self.A
        # .loop2

        # Stack operation: push bc
        # Stack operation: push hl
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        # Stack operation: pop hl
        self.D = self.H
        self.E = self.L
        self.BC = 0x-NAME_LENGT
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop bc
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop2
        # .skip

        self.HL = wPlayerName
        self.DE = wBoxMonOT
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        self.A = [wBoxCount]
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .skip2
        self.HL = wBoxMonNicks
        self.BC = 0xNAME_LENGT
        self.A = (self.A - 1) & 0xFF
        # self.AddNTimes()
        # Stack operation: push hl
        self.BC = 0xNAME_LENGT
        self.HL = (self.HL + BC) & 0xFF
        self.D = self.H
        self.E = self.L
        # Stack operation: pop hl
        self.A = [wBoxCount]
        self.A = (self.A - 1) & 0xFF
        self.B = self.A
        # .loop3

        # Stack operation: push bc
        # Stack operation: push hl
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        # Stack operation: pop hl
        self.D = self.H
        self.E = self.L
        self.BC = 0x-NAME_LENGT
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop bc
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop3
        # .skip2

        self.HL = wBoxMonNicks
        self.A = NAME_MON_SCREEN
        # 	ld [wNamingScreenType], a

        # 	predef AskName

        self.A = [wBoxCount]
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .skip3
        self.HL = wBoxMons
        self.BC = wBoxMon2 - wBoxMon1
        self.A = (self.A - 1) & 0xFF
        # self.AddNTimes()
        # Stack operation: push hl
        self.BC = wBoxMon2 - wBoxMon1
        self.HL = (self.HL + BC) & 0xFF
        self.D = self.H
        self.E = self.L
        # Stack operation: pop hl
        self.A = [wBoxCount]
        self.A = (self.A - 1) & 0xFF
        self.B = self.A
        # .loop4

        # Stack operation: push bc
        # Stack operation: push hl
        self.BC = wBoxMon2 - wBoxMon1
        # self.CopyData()
        # Stack operation: pop hl
        self.D = self.H
        self.E = self.L
        self.BC = wBoxMon1 - wBoxMon2
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop bc
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop4
        # .skip3

        self.A = [wEnemyMonLevel]
        # 	ld [wEnemyMonBoxLevel], a

        self.HL = wEnemyMon
        self.DE = wBoxMon1
        self.BC = wEnemyMonDVs - wEnemyMon
        # self.CopyData()
        self.HL = wPlayerID
        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hl]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # Stack operation: push de
        self.A = [wCurEnemyLevel]
        self.D = self.A
        # 	callfar CalcExperience

        # Stack operation: pop de
        # 	ldh a, [hExperience]

        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # 	ldh a, [hExperience + 1]

        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # 	ldh a, [hExperience + 2]

        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = 0
        self.B = NUM_STATS * 2
        # .loop5

        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop5
        self.HL = wEnemyMonDVs
        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hli]
        # 	ld [de], a

        self.HL = wEnemyMonPP
        self.B = NUM_MOVES
        # .loop6

        self.A = [hli]
        self.DE = (self.DE + 1) & 0xFF
        # 	ld [de], a

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop6
        return
        # 

        # ; checks if the tile in front of the player is a shore or water tile

        # ; used for surfing and fishing

        # ; unsets carry if it is, sets carry if not

        # LABEL: IsNextTileShoreOrWater
        self.A = [wCurMapTileset]
        self.HL = WaterTilesets
        self.DE = 1
        # self.IsInArray()
        # Jump to nc, .notShoreOrWater
        self.A = [wCurMapTileset]
        # Compare A with SHIP_PORT  #  Vermilion Dock tileset
        self.A = [wTileInFrontOfPlayer]  #  tile in front of player
        # Jump to z, .skipShoreTiles  #  if it's the Vermilion Dock tileset
        # Compare A with $48  #  eastern shore tile in Safari Zone
        # Jump to z, .shoreOrWater
        # Compare A with $32  #  usual eastern shore tile
        # Jump to z, .shoreOrWater
        # .skipShoreTiles

        # Compare A with $14  #  water tile
        # Jump to z, .shoreOrWater
        # .notShoreOrWater

        # 	scf

        return
        # .shoreOrWater

        self.A = self.A & self.A
        return
        # 

        # INCLUDE "data/tilesets/water_tilesets.asm"

        # 

        # LABEL: ReadSuperRodData
        # ; return e = 2 if no fish on this map

        # ; return e = 1 if a bite, bc = level,species

        # ; return e = 0 if no bite

        self.A = [wCurMap]
        self.DE = 3  #  each fishing group is three bytes wide
        self.HL = SuperRodData
        # self.IsInArray()
        # Jump to c, .ReadFishingGroup
        self.E = 0x2  #  $2 if no fishing groups found
        return
        # 

        # .ReadFishingGroup

        # ; hl points to the fishing group entry in the index

        self.HL = (self.HL + 1) & 0xFF  #  skip map id
        # 

        # 	; read fishing group address

        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # 

        self.B = [hl]  #  how many mons in group
        self.HL = (self.HL + 1) & 0xFF  #  point to data
        self.E = 0x0  #  no bite yet
        # 

        # .RandomLoop

        # self.Random()
        # 	srl a

        # 	ret c ; 50% chance of no battle

        # 

        self.A = self.A & %11  #  2-bit random number
        # Compare A with b
        # Jump to nc, .RandomLoop  #  if a is greater than the number of mons, regenerate
        # 

        # 	; get the mon

        # 	add a

        self.C = self.A
        self.B = 0x0
        self.HL = (self.HL + BC) & 0xFF
        self.B = [hl]  #  level
        self.HL = (self.HL + 1) & 0xFF
        self.C = [hl]  #  species
        self.E = 0x1  #  $1 if there's a bite
        return
        # 

        # INCLUDE "data/wild/super_rod.asm"

        # 

        # ; reloads map view and processes sprite data

        # ; for items that cause the overworld to be displayed

        # LABEL: ItemUseReloadOverworldData
        # self.LoadCurrentMapView()
        # Jump to UpdateSprites
        # 

        # ; creates a list at wBuffer of maps where the mon in [wPokedexNum] can be found.

        # ; this is used by the pokedex to display locations the mon can be found on the map.

        # LABEL: FindWildLocationsOfMon
        self.HL = WildDataPointers
        self.DE = wBuffer
        self.C = 0x0
        # .loop

        self.HL = (self.HL + 1) & 0xFF
        self.A = [hld]
        self.A = (self.A + 1) & 0xFF
        # Jump to z, .done
        # Stack operation: push hl
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        self.A = [hli]
        self.A = self.A & self.A
        # self.nz, CheckMapForMon()  #  land
        self.A = [hli]
        self.A = self.A & self.A
        # self.nz, CheckMapForMon()  #  water
        # Stack operation: pop hl
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.C = (self.C + 1) & 0xFF
        # Jump to .loop
        # .done

        self.A = 0xff  #  list terminator
        # 	ld [de], a

        return
        # 

        # LABEL: CheckMapForMon
        self.HL = (self.HL + 1) & 0xFF
        self.B = NUM_WILDMONS
        # .loop

        self.A = [wPokedexNum]
        # Compare A with [hl]
        # Jump to nz, .nextEntry
        self.A = self.C
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # .nextEntry

        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        self.HL = (self.HL - 1) & 0xFF
        return

