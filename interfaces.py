from abc import ABC, abstractmethod
from typing import List, Dict

class IAudioPreprocessor(ABC):
    """Интерфейс для предобработки аудио перед классификацией"""
    @abstractmethod
    def process(self, file_path: str) -> List[float]:
        pass

class INeuralTuringMachine(ABC):
    """Интерфейс для NTM. Теперь возвращает вероятности жанров"""
    @abstractmethod
    def predict_probabilities(self, features: List[float]) -> Dict[str, float]:
        pass

class IRecommendationDB(ABC):
    """Интерфейс для работы с БД"""
    @abstractmethod
    def get_similar_tracks(self, top_genre: str) -> List[str]:
        pass