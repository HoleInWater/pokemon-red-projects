class Z80_data_maps_badge_maps:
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
        # LABEL: MapBadgeFlags
        # 	db PEWTER_GYM,    1 << BIT_BOULDERBADGE

        # 	db CERULEAN_GYM,  1 << BIT_CASCADEBADGE

        # 	db VERMILION_GYM, 1 << BIT_THUNDERBADGE

        # 	db CELADON_GYM,   1 << BIT_RAINBOWBADGE

        # 	db FUCHSIA_GYM,   1 << BIT_SOULBADGE

        # 	db SAFFRON_GYM,   1 << BIT_MARSHBADGE

        # 	db CINNABAR_GYM,  1 << BIT_VOLCANOBADGE

        # 	db VIRIDIAN_GYM,  1 << BIT_EARTHBADGE

        # 	db -1 ; end


