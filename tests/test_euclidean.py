from utils.distances import euclidean

def test_euclidean():
    # Temel senaryolar
    assert euclidean((0, 0), (0, 0)) == 0
    assert euclidean((0, 0), (3, 4)) == 5  # 3-4-5 üçgeni
    assert euclidean((0, 0), (1, 0)) == 1

    # Negatif değer senaryoları
    assert euclidean((0, 0), (-3, -4)) == 5
    assert euclidean((3, 4), (0, 0)) == 5
