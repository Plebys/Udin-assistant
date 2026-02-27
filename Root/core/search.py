import json
from thefuzz import process, fuzz
from utils.logger import logger

class CommandSearcher:
    def __init__(self, mapping_path='data/mapping.json'):
        self.mapping_path = mapping_path
        self.commands = self._load_mapping()

    def _load_mapping(self):
        try:
            with open(self.mapping_path, 'r') as f:
                data = json.load(f)
                return data.get('commands', [])
        except FileNotFoundError:
            logger.error(f"File {self.mapping_path} gak ketemu bruh!")
            return []

    def find_match(self, user_input, threshold=70):
        """
        Nyari command yang paling mirip berdasarkan alias.
        Threshold 70 berarti harus minimal 70% mirip.
        """
        best_match = None
        highest_score = 0

        for cmd in self.commands:
            # Cari kemiripan di setiap alias yang ada di mapping.json 
            match, score = process.extractOne(user_input, cmd['aliases'], scorer=fuzz.token_set_ratio)
            
            if score > highest_score and score >= threshold:
                highest_score = score
                best_match = cmd

        if best_match:
            logger.info(f"Fuzzy Match nemu: {best_match['intent']} (Score: {highest_score})")
            return best_match
        
        return None