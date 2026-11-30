# matplotlib is imported inside each function to keep module import cheap.


def get_fontsize() -> float:
    from matplotlib import rcParams

    return rcParams["font.size"]

def get_linewidth() -> float:
    from matplotlib import rcParams

    return rcParams["lines.linewidth"]

# X-Ticks

def get_xtick_major_size() -> float:
    from matplotlib import rcParams

    return rcParams["xtick.major.size"]

def get_xtick_minor_size() -> float:
    from matplotlib import rcParams

    return rcParams["xtick.minor.size"]

def get_xtick_major_width() -> float:
    from matplotlib import rcParams

    return rcParams["xtick.major.width"]

def get_xtick_minor_width() -> float:
    from matplotlib import rcParams

    return rcParams["xtick.minor.width"]

# Y-Ticks

def get_ytick_major_size() -> float:
    from matplotlib import rcParams

    return rcParams["ytick.major.size"]

def get_ytick_minor_size() -> float:
    from matplotlib import rcParams

    return rcParams["ytick.minor.size"]

def get_ytick_major_width() -> float:
    from matplotlib import rcParams

    return rcParams["ytick.major.width"]

def get_ytick_minor_width() -> float:
    from matplotlib import rcParams

    return rcParams["ytick.minor.width"]

###

def get_xmargin() -> float:
    from matplotlib import rcParams

    return rcParams["axes.xmargin"]

def get_ymargin() -> float:
    from matplotlib import rcParams

    return rcParams["axes.ymargin"]

def get_zmargin() -> float:
    from matplotlib import rcParams

    return rcParams["axes.zmargin"]