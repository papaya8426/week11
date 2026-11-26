import pytest
from load_scores import load_scores


def test_normal_data(tmp_path):
    file = tmp_path / "normal.csv"
    file.write_text("이름,점수\n홍길동,90\n김철수,80\n", encoding="utf-8")

    kept, skipped = load_scores(file)

    assert kept == [("홍길동", 90), ("김철수", 80)]
    assert skipped == []


def test_boundary_scores(tmp_path):
    file = tmp_path / "boundary.csv"
    file.write_text("이름,점수\n홍길동,0\n김철수,100\n", encoding="utf-8")

    kept, skipped = load_scores(file)

    assert kept == [("홍길동", 0), ("김철수", 100)]
    assert skipped == []


def test_out_of_range_scores(tmp_path):
    file = tmp_path / "range.csv"
    file.write_text("이름,점수\n홍길동,-1\n김철수,101\n", encoding="utf-8")

    kept, skipped = load_scores(file)

    assert kept == []
    assert len(skipped) == 2


def test_empty_name_and_score(tmp_path):
    file = tmp_path / "empty.csv"
    file.write_text("이름,점수\n,90\n홍길동,\n", encoding="utf-8")

    kept, skipped = load_scores(file)

    assert kept == []
    assert len(skipped) == 2


def test_non_integer_score(tmp_path):
    file = tmp_path / "text.csv"
    file.write_text("이름,점수\n홍길동,abc\n", encoding="utf-8")

    kept, skipped = load_scores(file)

    assert kept == []
    assert len(skipped) == 1


def test_wrong_column_count(tmp_path):
    file = tmp_path / "columns.csv"
    file.write_text("이름,점수\n홍길동,90,추가\n", encoding="utf-8")

    kept, skipped = load_scores(file)

    assert kept == []
    assert len(skipped) == 1


def test_duplicate_names(tmp_path):
    file = tmp_path / "duplicate.csv"
    file.write_text("이름,점수\n홍길동,90\n홍길동,80\n", encoding="utf-8")

    kept, skipped = load_scores(file)

    assert kept == [("홍길동", 90), ("홍길동", 80)]
    assert skipped == []


def test_file_not_found():
    with pytest.raises(FileNotFoundError):
        load_scores("없는파일.csv")