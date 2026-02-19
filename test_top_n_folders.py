import top_n_folders
import pytest

def test_get_team_id():
    # Test with a valid team name
    team_name = "Default"
    expected_team_id = 112970
    assert top_n_folders.get_team_id(team_name) == expected_team_id

    # Test with an invalid team name
    invalid_team_name = "Invalid Team detector voter welcome"
    with pytest.raises(SystemExit):
        top_n_folders.get_team_id(invalid_team_name)

def test_get_team_users():
    # Test with a valid team ID and top_n
    team_id = 223518
    top_n = 5
    team_users = top_n_folders.get_team_users(team_id, top_n)
    assert team_users[0] == top_n
    assert len(team_users[1]) == top_n

    # Test with an invalid team ID
    invalid_team_id = -1
    with pytest.raises(SystemExit):
        top_n_folders.get_team_users(invalid_team_id, top_n)


def test_display_users(capsys):
    # Test with a valid list of team users
    team_users = [
        {"name": "User1", "score": 1000, "wus": 100},
    ]
    top_n_folders.display_users(team_users)
    captured = capsys.readouterr()
    assert captured.out == "1. User1 - 1,000 points - 100 work units\n"

    # Test with an empty list of team users
    empty_team_users = []
    top_n_folders.display_users(empty_team_users)
    captured = capsys.readouterr()
    assert captured.out == ""
