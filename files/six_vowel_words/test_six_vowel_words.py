import pytest

try:
    from six_vowel_words import six_vowel_words
except ImportError:
    six_vowel_words = None

pytestmark = pytest.mark.skipif(
    six_vowel_words is None, reason="six_vowel_words not implemented"
)


class TestSixVowelWords:
    def test_facetiously(self, tmp_path):
        test_file = tmp_path / "words.txt"
        test_file.write_text("facetiously\n")

        result = six_vowel_words(str(test_file))

        assert result == ["facetiously"]

    def test_abstentiously(self, tmp_path):
        test_file = tmp_path / "words.txt"
        test_file.write_text("abstentiously\n")

        result = six_vowel_words(str(test_file))

        assert result == ["abstentiously"]

    def test_multiple_valid_words(self, tmp_path):
        test_file = tmp_path / "words.txt"
        test_file.write_text("facetiously\nabstentiously\nabstemiously\n")

        result = six_vowel_words(str(test_file))

        assert result == ["facetiously", "abstentiously", "abstemiously"]

    def test_mixed_valid_and_invalid(self, tmp_path):
        test_file = tmp_path / "words.txt"
        test_file.write_text("facetiously\nhello\nworld\n")

        result = six_vowel_words(str(test_file))

        assert result == ["facetiously"]

    def test_no_valid_words(self, tmp_path):
        test_file = tmp_path / "words.txt"
        test_file.write_text("hello\nworld\npython\n")

        result = six_vowel_words(str(test_file))

        assert result == []

    def test_case_insensitive(self, tmp_path):
        test_file = tmp_path / "words.txt"
        test_file.write_text("FacEtIoUsLy\n")

        result = six_vowel_words(str(test_file))

        assert result == ["FacEtIoUsLy"]

    def test_empty_file(self, tmp_path):
        test_file = tmp_path / "words.txt"
        test_file.write_text("")

        result = six_vowel_words(str(test_file))

        assert result == []

    def test_vowels_out_of_order(self, tmp_path):
        test_file = tmp_path / "words.txt"
        test_file.write_text("eiaouy\n")

        result = six_vowel_words(str(test_file))

        assert result == []

    def test_duplicate_vowels_rejected(self, tmp_path):
        test_file = tmp_path / "words.txt"
        test_file.write_text("adventitiously\naaeiouy\naeeiouy\nfacetiouslyy\n")

        result = six_vowel_words(str(test_file))

        assert result == []

    def test_extra_vowel_before_or_after_rejected(self, tmp_path):
        test_file = tmp_path / "words.txt"
        test_file.write_text("unfacetiously\nfacetiouslya\nfacetiously\n")

        result = six_vowel_words(str(test_file))

        assert result == ["facetiously"]
