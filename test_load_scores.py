import pytest
from load_scores import load_scores


def test_valid_score(tmp_path):
    file = tmp_path / "scores.csv"
    file.write_text("이름,점수\n홍길동,90\n김철수,80\n", encoding="utf-8")

    kept, skipped = load_scores(file)

    assert kept == [("홍길동", 90), ("김철수", 80)]
    assert skipped == []


def test_header_only(tmp_path):
    file = tmp_path / "scores.csv"
    file.write_text("이름,점수\n", encoding="utf-8")

    kept, skipped = load_scores(file)

    assert kept == []
    assert skipped == []


def test_invalid_rows(tmp_path):
    file = tmp_path / "scores.csv"
    file.write_text(
        "이름,점수\n"
        "홍길동,90\n"
        "잘못된행\n"
        "김철수,80,추가\n"
        "이영희,\n"
        "박민수,abc\n"
        "최민수,101\n"
        ",70\n",
        encoding="utf-8"
    )

    kept, skipped = load_scores(file)

    assert kept == [("홍길동", 90)]
    assert len(skipped) == 6


def test_duplicate_names_are_kept(tmp_path):
    file = tmp_path / "scores.csv"
    file.write_text(
        "이름,점수\n"
        "홍길동,90\n"
        "홍길동,80\n",
        encoding="utf-8"
    )

    kept, skipped = load_scores(file)

    assert kept == [("홍길동", 90), ("홍길동", 80)]
    assert skipped == []


def test_missing_file():
    with pytest.raises(FileNotFoundError):
        load_scores("없는파일.csv")


def test_blank_line_is_ignored(tmp_path):
    file = tmp_path / "scores.csv"
    file.write_text("이름,점수\n\n홍길동,90\n", encoding="utf-8")

    kept, skipped = load_scores(file)

    assert kept == [("홍길동", 90)]
    assert skipped == []