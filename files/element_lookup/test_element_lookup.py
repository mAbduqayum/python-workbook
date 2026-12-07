import pytest

try:
    from element_lookup import load_elements
except ImportError:
    load_elements = None

try:
    from element_lookup import lookup_element
except ImportError:
    lookup_element = None


@pytest.mark.skipif(load_elements is None, reason="load_elements not implemented")
class TestLoadElements:
    def test_load_simple(self, tmp_path):
        test_file = tmp_path / "elements.txt"
        test_file.write_text("1 H Hydrogen\n2 He Helium\n")

        result = load_elements(str(test_file))

        assert "by_number" in result
        assert "by_symbol" in result
        assert "by_name" in result
        assert result["by_number"]["1"] == "Hydrogen"
        assert result["by_symbol"]["h"] == "Hydrogen"
        assert result["by_name"]["hydrogen"] == "Hydrogen"

    def test_load_multiple_elements(self, tmp_path):
        test_file = tmp_path / "elements.txt"
        test_file.write_text("1 H Hydrogen\n6 C Carbon\n8 O Oxygen\n")

        result = load_elements(str(test_file))

        assert len(result["by_number"]) == 3
        assert result["by_number"]["6"] == "Carbon"
        assert result["by_symbol"]["o"] == "Oxygen"

    def test_empty_file(self, tmp_path):
        test_file = tmp_path / "elements.txt"
        test_file.write_text("")

        result = load_elements(str(test_file))

        assert result["by_number"] == {}
        assert result["by_symbol"] == {}
        assert result["by_name"] == {}


@pytest.mark.skipif(lookup_element is None, reason="lookup_element not implemented")
class TestLookupElement:
    def test_lookup_by_number(self):
        elements = {
            "by_number": {"1": "Hydrogen"},
            "by_symbol": {"h": "Hydrogen"},
            "by_name": {"hydrogen": "Hydrogen"},
        }

        result = lookup_element(elements, "1")

        assert result == "Hydrogen"

    def test_lookup_by_symbol(self):
        elements = {
            "by_number": {"2": "Helium"},
            "by_symbol": {"he": "Helium"},
            "by_name": {"helium": "Helium"},
        }

        result = lookup_element(elements, "He")

        assert result == "Helium"

    def test_lookup_by_symbol_case_insensitive(self):
        elements = {
            "by_number": {"2": "Helium"},
            "by_symbol": {"he": "Helium"},
            "by_name": {"helium": "Helium"},
        }

        result = lookup_element(elements, "he")

        assert result == "Helium"

    def test_lookup_by_name(self):
        elements = {
            "by_number": {"6": "Carbon"},
            "by_symbol": {"c": "Carbon"},
            "by_name": {"carbon": "Carbon"},
        }

        result = lookup_element(elements, "Carbon")

        assert result == "Carbon"

    def test_lookup_by_name_case_insensitive(self):
        elements = {
            "by_number": {"6": "Carbon"},
            "by_symbol": {"c": "Carbon"},
            "by_name": {"carbon": "Carbon"},
        }

        result = lookup_element(elements, "carbon")

        assert result == "Carbon"

    def test_lookup_not_found(self):
        elements = {
            "by_number": {"1": "Hydrogen"},
            "by_symbol": {"h": "Hydrogen"},
            "by_name": {"hydrogen": "Hydrogen"},
        }

        result = lookup_element(elements, "99")

        assert result is None

    def test_lookup_multiple_elements(self):
        elements = {
            "by_number": {"1": "Hydrogen", "2": "Helium", "6": "Carbon"},
            "by_symbol": {"h": "Hydrogen", "he": "Helium", "c": "Carbon"},
            "by_name": {"hydrogen": "Hydrogen", "helium": "Helium", "carbon": "Carbon"},
        }

        assert lookup_element(elements, "1") == "Hydrogen"
        assert lookup_element(elements, "He") == "Helium"
        assert lookup_element(elements, "carbon") == "Carbon"
