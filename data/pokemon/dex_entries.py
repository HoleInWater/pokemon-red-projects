class Z80_data_pokemon_dex_entries:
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
        # LABEL: PokedexEntryPointers
        # 	table_width 2

        # 	dw RhydonDexEntry

        # 	dw KangaskhanDexEntry

        # 	dw NidoranMDexEntry

        # 	dw ClefairyDexEntry

        # 	dw SpearowDexEntry

        # 	dw VoltorbDexEntry

        # 	dw NidokingDexEntry

        # 	dw SlowbroDexEntry

        # 	dw IvysaurDexEntry

        # 	dw ExeggutorDexEntry

        # 	dw LickitungDexEntry

        # 	dw ExeggcuteDexEntry

        # 	dw GrimerDexEntry

        # 	dw GengarDexEntry

        # 	dw NidoranFDexEntry

        # 	dw NidoqueenDexEntry

        # 	dw CuboneDexEntry

        # 	dw RhyhornDexEntry

        # 	dw LaprasDexEntry

        # 	dw ArcanineDexEntry

        # 	dw MewDexEntry

        # 	dw GyaradosDexEntry

        # 	dw ShellderDexEntry

        # 	dw TentacoolDexEntry

        # 	dw GastlyDexEntry

        # 	dw ScytherDexEntry

        # 	dw StaryuDexEntry

        # 	dw BlastoiseDexEntry

        # 	dw PinsirDexEntry

        # 	dw TangelaDexEntry

        # 	dw MissingNoDexEntry

        # 	dw MissingNoDexEntry

        # 	dw GrowlitheDexEntry

        # 	dw OnixDexEntry

        # 	dw FearowDexEntry

        # 	dw PidgeyDexEntry

        # 	dw SlowpokeDexEntry

        # 	dw KadabraDexEntry

        # 	dw GravelerDexEntry

        # 	dw ChanseyDexEntry

        # 	dw MachokeDexEntry

        # 	dw MrMimeDexEntry

        # 	dw HitmonleeDexEntry

        # 	dw HitmonchanDexEntry

        # 	dw ArbokDexEntry

        # 	dw ParasectDexEntry

        # 	dw PsyduckDexEntry

        # 	dw DrowzeeDexEntry

        # 	dw GolemDexEntry

        # 	dw MissingNoDexEntry

        # 	dw MagmarDexEntry

        # 	dw MissingNoDexEntry

        # 	dw ElectabuzzDexEntry

        # 	dw MagnetonDexEntry

        # 	dw KoffingDexEntry

        # 	dw MissingNoDexEntry

        # 	dw MankeyDexEntry

        # 	dw SeelDexEntry

        # 	dw DiglettDexEntry

        # 	dw TaurosDexEntry

        # 	dw MissingNoDexEntry

        # 	dw MissingNoDexEntry

        # 	dw MissingNoDexEntry

        # 	dw FarfetchdDexEntry

        # 	dw VenonatDexEntry

        # 	dw DragoniteDexEntry

        # 	dw MissingNoDexEntry

        # 	dw MissingNoDexEntry

        # 	dw MissingNoDexEntry

        # 	dw DoduoDexEntry

        # 	dw PoliwagDexEntry

        # 	dw JynxDexEntry

        # 	dw MoltresDexEntry

        # 	dw ArticunoDexEntry

        # 	dw ZapdosDexEntry

        # 	dw DittoDexEntry

        # 	dw MeowthDexEntry

        # 	dw KrabbyDexEntry

        # 	dw MissingNoDexEntry

        # 	dw MissingNoDexEntry

        # 	dw MissingNoDexEntry

        # 	dw VulpixDexEntry

        # 	dw NinetalesDexEntry

        # 	dw PikachuDexEntry

        # 	dw RaichuDexEntry

        # 	dw MissingNoDexEntry

        # 	dw MissingNoDexEntry

        # 	dw DratiniDexEntry

        # 	dw DragonairDexEntry

        # 	dw KabutoDexEntry

        # 	dw KabutopsDexEntry

        # 	dw HorseaDexEntry

        # 	dw SeadraDexEntry

        # 	dw MissingNoDexEntry

        # 	dw MissingNoDexEntry

        # 	dw SandshrewDexEntry

        # 	dw SandslashDexEntry

        # 	dw OmanyteDexEntry

        # 	dw OmastarDexEntry

        # 	dw JigglypuffDexEntry

        # 	dw WigglytuffDexEntry

        # 	dw EeveeDexEntry

        # 	dw FlareonDexEntry

        # 	dw JolteonDexEntry

        # 	dw VaporeonDexEntry

        # 	dw MachopDexEntry

        # 	dw ZubatDexEntry

        # 	dw EkansDexEntry

        # 	dw ParasDexEntry

        # 	dw PoliwhirlDexEntry

        # 	dw PoliwrathDexEntry

        # 	dw WeedleDexEntry

        # 	dw KakunaDexEntry

        # 	dw BeedrillDexEntry

        # 	dw MissingNoDexEntry

        # 	dw DodrioDexEntry

        # 	dw PrimeapeDexEntry

        # 	dw DugtrioDexEntry

        # 	dw VenomothDexEntry

        # 	dw DewgongDexEntry

        # 	dw MissingNoDexEntry

        # 	dw MissingNoDexEntry

        # 	dw CaterpieDexEntry

        # 	dw MetapodDexEntry

        # 	dw ButterfreeDexEntry

        # 	dw MachampDexEntry

        # 	dw MissingNoDexEntry

        # 	dw GolduckDexEntry

        # 	dw HypnoDexEntry

        # 	dw GolbatDexEntry

        # 	dw MewtwoDexEntry

        # 	dw SnorlaxDexEntry

        # 	dw MagikarpDexEntry

        # 	dw MissingNoDexEntry

        # 	dw MissingNoDexEntry

        # 	dw MukDexEntry

        # 	dw MissingNoDexEntry

        # 	dw KinglerDexEntry

        # 	dw CloysterDexEntry

        # 	dw MissingNoDexEntry

        # 	dw ElectrodeDexEntry

        # 	dw ClefableDexEntry

        # 	dw WeezingDexEntry

        # 	dw PersianDexEntry

        # 	dw MarowakDexEntry

        # 	dw MissingNoDexEntry

        # 	dw HaunterDexEntry

        # 	dw AbraDexEntry

        # 	dw AlakazamDexEntry

        # 	dw PidgeottoDexEntry

        # 	dw PidgeotDexEntry

        # 	dw StarmieDexEntry

        # 	dw BulbasaurDexEntry

        # 	dw VenusaurDexEntry

        # 	dw TentacruelDexEntry

        # 	dw MissingNoDexEntry

        # 	dw GoldeenDexEntry

        # 	dw SeakingDexEntry

        # 	dw MissingNoDexEntry

        # 	dw MissingNoDexEntry

        # 	dw MissingNoDexEntry

        # 	dw MissingNoDexEntry

        # 	dw PonytaDexEntry

        # 	dw RapidashDexEntry

        # 	dw RattataDexEntry

        # 	dw RaticateDexEntry

        # 	dw NidorinoDexEntry

        # 	dw NidorinaDexEntry

        # 	dw GeodudeDexEntry

        # 	dw PorygonDexEntry

        # 	dw AerodactylDexEntry

        # 	dw MissingNoDexEntry

        # 	dw MagnemiteDexEntry

        # 	dw MissingNoDexEntry

        # 	dw MissingNoDexEntry

        # 	dw CharmanderDexEntry

        # 	dw SquirtleDexEntry

        # 	dw CharmeleonDexEntry

        # 	dw WartortleDexEntry

        # 	dw CharizardDexEntry

        # 	dw MissingNoDexEntry

        # 	dw MissingNoDexEntry

        # 	dw MissingNoDexEntry

        # 	dw MissingNoDexEntry

        # 	dw OddishDexEntry

        # 	dw GloomDexEntry

        # 	dw VileplumeDexEntry

        # 	dw BellsproutDexEntry

        # 	dw WeepinbellDexEntry

        # 	dw VictreebelDexEntry

        # 	assert_table_length NUM_POKEMON_INDEXES

        # 

        # ; string: species name

        # ; height in feet, inches

        # ; weight in tenths of a pound

        # ; text entry

        # 

        # LABEL: RhydonDexEntry
        # 	db "DRILL@"

        # 	db 6,3

        # 	dw 2650

        # 	text_far _RhydonDexEntry

        # 	text_end

        # 

        # LABEL: KangaskhanDexEntry
        # 	db "PARENT@"

        # 	db 7,3

        # 	dw 1760

        # 	text_far _KangaskhanDexEntry

        # 	text_end

        # 

        # LABEL: NidoranMDexEntry
        # 	db "POISON PIN@"

        # 	db 1,8

        # 	dw 200

        # 	text_far _NidoranMDexEntry

        # 	text_end

        # 

        # LABEL: ClefairyDexEntry
        # 	db "FAIRY@"

        # 	db 2,0

        # 	dw 170

        # 	text_far _ClefairyDexEntry

        # 	text_end

        # 

        # LABEL: SpearowDexEntry
        # 	db "TINY BIRD@"

        # 	db 1,0

        # 	dw 40

        # 	text_far _SpearowDexEntry

        # 	text_end

        # 

        # LABEL: VoltorbDexEntry
        # 	db "BALL@"

        # 	db 1,8

        # 	dw 230

        # 	text_far _VoltorbDexEntry

        # 	text_end

        # 

        # LABEL: NidokingDexEntry
        # 	db "DRILL@"

        # 	db 4,7

        # 	dw 1370

        # 	text_far _NidokingDexEntry

        # 	text_end

        # 

        # LABEL: SlowbroDexEntry
        # 	db "HERMITCRAB@"

        # 	db 5,3

        # 	dw 1730

        # 	text_far _SlowbroDexEntry

        # 	text_end

        # 

        # LABEL: IvysaurDexEntry
        # 	db "SEED@"

        # 	db 3,3

        # 	dw 290

        # 	text_far _IvysaurDexEntry

        # 	text_end

        # 

        # LABEL: ExeggutorDexEntry
        # 	db "COCONUT@"

        # 	db 6,7

        # 	dw 2650

        # 	text_far _ExeggutorDexEntry

        # 	text_end

        # 

        # LABEL: LickitungDexEntry
        # 	db "LICKING@"

        # 	db 3,11

        # 	dw 1440

        # 	text_far _LickitungDexEntry

        # 	text_end

        # 

        # LABEL: ExeggcuteDexEntry
        # 	db "EGG@"

        # 	db 1,4

        # 	dw 60

        # 	text_far _ExeggcuteDexEntry

        # 	text_end

        # 

        # LABEL: GrimerDexEntry
        # 	db "SLUDGE@"

        # 	db 2,11

        # 	dw 660

        # 	text_far _GrimerDexEntry

        # 	text_end

        # 

        # LABEL: GengarDexEntry
        # 	db "SHADOW@"

        # 	db 4,11

        # 	dw 890

        # 	text_far _GengarDexEntry

        # 	text_end

        # 

        # LABEL: NidoranFDexEntry
        # 	db "POISON PIN@"

        # 	db 1,4

        # 	dw 150

        # 	text_far _NidoranFDexEntry

        # 	text_end

        # 

        # LABEL: NidoqueenDexEntry
        # 	db "DRILL@"

        # 	db 4,3

        # 	dw 1320

        # 	text_far _NidoqueenDexEntry

        # 	text_end

        # 

        # LABEL: CuboneDexEntry
        # 	db "LONELY@"

        # 	db 1,4

        # 	dw 140

        # 	text_far _CuboneDexEntry

        # 	text_end

        # 

        # LABEL: RhyhornDexEntry
        # 	db "SPIKES@"

        # 	db 3,3

        # 	dw 2540

        # 	text_far _RhyhornDexEntry

        # 	text_end

        # 

        # LABEL: LaprasDexEntry
        # 	db "TRANSPORT@"

        # 	db 8,2

        # 	dw 4850

        # 	text_far _LaprasDexEntry

        # 	text_end

        # 

        # LABEL: ArcanineDexEntry
        # 	db "LEGENDARY@"

        # 	db 6,3

        # 	dw 3420

        # 	text_far _ArcanineDexEntry

        # 	text_end

        # 

        # LABEL: MewDexEntry
        # 	db "NEW SPECIE@"

        # 	db 1,4

        # 	dw 90

        # 	text_far _MewDexEntry

        # 	text_end

        # 

        # LABEL: GyaradosDexEntry
        # 	db "ATROCIOUS@"

        # 	db 21,4

        # 	dw 5180

        # 	text_far _GyaradosDexEntry

        # 	text_end

        # 

        # LABEL: ShellderDexEntry
        # 	db "BIVALVE@"

        # 	db 1,0

        # 	dw 90

        # 	text_far _ShellderDexEntry

        # 	text_end

        # 

        # LABEL: TentacoolDexEntry
        # 	db "JELLYFISH@"

        # 	db 2,11

        # 	dw 1000

        # 	text_far _TentacoolDexEntry

        # 	text_end

        # 

        # LABEL: GastlyDexEntry
        # 	db "GAS@"

        # 	db 4,3

        # 	dw 2

        # 	text_far _GastlyDexEntry

        # 	text_end

        # 

        # LABEL: ScytherDexEntry
        # 	db "MANTIS@"

        # 	db 4,11

        # 	dw 1230

        # 	text_far _ScytherDexEntry

        # 	text_end

        # 

        # LABEL: StaryuDexEntry
        # 	db "STARSHAPE@"

        # 	db 2,7

        # 	dw 760

        # 	text_far _StaryuDexEntry

        # 	text_end

        # 

        # LABEL: BlastoiseDexEntry
        # 	db "SHELLFISH@"

        # 	db 5,3

        # 	dw 1890

        # 	text_far _BlastoiseDexEntry

        # 	text_end

        # 

        # LABEL: PinsirDexEntry
        # 	db "STAGBEETLE@"

        # 	db 4,11

        # 	dw 1210

        # 	text_far _PinsirDexEntry

        # 	text_end

        # 

        # LABEL: TangelaDexEntry
        # 	db "VINE@"

        # 	db 3,3

        # 	dw 770

        # 	text_far _TangelaDexEntry

        # 	text_end

        # 

        # LABEL: GrowlitheDexEntry
        # 	db "PUPPY@"

        # 	db 2,4

        # 	dw 420

        # 	text_far _GrowlitheDexEntry

        # 	text_end

        # 

        # LABEL: OnixDexEntry
        # 	db "ROCK SNAKE@"

        # 	db 28,10

        # 	dw 4630

        # 	text_far _OnixDexEntry

        # 	text_end

        # 

        # LABEL: FearowDexEntry
        # 	db "BEAK@"

        # 	db 3,11

        # 	dw 840

        # 	text_far _FearowDexEntry

        # 	text_end

        # 

        # LABEL: PidgeyDexEntry
        # 	db "TINY BIRD@"

        # 	db 1,0

        # 	dw 40

        # 	text_far _PidgeyDexEntry

        # 	text_end

        # 

        # LABEL: SlowpokeDexEntry
        # 	db "DOPEY@"

        # 	db 3,11

        # 	dw 790

        # 	text_far _SlowpokeDexEntry

        # 	text_end

        # 

        # LABEL: KadabraDexEntry
        # 	db "PSI@"

        # 	db 4,3

        # 	dw 1250

        # 	text_far _KadabraDexEntry

        # 	text_end

        # 

        # LABEL: GravelerDexEntry
        # 	db "ROCK@"

        # 	db 3,3

        # 	dw 2320

        # 	text_far _GravelerDexEntry

        # 	text_end

        # 

        # LABEL: ChanseyDexEntry
        # 	db "EGG@"

        # 	db 3,7

        # 	dw 760

        # 	text_far _ChanseyDexEntry

        # 	text_end

        # 

        # LABEL: MachokeDexEntry
        # 	db "SUPERPOWER@"

        # 	db 4,11

        # 	dw 1550

        # 	text_far _MachokeDexEntry

        # 	text_end

        # 

        # LABEL: MrMimeDexEntry
        # 	db "BARRIER@"

        # 	db 4,3

        # 	dw 1200

        # 	text_far _MrMimeDexEntry

        # 	text_end

        # 

        # LABEL: HitmonleeDexEntry
        # 	db "KICKING@"

        # 	db 4,11

        # 	dw 1100

        # 	text_far _HitmonleeDexEntry

        # 	text_end

        # 

        # LABEL: HitmonchanDexEntry
        # 	db "PUNCHING@"

        # 	db 4,7

        # 	dw 1110

        # 	text_far _HitmonchanDexEntry

        # 	text_end

        # 

        # LABEL: ArbokDexEntry
        # 	db "COBRA@"

        # 	db 11,6

        # 	dw 1430

        # 	text_far _ArbokDexEntry

        # 	text_end

        # 

        # LABEL: ParasectDexEntry
        # 	db "MUSHROOM@"

        # 	db 3,3

        # 	dw 650

        # 	text_far _ParasectDexEntry

        # 	text_end

        # 

        # LABEL: PsyduckDexEntry
        # 	db "DUCK@"

        # 	db 2,7

        # 	dw 430

        # 	text_far _PsyduckDexEntry

        # 	text_end

        # 

        # LABEL: DrowzeeDexEntry
        # 	db "HYPNOSIS@"

        # 	db 3,3

        # 	dw 710

        # 	text_far _DrowzeeDexEntry

        # 	text_end

        # 

        # LABEL: GolemDexEntry
        # 	db "MEGATON@"

        # 	db 4,7

        # 	dw 6620

        # 	text_far _GolemDexEntry

        # 	text_end

        # 

        # LABEL: MagmarDexEntry
        # 	db "SPITFIRE@"

        # 	db 4,3

        # 	dw 980

        # 	text_far _MagmarDexEntry

        # 	text_end

        # 

        # LABEL: ElectabuzzDexEntry
        # 	db "ELECTRIC@"

        # 	db 3,7

        # 	dw 660

        # 	text_far _ElectabuzzDexEntry

        # 	text_end

        # 

        # LABEL: MagnetonDexEntry
        # 	db "MAGNET@"

        # 	db 3,3

        # 	dw 1320

        # 	text_far _MagnetonDexEntry

        # 	text_end

        # 

        # LABEL: KoffingDexEntry
        # 	db "POISON GAS@"

        # 	db 2,0

        # 	dw 20

        # 	text_far _KoffingDexEntry

        # 	text_end

        # 

        # LABEL: MankeyDexEntry
        # 	db "PIG MONKEY@"

        # 	db 1,8

        # 	dw 620

        # 	text_far _MankeyDexEntry

        # 	text_end

        # 

        # LABEL: SeelDexEntry
        # 	db "SEA LION@"

        # 	db 3,7

        # 	dw 1980

        # 	text_far _SeelDexEntry

        # 	text_end

        # 

        # LABEL: DiglettDexEntry
        # 	db "MOLE@"

        # 	db 0,8

        # 	dw 20

        # 	text_far _DiglettDexEntry

        # 	text_end

        # 

        # LABEL: TaurosDexEntry
        # 	db "WILD BULL@"

        # 	db 4,7

        # 	dw 1950

        # 	text_far _TaurosDexEntry

        # 	text_end

        # 

        # LABEL: FarfetchdDexEntry
        # 	db "WILD DUCK@"

        # 	db 2,7

        # 	dw 330

        # 	text_far _FarfetchdDexEntry

        # 	text_end

        # 

        # LABEL: VenonatDexEntry
        # 	db "INSECT@"

        # 	db 3,3

        # 	dw 660

        # 	text_far _VenonatDexEntry

        # 	text_end

        # 

        # LABEL: DragoniteDexEntry
        # 	db "DRAGON@"

        # 	db 7,3

        # 	dw 4630

        # 	text_far _DragoniteDexEntry

        # 	text_end

        # 

        # LABEL: DoduoDexEntry
        # 	db "TWIN BIRD@"

        # 	db 4,7

        # 	dw 860

        # 	text_far _DoduoDexEntry

        # 	text_end

        # 

        # LABEL: PoliwagDexEntry
        # 	db "TADPOLE@"

        # 	db 2,0

        # 	dw 270

        # 	text_far _PoliwagDexEntry

        # 	text_end

        # 

        # LABEL: JynxDexEntry
        # 	db "HUMANSHAPE@"

        # 	db 4,7

        # 	dw 900

        # 	text_far _JynxDexEntry

        # 	text_end

        # 

        # LABEL: MoltresDexEntry
        # 	db "FLAME@"

        # 	db 6,7

        # 	dw 1320

        # 	text_far _MoltresDexEntry

        # 	text_end

        # 

        # LABEL: ArticunoDexEntry
        # 	db "FREEZE@"

        # 	db 5,7

        # 	dw 1220

        # 	text_far _ArticunoDexEntry

        # 	text_end

        # 

        # LABEL: ZapdosDexEntry
        # 	db "ELECTRIC@"

        # 	db 5,3

        # 	dw 1160

        # 	text_far _ZapdosDexEntry

        # 	text_end

        # 

        # LABEL: DittoDexEntry
        # 	db "TRANSFORM@"

        # 	db 1,0

        # 	dw 90

        # 	text_far _DittoDexEntry

        # 	text_end

        # 

        # LABEL: MeowthDexEntry
        # 	db "SCRATCHCAT@"

        # 	db 1,4

        # 	dw 90

        # 	text_far _MeowthDexEntry

        # 	text_end

        # 

        # LABEL: KrabbyDexEntry
        # 	db "RIVER CRAB@"

        # 	db 1,4

        # 	dw 140

        # 	text_far _KrabbyDexEntry

        # 	text_end

        # 

        # LABEL: VulpixDexEntry
        # 	db "FOX@"

        # 	db 2,0

        # 	dw 220

        # 	text_far _VulpixDexEntry

        # 	text_end

        # 

        # LABEL: NinetalesDexEntry
        # 	db "FOX@"

        # 	db 3,7

        # 	dw 440

        # 	text_far _NinetalesDexEntry

        # 	text_end

        # 

        # LABEL: PikachuDexEntry
        # 	db "MOUSE@"

        # 	db 1,4

        # 	dw 130

        # 	text_far _PikachuDexEntry

        # 	text_end

        # 

        # LABEL: RaichuDexEntry
        # 	db "MOUSE@"

        # 	db 2,7

        # 	dw 660

        # 	text_far _RaichuDexEntry

        # 	text_end

        # 

        # LABEL: DratiniDexEntry
        # 	db "DRAGON@"

        # 	db 5,11

        # 	dw 70

        # 	text_far _DratiniDexEntry

        # 	text_end

        # 

        # LABEL: DragonairDexEntry
        # 	db "DRAGON@"

        # 	db 13,1

        # 	dw 360

        # 	text_far _DragonairDexEntry

        # 	text_end

        # 

        # LABEL: KabutoDexEntry
        # 	db "SHELLFISH@"

        # 	db 1,8

        # 	dw 250

        # 	text_far _KabutoDexEntry

        # 	text_end

        # 

        # LABEL: KabutopsDexEntry
        # 	db "SHELLFISH@"

        # 	db 4,3

        # 	dw 890

        # 	text_far _KabutopsDexEntry

        # 	text_end

        # 

        # LABEL: HorseaDexEntry
        # 	db "DRAGON@"

        # 	db 1,4

        # 	dw 180

        # 	text_far _HorseaDexEntry

        # 	text_end

        # 

        # LABEL: SeadraDexEntry
        # 	db "DRAGON@"

        # 	db 3,11

        # 	dw 550

        # 	text_far _SeadraDexEntry

        # 	text_end

        # 

        # LABEL: SandshrewDexEntry
        # 	db "MOUSE@"

        # 	db 2,0

        # 	dw 260

        # 	text_far _SandshrewDexEntry

        # 	text_end

        # 

        # LABEL: SandslashDexEntry
        # 	db "MOUSE@"

        # 	db 3,3

        # 	dw 650

        # 	text_far _SandslashDexEntry

        # 	text_end

        # 

        # LABEL: OmanyteDexEntry
        # 	db "SPIRAL@"

        # 	db 1,4

        # 	dw 170

        # 	text_far _OmanyteDexEntry

        # 	text_end

        # 

        # LABEL: OmastarDexEntry
        # 	db "SPIRAL@"

        # 	db 3,3

        # 	dw 770

        # 	text_far _OmastarDexEntry

        # 	text_end

        # 

        # LABEL: JigglypuffDexEntry
        # 	db "BALLOON@"

        # 	db 1,8

        # 	dw 120

        # 	text_far _JigglypuffDexEntry

        # 	text_end

        # 

        # LABEL: WigglytuffDexEntry
        # 	db "BALLOON@"

        # 	db 3,3

        # 	dw 260

        # 	text_far _WigglytuffDexEntry

        # 	text_end

        # 

        # LABEL: EeveeDexEntry
        # 	db "EVOLUTION@"

        # 	db 1,0

        # 	dw 140

        # 	text_far _EeveeDexEntry

        # 	text_end

        # 

        # LABEL: FlareonDexEntry
        # 	db "FLAME@"

        # 	db 2,11

        # 	dw 550

        # 	text_far _FlareonDexEntry

        # 	text_end

        # 

        # LABEL: JolteonDexEntry
        # 	db "LIGHTNING@"

        # 	db 2,7

        # 	dw 540

        # 	text_far _JolteonDexEntry

        # 	text_end

        # 

        # LABEL: VaporeonDexEntry
        # 	db "BUBBLE JET@"

        # 	db 3,3

        # 	dw 640

        # 	text_far _VaporeonDexEntry

        # 	text_end

        # 

        # LABEL: MachopDexEntry
        # 	db "SUPERPOWER@"

        # 	db 2,7

        # 	dw 430

        # 	text_far _MachopDexEntry

        # 	text_end

        # 

        # LABEL: ZubatDexEntry
        # 	db "BAT@"

        # 	db 2,7

        # 	dw 170

        # 	text_far _ZubatDexEntry

        # 	text_end

        # 

        # LABEL: EkansDexEntry
        # 	db "SNAKE@"

        # 	db 6,7

        # 	dw 150

        # 	text_far _EkansDexEntry

        # 	text_end

        # 

        # LABEL: ParasDexEntry
        # 	db "MUSHROOM@"

        # 	db 1,0

        # 	dw 120

        # 	text_far _ParasDexEntry

        # 	text_end

        # 

        # LABEL: PoliwhirlDexEntry
        # 	db "TADPOLE@"

        # 	db 3,3

        # 	dw 440

        # 	text_far _PoliwhirlDexEntry

        # 	text_end

        # 

        # LABEL: PoliwrathDexEntry
        # 	db "TADPOLE@"

        # 	db 4,3

        # 	dw 1190

        # 	text_far _PoliwrathDexEntry

        # 	text_end

        # 

        # LABEL: WeedleDexEntry
        # 	db "HAIRY BUG@"

        # 	db 1,0

        # 	dw 70

        # 	text_far _WeedleDexEntry

        # 	text_end

        # 

        # LABEL: KakunaDexEntry
        # 	db "COCOON@"

        # 	db 2,0

        # 	dw 220

        # 	text_far _KakunaDexEntry

        # 	text_end

        # 

        # LABEL: BeedrillDexEntry
        # 	db "POISON BEE@"

        # 	db 3,3

        # 	dw 650

        # 	text_far _BeedrillDexEntry

        # 	text_end

        # 

        # LABEL: DodrioDexEntry
        # 	db "TRIPLEBIRD@"

        # 	db 5,11

        # 	dw 1880

        # 	text_far _DodrioDexEntry

        # 	text_end

        # 

        # LABEL: PrimeapeDexEntry
        # 	db "PIG MONKEY@"

        # 	db 3,3

        # 	dw 710

        # 	text_far _PrimeapeDexEntry

        # 	text_end

        # 

        # LABEL: DugtrioDexEntry
        # 	db "MOLE@"

        # 	db 2,4

        # 	dw 730

        # 	text_far _DugtrioDexEntry

        # 	text_end

        # 

        # LABEL: VenomothDexEntry
        # 	db "POISONMOTH@"

        # 	db 4,11

        # 	dw 280

        # 	text_far _VenomothDexEntry

        # 	text_end

        # 

        # LABEL: DewgongDexEntry
        # 	db "SEA LION@"

        # 	db 5,7

        # 	dw 2650

        # 	text_far _DewgongDexEntry

        # 	text_end

        # 

        # LABEL: CaterpieDexEntry
        # 	db "WORM@"

        # 	db 1,0

        # 	dw 60

        # 	text_far _CaterpieDexEntry

        # 	text_end

        # 

        # LABEL: MetapodDexEntry
        # 	db "COCOON@"

        # 	db 2,4

        # 	dw 220

        # 	text_far _MetapodDexEntry

        # 	text_end

        # 

        # LABEL: ButterfreeDexEntry
        # 	db "BUTTERFLY@"

        # 	db 3,7

        # 	dw 710

        # 	text_far _ButterfreeDexEntry

        # 	text_end

        # 

        # LABEL: MachampDexEntry
        # 	db "SUPERPOWER@"

        # 	db 5,3

        # 	dw 2870

        # 	text_far _MachampDexEntry

        # 	text_end

        # 

        # LABEL: GolduckDexEntry
        # 	db "DUCK@"

        # 	db 5,7

        # 	dw 1690

        # 	text_far _GolduckDexEntry

        # 	text_end

        # 

        # LABEL: HypnoDexEntry
        # 	db "HYPNOSIS@"

        # 	db 5,3

        # 	dw 1670

        # 	text_far _HypnoDexEntry

        # 	text_end

        # 

        # LABEL: GolbatDexEntry
        # 	db "BAT@"

        # 	db 5,3

        # 	dw 1210

        # 	text_far _GolbatDexEntry

        # 	text_end

        # 

        # LABEL: MewtwoDexEntry
        # 	db "GENETIC@"

        # 	db 6,7

        # 	dw 2690

        # 	text_far _MewtwoDexEntry

        # 	text_end

        # 

        # LABEL: SnorlaxDexEntry
        # 	db "SLEEPING@"

        # 	db 6,11

        # 	dw 10140

        # 	text_far _SnorlaxDexEntry

        # 	text_end

        # 

        # LABEL: MagikarpDexEntry
        # 	db "FISH@"

        # 	db 2,11

        # 	dw 220

        # 	text_far _MagikarpDexEntry

        # 	text_end

        # 

        # LABEL: MukDexEntry
        # 	db "SLUDGE@"

        # 	db 3,11

        # 	dw 660

        # 	text_far _MukDexEntry

        # 	text_end

        # 

        # LABEL: KinglerDexEntry
        # 	db "PINCER@"

        # 	db 4,3

        # 	dw 1320

        # 	text_far _KinglerDexEntry

        # 	text_end

        # 

        # LABEL: CloysterDexEntry
        # 	db "BIVALVE@"

        # 	db 4,11

        # 	dw 2920

        # 	text_far _CloysterDexEntry

        # 	text_end

        # 

        # LABEL: ElectrodeDexEntry
        # 	db "BALL@"

        # 	db 3,11

        # 	dw 1470

        # 	text_far _ElectrodeDexEntry

        # 	text_end

        # 

        # LABEL: ClefableDexEntry
        # 	db "FAIRY@"

        # 	db 4,3

        # 	dw 880

        # 	text_far _ClefableDexEntry

        # 	text_end

        # 

        # LABEL: WeezingDexEntry
        # 	db "POISON GAS@"

        # 	db 3,11

        # 	dw 210

        # 	text_far _WeezingDexEntry

        # 	text_end

        # 

        # LABEL: PersianDexEntry
        # 	db "CLASSY CAT@"

        # 	db 3,3

        # 	dw 710

        # 	text_far _PersianDexEntry

        # 	text_end

        # 

        # LABEL: MarowakDexEntry
        # 	db "BONEKEEPER@"

        # 	db 3,3

        # 	dw 990

        # 	text_far _MarowakDexEntry

        # 	text_end

        # 

        # LABEL: HaunterDexEntry
        # 	db "GAS@"

        # 	db 5,3

        # 	dw 2

        # 	text_far _HaunterDexEntry

        # 	text_end

        # 

        # LABEL: AbraDexEntry
        # 	db "PSI@"

        # 	db 2,11

        # 	dw 430

        # 	text_far _AbraDexEntry

        # 	text_end

        # 

        # LABEL: AlakazamDexEntry
        # 	db "PSI@"

        # 	db 4,11

        # 	dw 1060

        # 	text_far _AlakazamDexEntry

        # 	text_end

        # 

        # LABEL: PidgeottoDexEntry
        # 	db "BIRD@"

        # 	db 3,7

        # 	dw 660

        # 	text_far _PidgeottoDexEntry

        # 	text_end

        # 

        # LABEL: PidgeotDexEntry
        # 	db "BIRD@"

        # 	db 4,11

        # 	dw 870

        # 	text_far _PidgeotDexEntry

        # 	text_end

        # 

        # LABEL: StarmieDexEntry
        # 	db "MYSTERIOUS@"

        # 	db 3,7

        # 	dw 1760

        # 	text_far _StarmieDexEntry

        # 	text_end

        # 

        # LABEL: BulbasaurDexEntry
        # 	db "SEED@"

        # 	db 2,4

        # 	dw 150

        # 	text_far _BulbasaurDexEntry

        # 	text_end

        # 

        # LABEL: VenusaurDexEntry
        # 	db "SEED@"

        # 	db 6,7

        # 	dw 2210

        # 	text_far _VenusaurDexEntry

        # 	text_end

        # 

        # LABEL: TentacruelDexEntry
        # 	db "JELLYFISH@"

        # 	db 5,3

        # 	dw 1210

        # 	text_far _TentacruelDexEntry

        # 	text_end

        # 

        # LABEL: GoldeenDexEntry
        # 	db "GOLDFISH@"

        # 	db 2,0

        # 	dw 330

        # 	text_far _GoldeenDexEntry

        # 	text_end

        # 

        # LABEL: SeakingDexEntry
        # 	db "GOLDFISH@"

        # 	db 4,3

        # 	dw 860

        # 	text_far _SeakingDexEntry

        # 	text_end

        # 

        # LABEL: PonytaDexEntry
        # 	db "FIRE HORSE@"

        # 	db 3,3

        # 	dw 660

        # 	text_far _PonytaDexEntry

        # 	text_end

        # 

        # LABEL: RapidashDexEntry
        # 	db "FIRE HORSE@"

        # 	db 5,7

        # 	dw 2090

        # 	text_far _RapidashDexEntry

        # 	text_end

        # 

        # LABEL: RattataDexEntry
        # 	db "RAT@"

        # 	db 1,0

        # 	dw 80

        # 	text_far _RattataDexEntry

        # 	text_end

        # 

        # LABEL: RaticateDexEntry
        # 	db "RAT@"

        # 	db 2,4

        # 	dw 410

        # 	text_far _RaticateDexEntry

        # 	text_end

        # 

        # LABEL: NidorinoDexEntry
        # 	db "POISON PIN@"

        # 	db 2,11

        # 	dw 430

        # 	text_far _NidorinoDexEntry

        # 	text_end

        # 

        # LABEL: NidorinaDexEntry
        # 	db "POISON PIN@"

        # 	db 2,7

        # 	dw 440

        # 	text_far _NidorinaDexEntry

        # 	text_end

        # 

        # LABEL: GeodudeDexEntry
        # 	db "ROCK@"

        # 	db 1,4

        # 	dw 440

        # 	text_far _GeodudeDexEntry

        # 	text_end

        # 

        # LABEL: PorygonDexEntry
        # 	db "VIRTUAL@"

        # 	db 2,7

        # 	dw 800

        # 	text_far _PorygonDexEntry

        # 	text_end

        # 

        # LABEL: AerodactylDexEntry
        # 	db "FOSSIL@"

        # 	db 5,11

        # 	dw 1300

        # 	text_far _AerodactylDexEntry

        # 	text_end

        # 

        # LABEL: MagnemiteDexEntry
        # 	db "MAGNET@"

        # 	db 1,0

        # 	dw 130

        # 	text_far _MagnemiteDexEntry

        # 	text_end

        # 

        # LABEL: CharmanderDexEntry
        # 	db "LIZARD@"

        # 	db 2,0

        # 	dw 190

        # 	text_far _CharmanderDexEntry

        # 	text_end

        # 

        # LABEL: SquirtleDexEntry
        # 	db "TINYTURTLE@"

        # 	db 1,8

        # 	dw 200

        # 	text_far _SquirtleDexEntry

        # 	text_end

        # 

        # LABEL: CharmeleonDexEntry
        # 	db "FLAME@"

        # 	db 3,7

        # 	dw 420

        # 	text_far _CharmeleonDexEntry

        # 	text_end

        # 

        # LABEL: WartortleDexEntry
        # 	db "TURTLE@"

        # 	db 3,3

        # 	dw 500

        # 	text_far _WartortleDexEntry

        # 	text_end

        # 

        # LABEL: CharizardDexEntry
        # 	db "FLAME@"

        # 	db 5,7

        # 	dw 2000

        # 	text_far _CharizardDexEntry

        # 	text_end

        # 

        # LABEL: OddishDexEntry
        # 	db "WEED@"

        # 	db 1,8

        # 	dw 120

        # 	text_far _OddishDexEntry

        # 	text_end

        # 

        # LABEL: GloomDexEntry
        # 	db "WEED@"

        # 	db 2,7

        # 	dw 190

        # 	text_far _GloomDexEntry

        # 	text_end

        # 

        # LABEL: VileplumeDexEntry
        # 	db "FLOWER@"

        # 	db 3,11

        # 	dw 410

        # 	text_far _VileplumeDexEntry

        # 	text_end

        # 

        # LABEL: BellsproutDexEntry
        # 	db "FLOWER@"

        # 	db 2,4

        # 	dw 90

        # 	text_far _BellsproutDexEntry

        # 	text_end

        # 

        # LABEL: WeepinbellDexEntry
        # 	db "FLYCATCHER@"

        # 	db 3,3

        # 	dw 140

        # 	text_far _WeepinbellDexEntry

        # 	text_end

        # 

        # LABEL: VictreebelDexEntry
        # 	db "FLYCATCHER@"

        # 	db 5,7

        # 	dw 340

        # 	text_far _VictreebelDexEntry

        # 	text_end

        # 

        # LABEL: MissingNoDexEntry
        # 	db "???@"

        # 	db 10 ; 1.0 m

        # 	dw 100 ; 10.0 kg

        # 	db "コメント　さくせいちゅう@" ; コメント作成中 (Comment to be written)


