try:
    from colorama import Fore, Style, init

    init(autoreset=True)
except ImportError:  # The app still works if colorama is not installed.
    class _NoColor:
        BLACK = RED = GREEN = YELLOW = BLUE = MAGENTA = CYAN = WHITE = RESET_ALL = ""
        BRIGHT = DIM = NORMAL = RESET_ALL = ""

    Fore = Style = _NoColor()


class C:
    BOT = Fore.CYAN + Style.BRIGHT
    USER = Fore.GREEN + Style.BRIGHT
    OK = Fore.GREEN + Style.BRIGHT
    WARN = Fore.YELLOW + Style.BRIGHT
    ERROR = Fore.RED + Style.BRIGHT
    INFO = Fore.BLUE + Style.BRIGHT
    TITLE = Fore.MAGENTA + Style.BRIGHT
    RESET = Style.RESET_ALL
