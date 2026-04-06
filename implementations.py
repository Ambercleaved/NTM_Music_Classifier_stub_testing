import time
import random
from typing import List, Dict
from interfaces import IAudioPreprocessor, INeuralTuringMachine, IRecommendationDB

class StubPreprocessor(IAudioPreprocessor):
    def process(self, file_path: str) -> List[float]:
        time.sleep(0.5) 
        return [random.random() for _ in range(5)]

class StubNTM(INeuralTuringMachine):
    def predict_probabilities(self, features: List[float]) -> Dict[str, float]:
        time.sleep(1) 
        genres = ["Rock", "Jazz", "Classical", "Electronic", "Hip-Hop"]
        weights = [random.random() for _ in genres]
        total = sum(weights)
        
        result = {genres[i]: round((weights[i] / total) * 100, 1) for i in range(len(genres))}
        return dict(sorted(result.items(), key=lambda item: item[1], reverse=True))

class StubDatabase(IRecommendationDB):
    def __init__(self):
        self.db = {
            "Rock": ["Led Zeppelin - Whole Lotta Love", "AC/DC - Back In Black", "Nirvana - Smells Like Teen Spirit"],
            "Jazz": ["Miles Davis - So What", "Dave Brubeck - Take Five", "John Coltrane - Giant Steps"],
            "Classical": ["Mozart - Requiem", "Beethoven - Symphony No. 9", "Bach - Toccata and Fugue"],
            "Electronic": ["Daft Punk - Stardust", "Kraftwerk - The Model", "Prodigy - Smack My Bitch Up"],
            "Hip-Hop": ["Wu-Tang Clan - C.R.E.A.M.", "Tupac - Changes", "Eminem - Lose Yourself"]
        }

    def get_similar_tracks(self, top_genre: str) -> List[str]:
        time.sleep(0.3) 
        return self.db.get(top_genre, ["Нет рекомендаций"])