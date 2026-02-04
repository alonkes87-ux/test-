"""Core agent logic for product launch submissions."""

import webbrowser
from datetime import datetime
from pathlib import Path
from typing import Optional

from .models import (
    LaunchCampaign,
    ProductInfo,
    SubmissionRecord,
    SubmissionStatus,
)
from .platforms import (
    PLATFORMS,
    Platform,
    PlatformCategory,
    get_platform_by_name,
    get_platforms_by_category,
    get_platforms_by_priority,
)


class ProductLaunchAgent:
    """AI Agent for managing product launch submissions."""

    def __init__(self, campaign_file: Optional[Path] = None):
        """Initialize the agent."""
        self.campaign_file = campaign_file or Path.home() / ".product_launch" / "campaign.json"
        self.campaign: Optional[LaunchCampaign] = None
        self._load_campaign()

    def _load_campaign(self) -> None:
        """Load existing campaign if available."""
        if self.campaign_file.exists():
            try:
                self.campaign = LaunchCampaign.load(self.campaign_file)
            except Exception:
                self.campaign = None

    def _save_campaign(self) -> None:
        """Save current campaign."""
        if self.campaign:
            self.campaign.save(self.campaign_file)

    def create_campaign(self, product: ProductInfo) -> LaunchCampaign:
        """Create a new launch campaign."""
        self.campaign = LaunchCampaign(product=product)
        # Initialize submission records for all platforms
        for platform in PLATFORMS:
            self.campaign.submissions[platform.name] = SubmissionRecord(
                platform_name=platform.name,
                status=SubmissionStatus.NOT_STARTED,
            )
        self._save_campaign()
        return self.campaign

    def get_campaign(self) -> Optional[LaunchCampaign]:
        """Get the current campaign."""
        return self.campaign

    def get_recommended_platforms(self) -> list[Platform]:
        """Get platforms recommended for the current product."""
        if not self.campaign:
            return get_platforms_by_priority()

        product = self.campaign.product
        recommended = []

        for platform in PLATFORMS:
            # Skip AI-focused platforms if not an AI product
            if platform.category == PlatformCategory.AI_FOCUSED and not product.is_ai_product:
                continue

            # Prioritize developer platforms for open source
            if platform.category == PlatformCategory.DEVELOPER and product.is_open_source:
                recommended.insert(0, platform)
                continue

            recommended.append(platform)

        # Sort by priority
        return sorted(recommended, key=lambda p: p.priority, reverse=True)

    def get_next_platforms_to_submit(self, limit: int = 5) -> list[Platform]:
        """Get the next platforms to submit to based on status and priority."""
        if not self.campaign:
            return []

        pending = []
        for platform in self.get_recommended_platforms():
            record = self.campaign.get_submission(platform.name)
            if record and record.status == SubmissionStatus.NOT_STARTED:
                pending.append(platform)
                if len(pending) >= limit:
                    break

        return pending

    def get_platform_guidance(self, platform_name: str) -> dict:
        """Get detailed guidance for submitting to a specific platform."""
        platform = get_platform_by_name(platform_name)
        if not platform:
            return {"error": f"Platform '{platform_name}' not found"}

        guidance = {
            "platform": platform.name,
            "website": platform.website,
            "submit_url": platform.submit_url,
            "submission_type": platform.submission_type.value,
            "requirements": platform.requirements,
            "tips": platform.tips,
            "notes": platform.notes,
        }

        # Add product-specific guidance if campaign exists
        if self.campaign:
            product = self.campaign.product
            guidance["pre_filled"] = self._get_prefilled_data(platform, product)
            guidance["missing_requirements"] = self._check_missing_requirements(platform, product)

        return guidance

    def _get_prefilled_data(self, platform: Platform, product: ProductInfo) -> dict:
        """Get pre-filled data for a platform based on product info."""
        data = {
            "name": product.name,
            "tagline": product.tagline,
            "description": product.description,
            "website": product.website_url,
            "maker_name": product.maker_name,
            "maker_email": product.maker_email,
        }

        if product.logo_path:
            data["logo"] = product.logo_path

        if product.github_url:
            data["github"] = product.github_url

        if product.demo_url:
            data["demo"] = product.demo_url

        if product.pricing_model:
            data["pricing"] = product.pricing_model

        if product.features:
            data["features"] = product.features

        if product.competitors:
            data["alternatives_to"] = product.competitors

        return data

    def _check_missing_requirements(self, platform: Platform, product: ProductInfo) -> list[str]:
        """Check what requirements are missing for a platform."""
        missing = []

        # Check common requirements
        req_checks = {
            "logo": not product.logo_path,
            "screenshot": not product.screenshots,
            "gallery": not product.screenshots,
            "github": platform.category == PlatformCategory.DEVELOPER and not product.github_url,
            "pricing": "pricing" in str(platform.requirements).lower() and not product.pricing_model,
            "features": "features" in str(platform.requirements).lower() and not product.features,
        }

        for req_name, is_missing in req_checks.items():
            if is_missing:
                for req in platform.requirements:
                    if req_name in req.lower():
                        missing.append(req)

        return missing

    def start_submission(self, platform_name: str) -> dict:
        """Start the submission process for a platform."""
        if not self.campaign:
            return {"error": "No active campaign. Create a campaign first."}

        platform = get_platform_by_name(platform_name)
        if not platform:
            return {"error": f"Platform '{platform_name}' not found"}

        record = self.campaign.get_submission(platform_name)
        if not record:
            record = SubmissionRecord(
                platform_name=platform_name,
                status=SubmissionStatus.NOT_STARTED,
            )

        record.status = SubmissionStatus.IN_PROGRESS
        self.campaign.update_submission(record)
        self._save_campaign()

        return {
            "status": "started",
            "platform": platform_name,
            "submit_url": platform.submit_url,
            "guidance": self.get_platform_guidance(platform_name),
        }

    def open_submission_page(self, platform_name: str) -> bool:
        """Open the submission page for a platform in the browser."""
        platform = get_platform_by_name(platform_name)
        if not platform or not platform.submit_url:
            return False

        webbrowser.open(platform.submit_url)
        return True

    def mark_submitted(
        self,
        platform_name: str,
        submission_url: Optional[str] = None,
        notes: str = "",
    ) -> dict:
        """Mark a platform as submitted."""
        if not self.campaign:
            return {"error": "No active campaign"}

        record = self.campaign.get_submission(platform_name)
        if not record:
            record = SubmissionRecord(
                platform_name=platform_name,
                status=SubmissionStatus.NOT_STARTED,
            )

        record.status = SubmissionStatus.SUBMITTED
        record.submitted_at = datetime.now()
        record.submission_url = submission_url
        record.notes = notes

        self.campaign.update_submission(record)
        self._save_campaign()

        return {
            "status": "submitted",
            "platform": platform_name,
            "submitted_at": record.submitted_at.isoformat(),
        }

    def mark_approved(
        self,
        platform_name: str,
        listing_url: Optional[str] = None,
    ) -> dict:
        """Mark a submission as approved."""
        if not self.campaign:
            return {"error": "No active campaign"}

        record = self.campaign.get_submission(platform_name)
        if not record:
            return {"error": f"No submission record for {platform_name}"}

        record.status = SubmissionStatus.APPROVED
        record.approved_at = datetime.now()
        record.listing_url = listing_url

        self.campaign.update_submission(record)
        self._save_campaign()

        return {
            "status": "approved",
            "platform": platform_name,
            "listing_url": listing_url,
        }

    def mark_rejected(self, platform_name: str, reason: str = "") -> dict:
        """Mark a submission as rejected."""
        if not self.campaign:
            return {"error": "No active campaign"}

        record = self.campaign.get_submission(platform_name)
        if not record:
            return {"error": f"No submission record for {platform_name}"}

        record.status = SubmissionStatus.REJECTED
        record.notes = reason

        self.campaign.update_submission(record)
        self._save_campaign()

        return {
            "status": "rejected",
            "platform": platform_name,
            "reason": reason,
        }

    def get_submission_status(self) -> dict:
        """Get overall submission status."""
        if not self.campaign:
            return {"error": "No active campaign"}

        stats = self.campaign.get_stats()
        platforms_by_status = {
            "not_started": [],
            "in_progress": [],
            "submitted": [],
            "approved": [],
            "rejected": [],
        }

        for record in self.campaign.submissions.values():
            platforms_by_status[record.status.value].append({
                "name": record.platform_name,
                "submitted_at": record.submitted_at.isoformat() if record.submitted_at else None,
                "listing_url": record.listing_url,
                "notes": record.notes,
            })

        return {
            "product_name": self.campaign.product.name,
            "statistics": stats,
            "platforms": platforms_by_status,
        }

    def generate_submission_checklist(self) -> list[dict]:
        """Generate a prioritized checklist for submissions."""
        checklist = []

        for platform in self.get_recommended_platforms():
            record = self.campaign.get_submission(platform.name) if self.campaign else None
            status = record.status.value if record else "not_started"

            item = {
                "platform": platform.name,
                "priority": platform.priority,
                "status": status,
                "submit_url": platform.submit_url,
                "requirements_count": len(platform.requirements),
            }

            if self.campaign:
                missing = self._check_missing_requirements(platform, self.campaign.product)
                item["missing_requirements"] = missing
                item["ready"] = len(missing) == 0

            checklist.append(item)

        return checklist

    def get_launch_day_plan(self) -> dict:
        """Generate a launch day action plan."""
        return {
            "pre_launch": [
                "Ensure all assets (logo, screenshots) are ready",
                "Prepare social media posts",
                "Draft first comment for Product Hunt",
                "Notify your network about the upcoming launch",
                "Test your product one more time",
            ],
            "launch_morning": [
                "Submit to Product Hunt at 12:01 AM PST",
                "Post on social media immediately after",
                "Submit to Uneed, Micro Launch, and other high-priority platforms",
                "Send email to your mailing list",
            ],
            "during_launch": [
                "Monitor Product Hunt and respond to all comments",
                "Share updates on social media throughout the day",
                "Continue submitting to remaining platforms",
                "Track upvotes and engagement",
            ],
            "post_launch": [
                "Thank everyone who supported",
                "Follow up on pending submissions",
                "Track approved listings and share them",
                "Document lessons learned",
            ],
        }

    def export_for_clipboard(self, platform_name: str) -> str:
        """Export product info formatted for easy copy-paste."""
        if not self.campaign:
            return "No active campaign"

        product = self.campaign.product
        platform = get_platform_by_name(platform_name)

        text = f"""
Product Name: {product.name}
Tagline: {product.tagline}
Website: {product.website_url}

Description:
{product.description}

Maker: {product.maker_name}
Email: {product.maker_email}
"""

        if product.features:
            text += "\nFeatures:\n"
            for feature in product.features:
                text += f"- {feature}\n"

        if product.pricing_model:
            text += f"\nPricing: {product.pricing_model}\n"

        if product.github_url:
            text += f"\nGitHub: {product.github_url}\n"

        if product.first_comment and platform and platform.name == "Product Hunt":
            text += f"\n--- First Comment ---\n{product.first_comment}\n"

        return text.strip()
