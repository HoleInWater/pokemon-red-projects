class Z80_data_text_dakutens:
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
        # LABEL: Dakutens
        # 	db "かが", "きぎ", "くぐ", "けげ", "こご"

        # 	db "さざ", "しじ", "すず", "せぜ", "そぞ"

        # 	db "ただ", "ちぢ", "つづ", "てで", "とど"

        # 	db "はば", "ひび", "ふぶ", "へべ", "ほぼ"

        # 	db "カガ", "キギ", "クグ", "ケゲ", "コゴ"

        # 	db "サザ", "シジ", "スズ", "セゼ", "ソゾ"

        # 	db "タダ", "チヂ", "ツヅ", "テデ", "トド"

        # 	db "ハバ", "ヒビ", "フブ", "へべ", "ホボ"

        # 	db -1 ; end

        # 

        # LABEL: Handakutens
        # 	db "はぱ", "ひぴ", "ふぷ", "へぺ", "ほぽ"

        # 	db "ハパ", "ヒピ", "フプ", "へぺ", "ホポ"

        # 	db -1 ; end


