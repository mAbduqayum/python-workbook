import pytest

try:
    from deck_operations import create_deck
except ImportError:
    create_deck = None

try:
    from deck_operations import shuffle_deck
except ImportError:
    shuffle_deck = None


@pytest.mark.skipif(create_deck is None, reason="create_deck function not implemented")
def test_create_deck():
    deck = create_deck()
    assert len(deck) == 52
    assert "2H" in deck
    assert "AS" in deck
    assert "KD" in deck
    assert len(set(deck)) == 52


@pytest.mark.skipif(
    shuffle_deck is None, reason="shuffle_deck function not implemented"
)
def test_shuffle_deck():
    ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
    suits = ["H", "D", "C", "S"]
    deck = [rank + suit for suit in suits for rank in ranks]
    original = deck.copy()

    shuffled = shuffle_deck(deck)
    shuffled2 = shuffle_deck(deck)

    assert len(shuffled) == 52
    assert set(shuffled) == set(original)
    assert shuffled is not deck, "shuffle_deck should return a new list"
    assert deck == original, "The original deck should not be modified"
    assert shuffled != original or shuffled2 != original, "Deck was not shuffled"
    assert shuffled != shuffled2, "Shuffling twice should not repeat the same order"
