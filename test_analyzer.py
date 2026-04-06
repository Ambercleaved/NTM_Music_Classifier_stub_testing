import pytest
from unittest.mock import Mock
from interfaces import IAudioPreprocessor, INeuralTuringMachine, IRecommendationDB
from analyzer import MusicSystem

@pytest.fixture
def mocks():
    """Фикстура создает заглушки для всех трех зависимостей."""
    mock_preprocessor = Mock(spec=IAudioPreprocessor)
    mock_ntm = Mock(spec=INeuralTuringMachine)
    mock_db = Mock(spec=IRecommendationDB)
    return mock_preprocessor, mock_ntm, mock_db

def test_analyze_success(mocks):
    mock_preprocessor, mock_ntm, mock_db = mocks
    
    mock_preprocessor.process.return_value = [0.1, 0.5, 0.9]
    mock_ntm.predict_probabilities.return_value = {"Rock": 85.0, "Jazz": 15.0}
    mock_db.get_similar_tracks.return_value = ["Rock Track 1", "Rock Track 2"]
    
    system = MusicSystem(mock_preprocessor, mock_ntm, mock_db)
    
    result = system.analyze("test_track.mp3")
    
    assert result["top_genre"] == "Rock"
    assert result["probabilities"]["Rock"] == 85.0
    assert len(result["recommendations"]) == 2
    assert result["recommendations"][0] == "Rock Track 1"
    
    mock_preprocessor.process.assert_called_once_with("test_track.mp3")
    mock_ntm.predict_probabilities.assert_called_once_with([0.1, 0.5, 0.9])
    mock_db.get_similar_tracks.assert_called_once_with("Rock")

def test_analyze_empty_file(mocks):
    mock_preprocessor, mock_ntm, mock_db = mocks
    system = MusicSystem(mock_preprocessor, mock_ntm, mock_db)
    
    with pytest.raises(ValueError, match="Файл не выбран"):
        system.analyze("")
        
    mock_preprocessor.process.assert_not_called()
    mock_ntm.predict_probabilities.assert_not_called()

def test_analyze_preprocessor_exception(mocks):
    mock_preprocessor, mock_ntm, mock_db = mocks
    
    mock_preprocessor.process.side_effect = Exception("Сбой чтения файла")
    system = MusicSystem(mock_preprocessor, mock_ntm, mock_db)
    
    with pytest.raises(Exception, match="Сбой чтения файла"):
        system.analyze("corrupted.mp3")
        
    mock_ntm.predict_probabilities.assert_not_called()