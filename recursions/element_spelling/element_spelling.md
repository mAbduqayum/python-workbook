# Spelling with Element Symbols

Create recursive functions that determine whether a word can be spelled using chemical element symbols, and return one such spelling.

Element symbols are one or two letters (for example, `H`, `He`, `Li`, `Be`, `B`, `C`, `N`, `O`).

## Template

```python
ELEMENTS = {
    "H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne",
    "Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar", "K", "Ca",
    "Sc", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn",
    "Ga", "Ge", "As", "Se", "Br", "Kr", "Rb", "Sr", "Y", "Zr",
    "Nb", "Mo", "Tc", "Ru", "Rh", "Pd", "Ag", "Cd", "In", "Sn",
    "Sb", "Te", "I", "Xe", "Cs", "Ba", "La", "Ce", "Pr", "Nd",
    "Pm", "Sm", "Eu", "Gd", "Tb", "Dy", "Ho", "Er", "Tm", "Yb",
    "Lu", "Hf", "Ta", "W", "Re", "Os", "Ir", "Pt", "Au", "Hg",
    "Tl", "Pb", "Bi", "Po", "At", "Rn", "Fr", "Ra", "Ac", "Th",
    "Pa", "U", "Np", "Pu", "Am", "Cm", "Bk", "Cf", "Es", "Fm",
    "Md", "No", "Lr", "Rf", "Db", "Sg", "Bh", "Hs", "Mt", "Ds",
    "Rg", "Cn", "Nh", "Fl", "Mc", "Lv", "Ts", "Og"
}


def can_spell(word: str) -> bool:
    pass


def spell_with_elements(word: str) -> list[str] | None:
    """Return a list of element symbols that spell the word, or None if impossible."""
    pass


if __name__ == "__main__":
    print(can_spell("bacon"))            # True (B-Ac-O-N)
    print(spell_with_elements("beach"))  # ['Be', 'Ac', 'H']
```

## Note

- Matching is case-insensitive
- An empty string `""` counts as spellable: `can_spell("")` returns `True` and `spell_with_elements("")` returns `[]`
- `spell_with_elements` returns symbols with their standard capitalization from `ELEMENTS` (or `None` if the word cannot be spelled)
- If a word has multiple valid spellings (such as `"bacon"`: `['B', 'Ac', 'O', 'N']`, `['Ba', 'C', 'O', 'N']`, or `['Ba', 'Co', 'N']`), any valid spelling is accepted
