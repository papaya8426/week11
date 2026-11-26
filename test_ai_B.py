import pytest
from load_scores import load_scores


def test_header_only(tmp_path):
    file = tmp_path / "header.csv"
    file.write_text("이름,점수\n", encoding="utf-8")

    kept, skipped = load_scores(file)

    assert kept == []
    assert skipped == []


def test_valid_scores(tmp_path):
    file = tmp_path / "valid.csv"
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


def test_duplicate_names(tmp_path):
    file = tmp_path / "duplicate.csv"
    file.write_text("이름,점수\n홍길동,90\n홍길동,80\n", encoding="utf-8")

    kept, skipped = load_scores(file)

    assert kept == [("홍길동", 90), ("홍길동", 80)]
    assert skipped == []


def test_missing_file():
    with pytest.raises(FileNotFoundError):
        load_scores("없는파일.csv")


def test_blank_line(tmp_path):
    file = tmp_path / "blank.csv"
    file.write_text("이름,점수\n\n홍길동,90\n", encoding="utf-8")

    kept, skipped = load_scores(file)

    assert kept == [("홍길동", 90)]
    assert skipped == []