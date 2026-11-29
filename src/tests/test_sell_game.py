from src.user import User
from src.game import Game
from src.backend import sellGame

def testSellGameLoggedIn():
    """
    Test that selling a game requires a logged-in user
    """
    games = []

    result = sellGame(None, games, "New Game", 20.00)

    assert result is False
    assert len(games) == 0

def testSellGameAccountManager():
    """
    Test that account managers cannot sell games
    """
    manager = User("manageruser", "AM", 100.00)
    games = []

    result = sellGame(manager, games, "New Game", 20.00)

    assert result is False
    assert len(games) == 0

def testSellGameBuyStandard():
    """
    Test that a standard buyer cannot sell games
    """
    buyer = User("buyeruser", "BS", 100.00)
    games = []

    result = sellGame(buyer, games, "New Game", 20.00)

    assert result is False
    assert len(games) == 0

def testSellGameEmptyName():
    """
    Test that selling a game with an empty name is rejected
    """
    seller = User("selleruser", "FS", 100.00)
    games = []

    result = sellGame(seller, games, "", 20.00)

    assert result is False
    assert len(games) == 0

def testSellGameExceedNameLength():
    """
    Test that selling a game with a name exceeding 25 characters is rejected
    """
    seller = User("selleruser", "FS", 100.00)
    games = []

    long_name = "A" * 27  # 27 characters
    result = sellGame(seller, games, long_name, 20.00)

    assert result is False
    assert len(games) == 0

def testSellGameNegativePrice():
    """ 
    Test that selling a game with a negative price is rejected
    """
    seller = User("selleruser", "FS", 100.00)
    games = []      

    result = sellGame(seller, games, "New Game", -10.00)

    assert result is False
    assert len(games) == 0