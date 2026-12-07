from datetime import date
from pathlib import Path

import pytest

from config.config import Config, load_config


def write_config(directory: Path, content: str) -> Path:
    path = directory / "config.toml"
    path.write_text(content, encoding="utf-8")
    return path


@pytest.mark.parametrize("user_name", ["Ada Lovelace", "Grace Hopper"])
def test_load_config_returns_the_user_name_written_in_the_file(tmp_path, user_name):
    # Arrange
    path = write_config(tmp_path, f'[user]\nname = "{user_name}"\n')

    # Act
    config = load_config(path)

    # Assert
    assert config.user_name == user_name


def test_load_config_with_missing_file_raises_file_not_found_error(tmp_path):
    # Arrange
    path = tmp_path / "config.toml"

    # Act / Assert
    with pytest.raises(FileNotFoundError):
        load_config(path)


@pytest.mark.parametrize(
    "content", ["", "[user]\n"], ids=["no_user_table", "no_name_key"]
)
def test_load_config_without_user_name_raises_value_error(tmp_path, content):
    # Arrange
    path = write_config(tmp_path, content)

    # Act / Assert
    with pytest.raises(ValueError):
        load_config(path)


@pytest.mark.parametrize("user_name", ["", "   "], ids=["empty", "blank"])
def test_load_config_with_invalid_user_name_raises_value_error(tmp_path, user_name):
    # Arrange
    path = write_config(tmp_path, f'[user]\nname = "{user_name}"\n')

    # Act / Assert
    with pytest.raises(ValueError):
        load_config(path)


@pytest.mark.parametrize("user_name", ["", "   "], ids=["empty", "blank"])
def test_config_with_invalid_user_name_raises_value_error(user_name):
    # Act / Assert
    with pytest.raises(ValueError):
        Config(user_name=user_name)


@pytest.mark.parametrize(
    "value",
    ["42", "true", "1979-05-27", "[1, 2]", "{ first = 1 }"],
    ids=["integer", "boolean", "date", "array", "table"],
)
def test_load_config_with_non_string_user_name_raises_type_error(tmp_path, value):
    # Arrange
    path = write_config(tmp_path, f"[user]\nname = {value}\n")

    # Act / Assert
    with pytest.raises(TypeError):
        load_config(path)


@pytest.mark.parametrize(
    "user_name",
    [None, 42, True, date(1979, 5, 27), ["Ada"], {"first": "Ada"}],
    ids=["none", "integer", "boolean", "date", "list", "dict"],
)
def test_config_with_non_string_user_name_raises_type_error(user_name):
    # Act / Assert
    with pytest.raises(TypeError):
        Config(user_name=user_name)
