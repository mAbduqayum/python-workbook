import pytest

try:
    from element_spelling import can_spell
except ImportError:
    can_spell = None

try:
    from element_spelling import spell_with_elements
except ImportError:
    spell_with_elements = None

ELEMENTS = {
    "H",
    "He",
    "Li",
    "Be",
    "B",
    "C",
    "N",
    "O",
    "F",
    "Ne",
    "Na",
    "Mg",
    "Al",
    "Si",
    "P",
    "S",
    "Cl",
    "Ar",
    "K",
    "Ca",
    "Sc",
    "Ti",
    "V",
    "Cr",
    "Mn",
    "Fe",
    "Co",
    "Ni",
    "Cu",
    "Zn",
    "Ga",
    "Ge",
    "As",
    "Se",
    "Br",
    "Kr",
    "Rb",
    "Sr",
    "Y",
    "Zr",
    "Nb",
    "Mo",
    "Tc",
    "Ru",
    "Rh",
    "Pd",
    "Ag",
    "Cd",
    "In",
    "Sn",
    "Sb",
    "Te",
    "I",
    "Xe",
    "Cs",
    "Ba",
    "La",
    "Ce",
    "Pr",
    "Nd",
    "Pm",
    "Sm",
    "Eu",
    "Gd",
    "Tb",
    "Dy",
    "Ho",
    "Er",
    "Tm",
    "Yb",
    "Lu",
    "Hf",
    "Ta",
    "W",
    "Re",
    "Os",
    "Ir",
    "Pt",
    "Au",
    "Hg",
    "Tl",
    "Pb",
    "Bi",
    "Po",
    "At",
    "Rn",
    "Fr",
    "Ra",
    "Ac",
    "Th",
    "Pa",
    "U",
    "Np",
    "Pu",
    "Am",
    "Cm",
    "Bk",
    "Cf",
    "Es",
    "Fm",
    "Md",
    "No",
    "Lr",
    "Rf",
    "Db",
    "Sg",
    "Bh",
    "Hs",
    "Mt",
    "Ds",
    "Rg",
    "Cn",
    "Nh",
    "Fl",
    "Mc",
    "Lv",
    "Ts",
    "Og",
}


@pytest.mark.skipif(can_spell is None, reason="can_spell not implemented")
class TestCanSpell:
    @pytest.mark.parametrize(
        "word, expected",
        [
            ("bacon", True),
            ("Bacon", True),
            ("beach", True),  # Be-Ac-H
            ("since", True),
            ("", True),
            ("h", True),
            ("he", True),
            ("no", True),
            ("yes", True),
            ("fun", True),
            ("xyz", False),
            ("hello", False),
        ],
    )
    def test_can_spell(self, word, expected):
        assert can_spell(word) == expected


@pytest.mark.skipif(
    spell_with_elements is None, reason="spell_with_elements not implemented"
)
class TestSpellWithElements:
    @pytest.mark.parametrize("word", ["bacon", "Bacon", "beach", "since", "fun", ""])
    def test_valid_spelling(self, word):
        result = spell_with_elements(word)
        assert isinstance(result, list)
        assert all(isinstance(symbol, str) and symbol in ELEMENTS for symbol in result)
        assert "".join(result).lower() == word.lower()

    @pytest.mark.parametrize("word", ["xyz", "hello", "quiz"])
    def test_impossible_word(self, word):
        assert spell_with_elements(word) is None
