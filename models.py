from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

@dataclass
class User:
    username: str
    email: str
    password_hash: str
    role: str = "member"
    avatar: Optional[str] = None
    is_active: bool = True
    created_at: float = field(default_factory=lambda: datetime.utcnow().timestamp())
    updated_at: Optional[float] = None


@dataclass
class Project:
    name: str
    description: str = ""
    owner_id: str  # MongoDB _id as str
    status: str = "active"
    created_at: float = field(default_factory=lambda: datetime.utcnow().timestamp())
    updated_at: Optional[float] = None


@dataclass
class Task:
    title: str
    description: str = ""
    project_id: str
    assignee_id: Optional[str] = None
    creator_id: str
    status: str = "todo"
    priority: str = "medium"
    due_date: Optional[str] = None
    attachment: Optional[str] = None
    created_at: float = field(default_factory=lambda: datetime.utcnow().timestamp())
    updated_at: Optional[float] = None


@dataclass
class Comment:
    task_id: str
    user_id: str
    body: str
    created_at: float = field(default_factory=lambda: datetime.utcnow().timestamp())


@dataclass
class Notification:
    user_id: Optional[str] = None
    type: str = "info"
    recipient: str = ""
    subject: str = ""
    body: Optional[str] = None
    status: str = "pending"
    error: Optional[str] = None
    created_at: float = field(default_factory=lambda: datetime.utcnow().timestamp())