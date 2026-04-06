from interfaces import IAudioPreprocessor, INeuralTuringMachine, IRecommendationDB

class MusicSystem:
    def __init__(self, preprocessor: IAudioPreprocessor, ntm: INeuralTuringMachine, db: IRecommendationDB):
        self._preprocessor = preprocessor
        self._ntm = ntm
        self._db = db

    def analyze(self, file_path: str) -> dict:
        if not file_path:
            raise ValueError("Файл не выбран")

        features = self._preprocessor.process(file_path)
        
        probabilities = self._ntm.predict_probabilities(features)
        
        top_genre = list(probabilities.keys())[0]

        recommendations = self._db.get_similar_tracks(top_genre)

        return {
            "probabilities": probabilities,
            "top_genre": top_genre,
            "recommendations": recommendations
        }