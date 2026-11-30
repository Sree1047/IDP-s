"""POJO-style models for the reqres.in payloads and responses."""
from dataclasses import dataclass, field, asdict
from typing import List


@dataclass
class User:
    id: int
    email: str
    first_name: str
    last_name: str
    avatar: str = ""


@dataclass
class UsersPage:
    page: int
    per_page: int
    total: int
    total_pages: int
    data: List[User] = field(default_factory=list)

    @classmethod
    def from_json(cls, body):
        users = [User(**{k: u.get(k) for k in ("id", "email", "first_name", "last_name", "avatar") if k in u})
                 for u in body.get("data", [])]
        return cls(body["page"], body["per_page"], body["total"], body["total_pages"], users)


@dataclass
class CreateUserRequest:
    first_name: str
    last_name: str

    def to_json(self):
        return asdict(self)


@dataclass
class CreateUserResponse:
    first_name: str
    last_name: str
    id: str
    createdAt: str

    @classmethod
    def from_json(cls, body):
        return cls(body.get("first_name"), body.get("last_name"), str(body["id"]), body.get("createdAt"))
