from builtins import object


class Color(object):
    def __init__(self, rgb, hsl, colorid):
        self.rgb = rgb
        self.hsl = hsl
        self.colorid = colorid


all = {
    "black": Color(rgb=(0, 0, 0), hsl=(0, 0, 0), colorid=0),
    "maroon": Color(rgb=(128, 0, 0), hsl=(0, 100, 25), colorid=1),
    "green": Color(rgb=(0, 128, 0), hsl=(120, 100, 25), colorid=2),
    "olive": Color(rgb=(128, 128, 0), hsl=(60, 100, 25), colorid=3),
    "navy": Color(rgb=(0, 0, 128), hsl=(240, 100, 25), colorid=4),
    "teal": Color(rgb=(0, 128, 128), hsl=(180, 100, 25), colorid=6),
    "silver": Color(rgb=(192, 192, 192), hsl=(0, 0, 75), colorid=7),
    "grey": Color(rgb=(128, 128, 128), hsl=(0, 0, 50), colorid=8),
    "red": Color(rgb=(255, 0, 0), hsl=(0, 100, 50), colorid=9),
    "lime": Color(rgb=(0, 255, 0), hsl=(120, 100, 50), colorid=10),
    "yellow": Color(rgb=(255, 255, 0), hsl=(60, 100, 50), colorid=11),
    "blue": Color(rgb=(0, 0, 255), hsl=(240, 100, 50), colorid=12),
    "fuchsia": Color(rgb=(255, 0, 255), hsl=(300, 100, 50), colorid=13),
    "aqua": Color(rgb=(0, 255, 255), hsl=(180, 100, 50), colorid=14),
    "white": Color(rgb=(255, 255, 255), hsl=(0, 0, 100), colorid=15),
    "grey0": Color(rgb=(0, 0, 0), hsl=(0, 0, 0), colorid=16),
    "navyblue": Color(rgb=(0, 0, 95), hsl=(240, 100, 18), colorid=17),
    "darkblue": Color(rgb=(0, 0, 135), hsl=(240, 100, 26), colorid=18),
    "blue3a": Color(rgb=(0, 0, 175), hsl=(240, 100, 34), colorid=19),
    "blue3b": Color(rgb=(0, 0, 215), hsl=(240, 100, 42), colorid=20),
    "blue1": Color(rgb=(0, 0, 255), hsl=(240, 100, 50), colorid=21),
    "darkgreen": Color(rgb=(0, 95, 0), hsl=(120, 100, 18), colorid=22),
    "deepskyblue4a": Color(rgb=(0, 95, 95), hsl=(180, 100, 18), colorid=23),
    "deepskyblue4b": Color(
        rgb=(0, 95, 135), hsl=(197.777777777778, 100, 26), colorid=24
    ),
    "deepskyblue4c": Color(
        rgb=(0, 95, 175), hsl=(207.428571428571, 100, 34), colorid=25
    ),
    "dodgerblue3": Color(
        rgb=(0, 95, 215), hsl=(213.488372093023, 100, 42), colorid=26
    ),
    "dodgerblue2": Color(
        rgb=(0, 95, 255), hsl=(217.647058823529, 100, 50), colorid=27
    ),
    "green4": Color(rgb=(0, 135, 0), hsl=(120, 100, 26), colorid=28),
    "springgreen4": Color(
        rgb=(0, 135, 95), hsl=(162.222222222222, 100, 26), colorid=29
    ),
    "turquoise4": Color(rgb=(0, 135, 135), hsl=(180, 100, 26), colorid=30),
    "deepskyblue3a": Color(
        rgb=(0, 135, 175), hsl=(193.714285714286, 100, 34), colorid=31
    ),
    "deepskyblue3b": Color(
        rgb=(0, 135, 215), hsl=(202.325581395349, 100, 42), colorid=32
    ),
    "dodgerblue1": Color(
        rgb=(0, 135, 255), hsl=(208.235294117647, 100, 50), colorid=33
    ),
    "darkcyan": Color(
        rgb=(0, 175, 135), hsl=(166.285714285714, 100, 34), colorid=36
    ),
    "lightseagreen": Color(rgb=(0, 175, 175), hsl=(180, 100, 34), colorid=37),
    "deepskyblue2": Color(
        rgb=(0, 175, 215), hsl=(191.162790697674, 100, 42), colorid=38
    ),
    "deepskyblue1": Color(
        rgb=(0, 175, 255), hsl=(198.823529411765, 100, 50), colorid=39
    ),
    "green3a": Color(rgb=(0, 175, 0), hsl=(120, 100, 34), colorid=34),
    "green3b": Color(rgb=(0, 215, 0), hsl=(120, 100, 42), colorid=40),
    "springgreen3a": Color(
        rgb=(0, 175, 95), hsl=(152.571428571429, 100, 34), colorid=35
    ),
    "springgreen3b": Color(
        rgb=(0, 215, 95), hsl=(146.511627906977, 100, 42), colorid=41
    ),
    "cyan3": Color(
        rgb=(0, 215, 175), hsl=(168.837209302326, 100, 42), colorid=43
    ),
    "darkturquoise": Color(rgb=(0, 215, 215), hsl=(180, 100, 42), colorid=44),
    "turquoise2": Color(
        rgb=(0, 215, 255), hsl=(189.411764705882, 100, 50), colorid=45
    ),
    "green1": Color(rgb=(0, 255, 0), hsl=(120, 100, 50), colorid=46),
    "springgreen2a": Color(
        rgb=(0, 215, 135), hsl=(157.674418604651, 100, 42), colorid=42
    ),
    "springgreen2b": Color(
        rgb=(0, 255, 95), hsl=(142.352941176471, 100, 50), colorid=47
    ),
    "springgreen1": Color(
        rgb=(0, 255, 135), hsl=(151.764705882353, 100, 50), colorid=48
    ),
    "mediumspringgreen": Color(
        rgb=(0, 255, 175), hsl=(161.176470588235, 100, 50), colorid=49
    ),
    "cyan2": Color(
        rgb=(0, 255, 215), hsl=(170.588235294118, 100, 50), colorid=50
    ),
    "cyan1": Color(rgb=(0, 255, 255), hsl=(180, 100, 50), colorid=51),
    "purple4a": Color(
        rgb=(95, 0, 135), hsl=(282.222222222222, 100, 26), colorid=54
    ),
    "purple4b": Color(
        rgb=(95, 0, 175), hsl=(272.571428571429, 100, 34), colorid=55
    ),
    "purple3": Color(
        rgb=(95, 0, 215), hsl=(266.511627906977, 100, 42), colorid=56
    ),
    "blueviolet": Color(
        rgb=(95, 0, 255), hsl=(262.352941176471, 100, 50), colorid=57
    ),
    "grey37": Color(rgb=(95, 95, 95), hsl=(0, 0, 37), colorid=59),
    "mediumpurple4": Color(rgb=(95, 95, 135), hsl=(240, 17, 45), colorid=60),
    "slateblue3a": Color(rgb=(95, 95, 175), hsl=(240, 33, 52), colorid=61),
    "slateblue3b": Color(rgb=(95, 95, 215), hsl=(240, 60, 60), colorid=62),
    "royalblue1": Color(rgb=(95, 95, 255), hsl=(240, 100, 68), colorid=63),
    "chartreuse4": Color(
        rgb=(95, 135, 0), hsl=(77.7777777777778, 100, 26), colorid=64
    ),
    "paleturquoise4": Color(rgb=(95, 135, 135), hsl=(180, 17, 45), colorid=66),
    "steelblue": Color(rgb=(95, 135, 175), hsl=(210, 33, 52), colorid=67),
    "steelblue3": Color(rgb=(95, 135, 215), hsl=(220, 60, 60), colorid=68),
    "cornflowerblue": Color(
        rgb=(95, 135, 255), hsl=(225, 100, 68), colorid=69
    ),
    "darkseagreen4a": Color(rgb=(95, 135, 95), hsl=(120, 17, 45), colorid=65),
    "darkseagreen4b": Color(rgb=(95, 175, 95), hsl=(120, 33, 52), colorid=71),
    "cadetbluea": Color(rgb=(95, 175, 135), hsl=(150, 33, 52), colorid=72),
    "cadetblueb": Color(rgb=(95, 175, 175), hsl=(180, 33, 52), colorid=73),
    "skyblue3": Color(rgb=(95, 175, 215), hsl=(200, 60, 60), colorid=74),
    "chartreuse3a": Color(
        rgb=(95, 175, 0), hsl=(87.4285714285714, 100, 34), colorid=70
    ),
    "chartreuse3b": Color(
        rgb=(95, 215, 0), hsl=(93.4883720930233, 100, 42), colorid=76
    ),
    "seagreen3": Color(rgb=(95, 215, 135), hsl=(140, 60, 60), colorid=78),
    "aquamarine3": Color(rgb=(95, 215, 175), hsl=(160, 60, 60), colorid=79),
    "mediumturquoise": Color(
        rgb=(95, 215, 215), hsl=(180, 60, 60), colorid=80
    ),
    "steelblue1a": Color(rgb=(95, 175, 255), hsl=(210, 100, 68), colorid=75),
    "steelblue1b": Color(rgb=(95, 215, 255), hsl=(195, 100, 68), colorid=81),
    "seagreen2": Color(rgb=(95, 255, 95), hsl=(120, 100, 68), colorid=83),
    "seagreen1a": Color(rgb=(95, 255, 135), hsl=(135, 100, 68), colorid=84),
    "seagreen1b": Color(rgb=(95, 255, 175), hsl=(150, 100, 68), colorid=85),
    "darkslategray2": Color(
        rgb=(95, 255, 255), hsl=(180, 100, 68), colorid=87
    ),
    "darkreda": Color(rgb=(95, 0, 0), hsl=(0, 100, 18), colorid=52),
    "darkredb": Color(rgb=(135, 0, 0), hsl=(0, 100, 26), colorid=88),
    "deeppink4a": Color(rgb=(95, 0, 95), hsl=(300, 100, 18), colorid=53),
    "deeppink4b": Color(
        rgb=(135, 0, 95), hsl=(317.777777777778, 100, 26), colorid=89
    ),
    "darkmagentaa": Color(rgb=(135, 0, 135), hsl=(300, 100, 26), colorid=90),
    "darkmagentab": Color(
        rgb=(135, 0, 175), hsl=(286.285714285714, 100, 34), colorid=91
    ),
    "purplea": Color(rgb=(128, 0, 128), hsl=(300, 100, 25), colorid=5),
    "purpleb": Color(
        rgb=(135, 0, 255), hsl=(271.764705882353, 100, 50), colorid=93
    ),
    "orange4a": Color(rgb=(95, 95, 0), hsl=(60, 100, 18), colorid=58),
    "orange4b": Color(
        rgb=(135, 95, 0), hsl=(42.2222222222222, 100, 26), colorid=94
    ),
    "lightpink4": Color(rgb=(135, 95, 95), hsl=(0, 17, 45), colorid=95),
    "plum4": Color(rgb=(135, 95, 135), hsl=(300, 17, 45), colorid=96),
    "mediumpurple3a": Color(rgb=(135, 95, 175), hsl=(270, 33, 52), colorid=97),
    "mediumpurple3b": Color(rgb=(135, 95, 215), hsl=(260, 60, 60), colorid=98),
    "slateblue1": Color(rgb=(135, 95, 255), hsl=(255, 100, 68), colorid=99),
    "wheat4": Color(rgb=(135, 135, 95), hsl=(60, 17, 45), colorid=101),
    "grey53": Color(rgb=(135, 135, 135), hsl=(0, 0, 52), colorid=102),
    "lightslategrey": Color(
        rgb=(135, 135, 175), hsl=(240, 20, 60), colorid=103
    ),
    "mediumpurple": Color(rgb=(135, 135, 215), hsl=(240, 50, 68), colorid=104),
    "lightslateblue": Color(
        rgb=(135, 135, 255), hsl=(240, 100, 76), colorid=105
    ),
    "yellow4a": Color(rgb=(135, 135, 0), hsl=(60, 100, 26), colorid=100),
    "yellow4b": Color(
        rgb=(135, 175, 0), hsl=(73.7142857142857, 100, 34), colorid=106
    ),
    "darkseagreen": Color(rgb=(135, 175, 135), hsl=(120, 20, 60), colorid=108),
    "lightskyblue3a": Color(
        rgb=(135, 175, 175), hsl=(180, 20, 60), colorid=109
    ),
    "lightskyblue3b": Color(
        rgb=(135, 175, 215), hsl=(210, 50, 68), colorid=110
    ),
    "skyblue2": Color(rgb=(135, 175, 255), hsl=(220, 100, 76), colorid=111),
    "chartreuse2a": Color(
        rgb=(95, 255, 0), hsl=(97.6470588235294, 100, 50), colorid=82
    ),
    "chartreuse2b": Color(
        rgb=(135, 215, 0), hsl=(82.3255813953488, 100, 42), colorid=112
    ),
    "darkolivegreen3a": Color(
        rgb=(135, 175, 95), hsl=(90, 33, 52), colorid=107
    ),
    "darkolivegreen3b": Color(
        rgb=(135, 215, 95), hsl=(100, 60, 60), colorid=113
    ),
    "palegreen3a": Color(rgb=(95, 215, 95), hsl=(120, 60, 60), colorid=77),
    "palegreen3b": Color(rgb=(135, 215, 135), hsl=(120, 50, 68), colorid=114),
    "darkslategray3": Color(
        rgb=(135, 215, 215), hsl=(180, 50, 68), colorid=116
    ),
    "skyblue1": Color(rgb=(135, 215, 255), hsl=(200, 100, 76), colorid=117),
    "chartreuse1": Color(
        rgb=(135, 255, 0), hsl=(88.2352941176471, 100, 50), colorid=118
    ),
    "lightgreena": Color(rgb=(135, 255, 95), hsl=(105, 100, 68), colorid=119),
    "lightgreenb": Color(rgb=(135, 255, 135), hsl=(120, 100, 76), colorid=120),
    "aquamarine1a": Color(rgb=(95, 255, 215), hsl=(165, 100, 68), colorid=86),
    "aquamarine1b": Color(
        rgb=(135, 255, 215), hsl=(160, 100, 76), colorid=122
    ),
    "darkslategray1": Color(
        rgb=(135, 255, 255), hsl=(180, 100, 76), colorid=123
    ),
    "deeppink4c": Color(
        rgb=(175, 0, 95), hsl=(327.428571428571, 100, 34), colorid=125
    ),
    "mediumvioletred": Color(
        rgb=(175, 0, 135), hsl=(313.714285714286, 100, 34), colorid=126
    ),
    "darkvioleta": Color(
        rgb=(135, 0, 215), hsl=(277.674418604651, 100, 42), colorid=92
    ),
    "darkvioletb": Color(
        rgb=(175, 0, 215), hsl=(288.837209302326, 100, 42), colorid=128
    ),
    "purplec": Color(
        rgb=(175, 0, 255), hsl=(281.176470588235, 100, 50), colorid=129
    ),
    "mediumorchid3": Color(rgb=(175, 95, 175), hsl=(300, 33, 52), colorid=133),
    "mediumorchid": Color(rgb=(175, 95, 215), hsl=(280, 60, 60), colorid=134),
    "darkgoldenrod": Color(
        rgb=(175, 135, 0), hsl=(46.2857142857143, 100, 34), colorid=136
    ),
    "rosybrown": Color(rgb=(175, 135, 135), hsl=(0, 20, 60), colorid=138),
    "grey63": Color(rgb=(175, 135, 175), hsl=(300, 20, 60), colorid=139),
    "mediumpurple2a": Color(
        rgb=(175, 95, 255), hsl=(270, 100, 68), colorid=135
    ),
    "mediumpurple2b": Color(
        rgb=(175, 135, 215), hsl=(270, 50, 68), colorid=140
    ),
    "mediumpurple1": Color(
        rgb=(175, 135, 255), hsl=(260, 100, 76), colorid=141
    ),
    "darkkhaki": Color(rgb=(175, 175, 95), hsl=(60, 33, 52), colorid=143),
    "navajowhite3": Color(rgb=(175, 175, 135), hsl=(60, 20, 60), colorid=144),
    "grey69": Color(rgb=(175, 175, 175), hsl=(0, 0, 68), colorid=145),
    "lightsteelblue3": Color(
        rgb=(175, 175, 215), hsl=(240, 33, 76), colorid=146
    ),
    "lightsteelblue": Color(
        rgb=(175, 175, 255), hsl=(240, 100, 84), colorid=147
    ),
    "darkolivegreen3c": Color(
        rgb=(175, 215, 95), hsl=(80, 60, 60), colorid=149
    ),
    "darkseagreen3a": Color(
        rgb=(135, 215, 175), hsl=(150, 50, 68), colorid=115
    ),
    "darkseagreen3b": Color(
        rgb=(175, 215, 135), hsl=(90, 50, 68), colorid=150
    ),
    "lightcyan3": Color(rgb=(175, 215, 215), hsl=(180, 33, 76), colorid=152),
    "lightskyblue1": Color(
        rgb=(175, 215, 255), hsl=(210, 100, 84), colorid=153
    ),
    "greenyellow": Color(
        rgb=(175, 255, 0), hsl=(78.8235294117647, 100, 50), colorid=154
    ),
    "darkolivegreen2": Color(
        rgb=(175, 255, 95), hsl=(90, 100, 68), colorid=155
    ),
    "palegreen1a": Color(rgb=(135, 255, 175), hsl=(140, 100, 76), colorid=121),
    "palegreen1b": Color(rgb=(175, 255, 135), hsl=(100, 100, 76), colorid=156),
    "darkseagreen2a": Color(
        rgb=(175, 215, 175), hsl=(120, 33, 76), colorid=151
    ),
    "darkseagreen2b": Color(
        rgb=(175, 255, 175), hsl=(120, 100, 84), colorid=157
    ),
    "paleturquoise1": Color(
        rgb=(175, 255, 255), hsl=(180, 100, 84), colorid=159
    ),
    "red3a": Color(rgb=(175, 0, 0), hsl=(0, 100, 34), colorid=124),
    "red3b": Color(rgb=(215, 0, 0), hsl=(0, 100, 42), colorid=160),
    "deeppink3a": Color(
        rgb=(215, 0, 95), hsl=(333.488372093023, 100, 42), colorid=161
    ),
    "deeppink3b": Color(
        rgb=(215, 0, 135), hsl=(322.325581395349, 100, 42), colorid=162
    ),
    "magenta3a": Color(rgb=(175, 0, 175), hsl=(300, 100, 34), colorid=127),
    "magenta3b": Color(
        rgb=(215, 0, 175), hsl=(311.162790697674, 100, 42), colorid=163
    ),
    "magenta3c": Color(rgb=(215, 0, 215), hsl=(300, 100, 42), colorid=164),
    "darkorange3a": Color(
        rgb=(175, 95, 0), hsl=(32.5714285714286, 100, 34), colorid=130
    ),
    "darkorange3b": Color(
        rgb=(215, 95, 0), hsl=(26.5116279069767, 100, 42), colorid=166
    ),
    "indianreda": Color(rgb=(175, 95, 95), hsl=(0, 33, 52), colorid=131),
    "indianredb": Color(rgb=(215, 95, 95), hsl=(0, 60, 60), colorid=167),
    "hotpink3a": Color(rgb=(175, 95, 135), hsl=(330, 33, 52), colorid=132),
    "hotpink3b": Color(rgb=(215, 95, 135), hsl=(340, 60, 60), colorid=168),
    "hotpink2": Color(rgb=(215, 95, 175), hsl=(320, 60, 60), colorid=169),
    "orchid": Color(rgb=(215, 95, 215), hsl=(300, 60, 60), colorid=170),
    "orange3": Color(
        rgb=(215, 135, 0), hsl=(37.6744186046512, 100, 42), colorid=172
    ),
    "lightsalmon3a": Color(rgb=(175, 135, 95), hsl=(30, 33, 52), colorid=137),
    "lightsalmon3b": Color(rgb=(215, 135, 95), hsl=(20, 60, 60), colorid=173),
    "lightpink3": Color(rgb=(215, 135, 135), hsl=(0, 50, 68), colorid=174),
    "pink3": Color(rgb=(215, 135, 175), hsl=(330, 50, 68), colorid=175),
    "plum3": Color(rgb=(215, 135, 215), hsl=(300, 50, 68), colorid=176),
    "violet": Color(rgb=(215, 135, 255), hsl=(280, 100, 76), colorid=177),
    "gold3a": Color(rgb=(175, 175, 0), hsl=(60, 100, 34), colorid=142),
    "gold3b": Color(
        rgb=(215, 175, 0), hsl=(48.8372093023256, 100, 42), colorid=178
    ),
    "lightgoldenrod3": Color(
        rgb=(215, 175, 95), hsl=(40, 60, 60), colorid=179
    ),
    "tan": Color(rgb=(215, 175, 135), hsl=(30, 50, 68), colorid=180),
    "mistyrose3": Color(rgb=(215, 175, 175), hsl=(0, 33, 76), colorid=181),
    "thistle3": Color(rgb=(215, 175, 215), hsl=(300, 33, 76), colorid=182),
    "plum2": Color(rgb=(215, 175, 255), hsl=(270, 100, 84), colorid=183),
    "yellow3a": Color(
        rgb=(175, 215, 0), hsl=(71.1627906976744, 100, 42), colorid=148
    ),
    "yellow3b": Color(rgb=(215, 215, 0), hsl=(60, 100, 42), colorid=184),
    "khaki3": Color(rgb=(215, 215, 95), hsl=(60, 60, 60), colorid=185),
    "lightyellow3": Color(rgb=(215, 215, 175), hsl=(60, 33, 76), colorid=187),
    "grey84": Color(rgb=(215, 215, 215), hsl=(0, 0, 84), colorid=188),
    "lightsteelblue1": Color(
        rgb=(215, 215, 255), hsl=(240, 100, 92), colorid=189
    ),
    "yellow2": Color(
        rgb=(215, 255, 0), hsl=(69.4117647058823, 100, 50), colorid=190
    ),
    "darkolivegreen1a": Color(
        rgb=(215, 255, 95), hsl=(75, 100, 68), colorid=191
    ),
    "darkolivegreen1b": Color(
        rgb=(215, 255, 135), hsl=(80, 100, 76), colorid=192
    ),
    "darkseagreen1a": Color(
        rgb=(175, 255, 215), hsl=(150, 100, 84), colorid=158
    ),
    "darkseagreen1b": Color(
        rgb=(215, 255, 175), hsl=(90, 100, 84), colorid=193
    ),
    "honeydew2": Color(rgb=(215, 255, 215), hsl=(120, 100, 92), colorid=194),
    "lightcyan1": Color(rgb=(215, 255, 255), hsl=(180, 100, 92), colorid=195),
    "red1": Color(rgb=(255, 0, 0), hsl=(0, 100, 50), colorid=196),
    "deeppink2": Color(
        rgb=(255, 0, 95), hsl=(337.647058823529, 100, 50), colorid=197
    ),
    "deeppink1a": Color(
        rgb=(255, 0, 135), hsl=(328.235294117647, 100, 50), colorid=198
    ),
    "deeppink1b": Color(
        rgb=(255, 0, 175), hsl=(318.823529411765, 100, 50), colorid=199
    ),
    "magenta2a": Color(
        rgb=(215, 0, 255), hsl=(290.588235294118, 100, 50), colorid=165
    ),
    "magenta2b": Color(
        rgb=(255, 0, 215), hsl=(309.411764705882, 100, 50), colorid=200
    ),
    "magenta1": Color(rgb=(255, 0, 255), hsl=(300, 100, 50), colorid=201),
    "orangered1": Color(
        rgb=(255, 95, 0), hsl=(22.3529411764706, 100, 50), colorid=202
    ),
    "indianred1a": Color(rgb=(255, 95, 95), hsl=(0, 100, 68), colorid=203),
    "indianred1b": Color(rgb=(255, 95, 135), hsl=(345, 100, 68), colorid=204),
    "hotpinka": Color(rgb=(255, 95, 175), hsl=(330, 100, 68), colorid=205),
    "hotpinkb": Color(rgb=(255, 95, 215), hsl=(315, 100, 68), colorid=206),
    "mediumorchid1a": Color(
        rgb=(215, 95, 255), hsl=(285, 100, 68), colorid=171
    ),
    "mediumorchid1b": Color(
        rgb=(255, 95, 255), hsl=(300, 100, 68), colorid=207
    ),
    "darkorange": Color(
        rgb=(255, 135, 0), hsl=(31.7647058823529, 100, 50), colorid=208
    ),
    "salmon1": Color(rgb=(255, 135, 95), hsl=(15, 100, 68), colorid=209),
    "lightcoral": Color(rgb=(255, 135, 135), hsl=(0, 100, 76), colorid=210),
    "palevioletred1": Color(
        rgb=(255, 135, 175), hsl=(340, 100, 76), colorid=211
    ),
    "orchid2": Color(rgb=(255, 135, 215), hsl=(320, 100, 76), colorid=212),
    "orchid1": Color(rgb=(255, 135, 255), hsl=(300, 100, 76), colorid=213),
    "orange1": Color(
        rgb=(255, 175, 0), hsl=(41.1764705882353, 100, 50), colorid=214
    ),
    "sandybrown": Color(rgb=(255, 175, 95), hsl=(30, 100, 68), colorid=215),
    "lightsalmon1": Color(rgb=(255, 175, 135), hsl=(20, 100, 76), colorid=216),
    "lightpink1": Color(rgb=(255, 175, 175), hsl=(0, 100, 84), colorid=217),
    "pink1": Color(rgb=(255, 175, 215), hsl=(330, 100, 84), colorid=218),
    "plum1": Color(rgb=(255, 175, 255), hsl=(300, 100, 84), colorid=219),
    "gold1": Color(
        rgb=(255, 215, 0), hsl=(50.5882352941176, 100, 50), colorid=220
    ),
    "lightgoldenrod2a": Color(
        rgb=(215, 215, 135), hsl=(60, 50, 68), colorid=186
    ),
    "lightgoldenrod2b": Color(
        rgb=(255, 215, 95), hsl=(45, 100, 68), colorid=221
    ),
    "lightgoldenrod2c": Color(
        rgb=(255, 215, 135), hsl=(40, 100, 76), colorid=222
    ),
    "navajowhite1": Color(rgb=(255, 215, 175), hsl=(30, 100, 84), colorid=223),
    "mistyrose1": Color(rgb=(255, 215, 215), hsl=(0, 100, 92), colorid=224),
    "thistle1": Color(rgb=(255, 215, 255), hsl=(300, 100, 92), colorid=225),
    "yellow1": Color(rgb=(255, 255, 0), hsl=(60, 100, 50), colorid=226),
    "lightgoldenrod1": Color(
        rgb=(255, 255, 95), hsl=(60, 100, 68), colorid=227
    ),
    "khaki1": Color(rgb=(255, 255, 135), hsl=(60, 100, 76), colorid=228),
    "wheat1": Color(rgb=(255, 255, 175), hsl=(60, 100, 84), colorid=229),
    "cornsilk1": Color(rgb=(255, 255, 215), hsl=(60, 100, 92), colorid=230),
    "grey100": Color(rgb=(255, 255, 255), hsl=(0, 0, 100), colorid=231),
    "grey3": Color(rgb=(8, 8, 8), hsl=(0, 0, 3), colorid=232),
    "grey7": Color(rgb=(18, 18, 18), hsl=(0, 0, 7), colorid=233),
    "grey11": Color(rgb=(28, 28, 28), hsl=(0, 0, 10), colorid=234),
    "grey15": Color(rgb=(38, 38, 38), hsl=(0, 0, 14), colorid=235),
    "grey19": Color(rgb=(48, 48, 48), hsl=(0, 0, 18), colorid=236),
    "grey23": Color(rgb=(58, 58, 58), hsl=(0, 0, 22), colorid=237),
    "grey27": Color(rgb=(68, 68, 68), hsl=(0, 0, 26), colorid=238),
    "grey30": Color(rgb=(78, 78, 78), hsl=(0, 0, 30), colorid=239),
    "grey35": Color(rgb=(88, 88, 88), hsl=(0, 0, 34), colorid=240),
    "grey39": Color(rgb=(98, 98, 98), hsl=(0, 0, 37), colorid=241),
    "grey42": Color(rgb=(108, 108, 108), hsl=(0, 0, 40), colorid=242),
    "grey46": Color(rgb=(118, 118, 118), hsl=(0, 0, 46), colorid=243),
    "grey50": Color(rgb=(128, 128, 128), hsl=(0, 0, 50), colorid=244),
    "grey54": Color(rgb=(138, 138, 138), hsl=(0, 0, 54), colorid=245),
    "grey58": Color(rgb=(148, 148, 148), hsl=(0, 0, 58), colorid=246),
    "grey62": Color(rgb=(158, 158, 158), hsl=(0, 0, 61), colorid=247),
    "grey66": Color(rgb=(168, 168, 168), hsl=(0, 0, 65), colorid=248),
    "grey70": Color(rgb=(178, 178, 178), hsl=(0, 0, 69), colorid=249),
    "grey74": Color(rgb=(188, 188, 188), hsl=(0, 0, 73), colorid=250),
    "grey78": Color(rgb=(198, 198, 198), hsl=(0, 0, 77), colorid=251),
    "grey82": Color(rgb=(208, 208, 208), hsl=(0, 0, 81), colorid=252),
    "grey85": Color(rgb=(218, 218, 218), hsl=(0, 0, 85), colorid=253),
    "grey89": Color(rgb=(228, 228, 228), hsl=(0, 0, 89), colorid=254),
    "grey93": Color(rgb=(238, 238, 238), hsl=(0, 0, 93), colorid=255),
}
