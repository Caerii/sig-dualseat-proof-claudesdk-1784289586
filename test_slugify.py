from slugify import slugify


def test_basic():
    assert slugify("Hello World!") == "hello-world"


def test_spaces_to_hyphens():
    assert slugify("this is a test") == "this-is-a-test"


def test_lowercase():
    assert slugify("UPPER CASE") == "upper-case"


def test_strip_punctuation():
    assert slugify("Wow!!! Really?? Yes.") == "wow-really-yes"


def test_collapses_multiple_spaces_and_hyphens():
    assert slugify("too   many---spaces") == "too-many-spaces"


def test_trims_leading_trailing():
    assert slugify("  --Trim Me--  ") == "trim-me"
