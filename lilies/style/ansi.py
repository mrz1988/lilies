

CTRL_CHAR = '\033['

def rgb_to_256(r, g, b):
    if r == g and g == b:
        # grayscale values
        if r < 8:
            return 16
        if r > 248:
            return 231

        return round(((r - 8) / 247.0) * 24) + 232

    return (16 +
        36 * round(r / 255.0 * 5) +
        6 * round(g / 255.0 * 5) +
        round(b / 255.0 * 5)
    )


def hsl_to_16(h, s, l):
    return str(_hsl_to_16_code(h, s, l))

def _hsl_to_16_code(h, s, l):
    # grayscale
    if s < 10:
        if l < 10:
            return 30
        if l < 35:
            return 90
        if l < 80:
            return 37
        return 97
    color = _hsl_to_8_code(h, s, l)
    return color if l < 40 else color + 60


def hsl_to_16bold(h, s, l):
    ansi = _hsl_to_16_code(h, s, l)
    if ansi >= 90:
        seq = ";".join([
            str(ansi - 60),
            ''
        ])




def hsl_to_8(h, s, l):
    return str(_hsl_to_8_code(h, s, l))


