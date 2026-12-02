from src.user import User
from src.backend import deleteUser, findUser

def testDeleteUser_NotLoggedIn():
    """
    Test that you cannot delete a user if the current user is not logged in
    """
    existing_user = User("existinguser", "FS", 0.00)
    users = [existing_user]
        
    result = deleteUser(None, users, "existinguser")

    assert result is False
    assert findUser(users, "existinguser") is not None

def testDeleteUser_AdminOrAccountManager():
    """
    Test that an AA and AM account types can create a user
    AA: Admin
    AM: Account Manager
    """
    # Admin
    current_user = User("admin", "AA", 0.00)
    existing_user = User("existinguser", "FS", 0.00)
    users = [current_user, existing_user]
        
    result = deleteUser(current_user, users, "existinguser")

    assert result is True
    assert findUser(users, "existinguser") is None

    # Account Manager
    current_user = User("accountmanager", "AM", 0.00)
    existing_user = User("existinguser", "FS", 0.00)
    users = [current_user, existing_user]
        
    result = deleteUser(current_user, users, "existinguser")

    assert result is True
    assert findUser(users, "existinguser") is None

def testDeleteUser_NotAdminOrAccountManager():
    """
    Tests that all types of non-admin non-account managers cannot delete users
    """
    # Full Standard
    current_user = User("standard", "FS", 0.00)
    existing_user = User("existinguser", "FS", 0.00)
    users = [current_user, existing_user]
        
    result = deleteUser(current_user, users, "existinguser")

    assert result is False
    assert findUser(users, "existinguser") is not None

    # Buy Standard
    current_user = User("standard", "BS", 0.00)
    existing_user = User("existinguser", "FS", 0.00)
    users = [current_user, existing_user]
        
    result = deleteUser(current_user, users, "existinguser")

    assert result is False
    assert findUser(users, "existinguser") is not None

    # Sell Standard
    current_user = User("standard", "SS", 0.00)
    existing_user = User("existinguser", "FS", 0.00)
    users = [current_user, existing_user]
        
    result = deleteUser(current_user, users, "existinguser")

    assert result is False
    assert findUser(users, "existinguser") is not None

def testDeleteUser_DeleteNothing():
    """
    Test that deleting a nonexistent user returns a failure 
    """
    current_user = User("accountmanager", "AM", 0.00)
    users = [current_user]
        
    result = deleteUser(current_user, users, "existinguser")

    assert result is False

def testDeleteUser_DeleteSelf():
    """
    Test that a user cannot delete themselves
    """
    current_user = User("accountmanager", "AM", 0.00)
    users = [current_user]
        
    result = deleteUser(current_user, users, "accountmanager")

    assert result is False
    assert findUser(users, "accountmanager") is not None

def testDeleteUser_AMDeletesAA():
    """
    Test that an account manager cannot delete an admin
    """
    current_user = User("accountmanager", "AM", 0.00)
    existing_user = User("admin", "AA", 0.00)
    users = [current_user, existing_user]
        
    result = deleteUser(current_user, users, "admin")

    assert result is False
    assert findUser(users, "admin") is not None