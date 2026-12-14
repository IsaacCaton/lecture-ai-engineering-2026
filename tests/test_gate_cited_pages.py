import pytest

from app.gate import check_answer


@pytest.mark.parametrize(
    ("answer", "retrieved", "passed"),
    [
        ("第2回・PDF p.52", {(2, 52)}, True),
        ("第2回・PDF p.99", {(2, 52)}, False),
        ("第2回・PDF p.51, p.52", {(2, 51), (2, 52)}, True),
        ("第2回・PDF p.51, p.52", {(2, 51)}, False),
        ("第3回・PDF p.52", {(2, 52)}, False),
        ("根拠は示せません。", {(2, 52)}, False),
    ],
)
def test_requires_every_cited_page_to_have_been_retrieved(answer, retrieved, passed):
    result = check_answer(answer, ["search_materials"], [], 2, retrieved)
    assert result["citation_pages_retrieved"] is passed
