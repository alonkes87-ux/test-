"""Data models for the product launch agent."""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional
import json
from pathlib import Path


class SubmissionStatus(Enum):
    """Status of a platform submission."""
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    SUBMITTED = "submitted"
    APPROVED = "approved"
    REJECTED = "rejected"
    SCHEDULED = "scheduled"


@dataclass
class ProductInfo:
    """Information about the product to be launched."""
    name: str
    tagline: str
    description: str
    website_url: str
    logo_path: Optional[str] = None
    screenshots: list[str] = field(default_factory=list)
    categories: list[str] = field(default_factory=list)
    pricing_model: str = "free"
    features: list[str] = field(default_factory=list)
    tech_stack: list[str] = field(default_factory=list)
    github_url: Optional[str] = None
    demo_url: Optional[str] = None
    maker_name: str = ""
    maker_email: str = ""
    maker_twitter: Optional[str] = None
    is_ai_product: bool = False
    is_open_source: bool = False
    competitors: list[str] = field(default_factory=list)
    launch_date: Optional[str] = None
    first_comment: Optional[str] = None

    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return {
            "name": self.name,
            "tagline": self.tagline,
            "description": self.description,
            "website_url": self.website_url,
            "logo_path": self.logo_path,
            "screenshots": self.screenshots,
            "categories": self.categories,
            "pricing_model": self.pricing_model,
            "features": self.features,
            "tech_stack": self.tech_stack,
            "github_url": self.github_url,
            "demo_url": self.demo_url,
            "maker_name": self.maker_name,
            "maker_email": self.maker_email,
            "maker_twitter": self.maker_twitter,
            "is_ai_product": self.is_ai_product,
            "is_open_source": self.is_open_source,
            "competitors": self.competitors,
            "launch_date": self.launch_date,
            "first_comment": self.first_comment,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "ProductInfo":
        """Create from dictionary."""
        return cls(**data)


@dataclass
class SubmissionRecord:
    """Record of a submission to a platform."""
    platform_name: str
    status: SubmissionStatus
    submitted_at: Optional[datetime] = None
    approved_at: Optional[datetime] = None
    notes: str = ""
    submission_url: Optional[str] = None
    listing_url: Optional[str] = None

    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return {
            "platform_name": self.platform_name,
            "status": self.status.value,
            "submitted_at": self.submitted_at.isoformat() if self.submitted_at else None,
            "approved_at": self.approved_at.isoformat() if self.approved_at else None,
            "notes": self.notes,
            "submission_url": self.submission_url,
            "listing_url": self.listing_url,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "SubmissionRecord":
        """Create from dictionary."""
        return cls(
            platform_name=data["platform_name"],
            status=SubmissionStatus(data["status"]),
            submitted_at=datetime.fromisoformat(data["submitted_at"]) if data.get("submitted_at") else None,
            approved_at=datetime.fromisoformat(data["approved_at"]) if data.get("approved_at") else None,
            notes=data.get("notes", ""),
            submission_url=data.get("submission_url"),
            listing_url=data.get("listing_url"),
        )


@dataclass
class LaunchCampaign:
    """A complete launch campaign tracking all submissions."""
    product: ProductInfo
    submissions: dict[str, SubmissionRecord] = field(default_factory=dict)
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)

    def get_submission(self, platform_name: str) -> Optional[SubmissionRecord]:
        """Get submission record for a platform."""
        return self.submissions.get(platform_name)

    def update_submission(self, record: SubmissionRecord) -> None:
        """Update or create a submission record."""
        self.submissions[record.platform_name] = record
        self.updated_at = datetime.now()

    def get_stats(self) -> dict:
        """Get submission statistics."""
        stats = {
            "total": len(self.submissions),
            "not_started": 0,
            "in_progress": 0,
            "submitted": 0,
            "approved": 0,
            "rejected": 0,
            "scheduled": 0,
        }
        for record in self.submissions.values():
            stats[record.status.value] += 1
        return stats

    def save(self, filepath: Path) -> None:
        """Save campaign to JSON file."""
        data = {
            "product": self.product.to_dict(),
            "submissions": {k: v.to_dict() for k, v in self.submissions.items()},
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }
        filepath.parent.mkdir(parents=True, exist_ok=True)
        with open(filepath, "w") as f:
            json.dump(data, f, indent=2)

    @classmethod
    def load(cls, filepath: Path) -> "LaunchCampaign":
        """Load campaign from JSON file."""
        with open(filepath) as f:
            data = json.load(f)

        campaign = cls(
            product=ProductInfo.from_dict(data["product"]),
            created_at=datetime.fromisoformat(data["created_at"]),
            updated_at=datetime.fromisoformat(data["updated_at"]),
        )
        for platform_name, record_data in data.get("submissions", {}).items():
            campaign.submissions[platform_name] = SubmissionRecord.from_dict(record_data)
        return campaign
