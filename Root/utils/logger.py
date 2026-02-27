import logging
from colorama import Fore, Style, init

# Inisialisasi colorama buat Windows/Linux
init(autoreset=True)

class UdinLogger:
    def __init__(self):
        self.logger = logging.getLogger("UdinAssistant")
        self.logger.setLevel(logging.INFO)
        
        # Format log: Jam - Level - Pesan
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        
        # Console Handler
        ch = logging.StreamHandler()
        ch.setFormatter(formatter)
        self.logger.addHandler(ch)

    def info(self, msg):
        print(f"{Fore.CYAN}[INFO]{Style.RESET_ALL}", end=" ")
        self.logger.info(msg)

    def error(self, msg):
        print(f"{Fore.RED}[ERROR]{Style.RESET_ALL}", end=" ")
        self.logger.error(msg)

    def success(self, msg):
        print(f"{Fore.GREEN}[SUCCESS]{Style.RESET_ALL} {msg}")

# Singleton instance
logger = UdinLogger()