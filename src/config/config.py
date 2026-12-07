import tomllib
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Config:
    user_name: str

    def __post_init__(self) -> None:
        if not isinstance(self.user_name, str):
            raise TypeError(
                f"user_name must be a string, got {type(self.user_name).__name__}"
            )
        if not self.user_name.strip():
            raise ValueError("user_name must not be blank")


def load_config(path: Path) -> Config:
    with path.open("rb") as file:
        data = tomllib.load(file)
    try:
        user_name = data["user"]["name"]
    except KeyError as error:
        raise ValueError(f"{path}: missing 'name' in [user] table") from error
    if not isinstance(user_name, str):
        raise TypeError(
            f"{path}: 'name' in [user] table must be a string, "
            f"got {type(user_name).__name__}"
        )
    if not user_name.strip():
        raise ValueError(f"{path}: 'name' in [user] table must not be blank")
    return Config(user_name=user_name)
