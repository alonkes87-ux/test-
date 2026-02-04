"""Platform definitions for product launch directories."""

from dataclasses import dataclass
from enum import Enum
from typing import Optional


class SubmissionType(Enum):
    """Type of submission process for a platform."""
    FORM = "form"  # Direct form submission
    EMAIL = "email"  # Email-based submission
    ACCOUNT_REQUIRED = "account_required"  # Requires account creation first
    WAITLIST = "waitlist"  # Join waitlist first
    API = "api"  # Has API for submission


class PlatformCategory(Enum):
    """Category of the platform."""
    GENERAL = "general"
    AI_FOCUSED = "ai_focused"
    INDIE = "indie"
    SAAS = "saas"
    DEVELOPER = "developer"
    DIRECTORY = "directory"


@dataclass
class Platform:
    """Represents a product launch platform."""
    name: str
    website: str
    submit_url: Optional[str]
    submission_type: SubmissionType
    category: PlatformCategory
    priority: int  # 1-3, higher = more important
    notes: str
    requirements: list[str]
    tips: list[str]


PLATFORMS = [
    Platform(
        name="Product Hunt",
        website="https://www.producthunt.com",
        submit_url="https://www.producthunt.com/posts/new",
        submission_type=SubmissionType.ACCOUNT_REQUIRED,
        category=PlatformCategory.GENERAL,
        priority=3,
        notes="The most popular product launch platform. Best to launch on Tuesday-Thursday.",
        requirements=[
            "Account required (can use social login)",
            "Product logo (240x240 PNG)",
            "Gallery images (1270x760)",
            "Tagline (60 characters max)",
            "Description",
            "First comment prepared",
            "Maker profile setup",
        ],
        tips=[
            "Find a hunter with followers to hunt your product",
            "Prepare your community to support the launch",
            "Launch at 12:01 AM PST for maximum exposure",
            "Engage with every comment on launch day",
            "Share your launch story in the first comment",
        ],
    ),
    Platform(
        name="Uneed",
        website="https://www.uneed.best",
        submit_url="https://www.uneed.best/submit-a-tool",
        submission_type=SubmissionType.FORM,
        category=PlatformCategory.GENERAL,
        priority=3,
        notes="Growing platform with active community. Good for indie products.",
        requirements=[
            "Product name",
            "Website URL",
            "Description",
            "Category selection",
            "Logo image",
        ],
        tips=[
            "Write a compelling description highlighting unique value",
            "Choose the most relevant category",
            "Include social proof if available",
        ],
    ),
    Platform(
        name="LaunchIgniter",
        website="https://launchigniter.com",
        submit_url="https://launchigniter.com/submit",
        submission_type=SubmissionType.FORM,
        category=PlatformCategory.INDIE,
        priority=2,
        notes="Platform for launching and discovering new products.",
        requirements=[
            "Product name",
            "Website URL",
            "Short description",
            "Category",
            "Logo",
        ],
        tips=[
            "Focus on the problem you solve",
            "Keep description concise and impactful",
        ],
    ),
    Platform(
        name="Micro Launch",
        website="https://microlaunch.net",
        submit_url="https://microlaunch.net/submit",
        submission_type=SubmissionType.FORM,
        category=PlatformCategory.INDIE,
        priority=2,
        notes="Platform focused on micro-startups and indie products.",
        requirements=[
            "Product name",
            "URL",
            "Tagline",
            "Description",
            "Maker info",
        ],
        tips=[
            "Highlight your indie/bootstrapped story",
            "Be authentic about your journey",
        ],
    ),
    Platform(
        name="Foundrlist",
        website="https://www.foundrlist.com",
        submit_url="https://www.foundrlist.com/submit",
        submission_type=SubmissionType.FORM,
        category=PlatformCategory.DIRECTORY,
        priority=2,
        notes="Directory for founders and their products.",
        requirements=[
            "Product details",
            "Founder information",
            "Website URL",
            "Description",
        ],
        tips=[
            "Include founder story",
            "Highlight traction metrics if available",
        ],
    ),
    Platform(
        name="Indie Hackers",
        website="https://www.indiehackers.com",
        submit_url="https://www.indiehackers.com/products/new",
        submission_type=SubmissionType.ACCOUNT_REQUIRED,
        category=PlatformCategory.INDIE,
        priority=2,
        notes="Community of indie makers. Great for building in public.",
        requirements=[
            "Account required",
            "Product name and URL",
            "Revenue info (optional but recommended)",
            "Description",
            "Tech stack",
        ],
        tips=[
            "Share your revenue numbers to build trust",
            "Engage with the community regularly",
            "Post milestones and updates",
            "Answer questions from other founders",
        ],
    ),
    Platform(
        name="LaunchDirectories",
        website="https://launchdirectories.com",
        submit_url="https://launchdirectories.com/submit",
        submission_type=SubmissionType.FORM,
        category=PlatformCategory.DIRECTORY,
        priority=2,
        notes="Meta-directory for finding launch platforms.",
        requirements=[
            "Product name",
            "URL",
            "Description",
            "Category",
        ],
        tips=[
            "Good for discovery by other launchers",
        ],
    ),
    Platform(
        name="SaaSHub",
        website="https://www.saashub.com",
        submit_url="https://www.saashub.com/submit",
        submission_type=SubmissionType.FORM,
        category=PlatformCategory.SAAS,
        priority=2,
        notes="Software alternatives and comparisons platform.",
        requirements=[
            "Product name",
            "Website URL",
            "Category",
            "Description",
            "Pricing info",
            "Features list",
            "Alternative to (competitor products)",
        ],
        tips=[
            "List which products yours is an alternative to",
            "Be thorough with feature descriptions",
            "Include accurate pricing information",
        ],
    ),
    Platform(
        name="AI Launch",
        website="https://www.ailaunch.ai",
        submit_url="https://www.ailaunch.ai/submit",
        submission_type=SubmissionType.FORM,
        category=PlatformCategory.AI_FOCUSED,
        priority=1,
        notes="Platform specifically for AI products and tools.",
        requirements=[
            "Product name",
            "URL",
            "AI capabilities description",
            "Use cases",
            "Logo",
        ],
        tips=[
            "Emphasize AI/ML capabilities",
            "Describe specific use cases",
            "Only submit if your product has AI features",
        ],
    ),
    Platform(
        name="AI Tools Online",
        website="https://www.ai-tools-online.com",
        submit_url="https://www.ai-tools-online.com/submit",
        submission_type=SubmissionType.FORM,
        category=PlatformCategory.AI_FOCUSED,
        priority=1,
        notes="Directory of AI tools and applications.",
        requirements=[
            "Tool name",
            "Website",
            "Description",
            "AI category",
            "Pricing model",
        ],
        tips=[
            "Be specific about AI technology used",
            "Only submit AI-related products",
        ],
    ),
    Platform(
        name="BetaList",
        website="https://betalist.com",
        submit_url="https://betalist.com/submit",
        submission_type=SubmissionType.FORM,
        category=PlatformCategory.GENERAL,
        priority=1,
        notes="Platform for early-stage startups and beta products.",
        requirements=[
            "Startup name",
            "URL",
            "Tagline",
            "Description",
            "Email for contact",
            "Logo and screenshots",
        ],
        tips=[
            "Best for products still in beta",
            "Highlight what makes you unique",
            "Mention if you're offering beta access",
        ],
    ),
    Platform(
        name="DevHunt",
        website="https://devhunt.org",
        submit_url="https://devhunt.org/submit",
        submission_type=SubmissionType.ACCOUNT_REQUIRED,
        category=PlatformCategory.DEVELOPER,
        priority=1,
        notes="Product Hunt alternative for developer tools.",
        requirements=[
            "GitHub account for login",
            "Product name",
            "GitHub repo (if open source)",
            "Description",
            "Demo URL",
        ],
        tips=[
            "Best for developer-focused tools",
            "Open source projects get more attention",
            "Include technical details",
        ],
    ),
    Platform(
        name="DirectoryHunt",
        website="https://directoryhunt.com",
        submit_url="https://directoryhunt.com/submit",
        submission_type=SubmissionType.FORM,
        category=PlatformCategory.DIRECTORY,
        priority=1,
        notes="Directory of directories and submission platforms.",
        requirements=[
            "Product name",
            "URL",
            "Category",
            "Description",
        ],
        tips=[
            "Useful for meta-discovery",
        ],
    ),
    Platform(
        name="Fazier",
        website="https://fazier.com",
        submit_url="https://fazier.com/submit",
        submission_type=SubmissionType.FORM,
        category=PlatformCategory.INDIE,
        priority=1,
        notes="Platform for showcasing products and getting feedback.",
        requirements=[
            "Product name",
            "URL",
            "Description",
            "Category",
            "Maker info",
        ],
        tips=[
            "Good for getting early feedback",
            "Engage with the community",
        ],
    ),
]


def get_platforms_by_priority(priority: Optional[int] = None) -> list[Platform]:
    """Get platforms filtered by priority level."""
    if priority is None:
        return sorted(PLATFORMS, key=lambda p: p.priority, reverse=True)
    return [p for p in PLATFORMS if p.priority == priority]


def get_platforms_by_category(category: PlatformCategory) -> list[Platform]:
    """Get platforms filtered by category."""
    return [p for p in PLATFORMS if p.category == category]


def get_platform_by_name(name: str) -> Optional[Platform]:
    """Get a specific platform by name (case-insensitive)."""
    name_lower = name.lower()
    for platform in PLATFORMS:
        if platform.name.lower() == name_lower:
            return platform
    return None
