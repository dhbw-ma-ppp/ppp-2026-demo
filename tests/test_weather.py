from weather import load_weather

SAMPLE = """STATIONS_ID;MESS_DATUM;  TXK;  RSK;eor
5906;20030801;  31.8;   0.0;eor
5906;20030802;-999;-999;eor
"""


def test_columns_and_year(tmp_path):
    path = tmp_path / "sample.txt"
    path.write_text(SAMPLE)
    weather = load_weather(path)
    assert list(weather.columns) == ["date", "max_temp", "rain", "year"]
    assert list(weather["year"]) == [2003, 2003]


def test_missing_becomes_nan(tmp_path):
    path = tmp_path / "sample.txt"
    path.write_text(SAMPLE)
    weather = load_weather(path)
    assert weather["max_temp"][0] == 31.8
    assert weather["max_temp"].isna().sum() == 1
    assert weather["rain"].isna().sum() == 1
