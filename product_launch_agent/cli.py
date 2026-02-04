"""Command-line interface for the Product Launch Agent."""

import argparse
import sys
from pathlib import Path
from typing import Optional

from .agent import ProductLaunchAgent
from .models import ProductInfo, SubmissionStatus
from .platforms import PLATFORMS, PlatformCategory


class Colors:
    """ANSI color codes for terminal output."""
    HEADER = "\033[95m"
    BLUE = "\033[94m"
    CYAN = "\033[96m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    ENDC = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"


def color(text: str, color_code: str) -> str:
    """Apply color to text."""
    return f"{color_code}{text}{Colors.ENDC}"


def print_header(text: str) -> None:
    """Print a styled header."""
    print(f"\n{color(text, Colors.BOLD + Colors.HEADER)}")
    print(color("=" * len(text), Colors.DIM))


def print_success(text: str) -> None:
    """Print success message."""
    print(color(f"[OK] {text}", Colors.GREEN))


def print_error(text: str) -> None:
    """Print error message."""
    print(color(f"[ERROR] {text}", Colors.RED))


def print_warning(text: str) -> None:
    """Print warning message."""
    print(color(f"[!] {text}", Colors.YELLOW))


def print_info(text: str) -> None:
    """Print info message."""
    print(color(f"[i] {text}", Colors.CYAN))


def format_status(status: str) -> str:
    """Format status with color."""
    status_colors = {
        "not_started": Colors.DIM,
        "in_progress": Colors.YELLOW,
        "submitted": Colors.BLUE,
        "approved": Colors.GREEN,
        "rejected": Colors.RED,
        "scheduled": Colors.CYAN,
    }
    return color(status, status_colors.get(status, Colors.ENDC))


def format_priority(priority: int) -> str:
    """Format priority level."""
    labels = {1: "Low", 2: "Medium", 3: "High"}
    colors = {1: Colors.DIM, 2: Colors.YELLOW, 3: Colors.GREEN}
    return color(labels.get(priority, "?"), colors.get(priority, Colors.ENDC))


class CLI:
    """Command-line interface handler."""

    def __init__(self):
        """Initialize CLI."""
        self.agent = ProductLaunchAgent()

    def run(self, args: Optional[list[str]] = None) -> int:
        """Run the CLI with given arguments."""
        parser = self._create_parser()
        parsed = parser.parse_args(args)

        if hasattr(parsed, "func"):
            return parsed.func(parsed)
        else:
            parser.print_help()
            return 0

    def _create_parser(self) -> argparse.ArgumentParser:
        """Create argument parser."""
        parser = argparse.ArgumentParser(
            prog="launch-agent",
            description="AI Agent for submitting your product to launch platforms",
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
Examples:
  launch-agent init                    Initialize a new campaign
  launch-agent status                  View submission status
  launch-agent list                    List all platforms
  launch-agent submit "Product Hunt"   Start submission to Product Hunt
  launch-agent guide "Uneed"           Get submission guidance for Uneed
  launch-agent checklist               Generate prioritized checklist
            """,
        )

        subparsers = parser.add_subparsers(dest="command", help="Available commands")

        # Init command
        init_parser = subparsers.add_parser("init", help="Initialize a new launch campaign")
        init_parser.add_argument("--name", required=True, help="Product name")
        init_parser.add_argument("--tagline", required=True, help="Product tagline")
        init_parser.add_argument("--description", required=True, help="Product description")
        init_parser.add_argument("--url", required=True, help="Product website URL")
        init_parser.add_argument("--maker-name", default="", help="Maker name")
        init_parser.add_argument("--maker-email", default="", help="Maker email")
        init_parser.add_argument("--logo", help="Path to logo image")
        init_parser.add_argument("--github", help="GitHub repository URL")
        init_parser.add_argument("--demo", help="Demo URL")
        init_parser.add_argument("--pricing", default="free", help="Pricing model")
        init_parser.add_argument("--ai", action="store_true", help="Mark as AI product")
        init_parser.add_argument("--opensource", action="store_true", help="Mark as open source")
        init_parser.set_defaults(func=self.cmd_init)

        # Status command
        status_parser = subparsers.add_parser("status", help="View submission status")
        status_parser.set_defaults(func=self.cmd_status)

        # List command
        list_parser = subparsers.add_parser("list", help="List all platforms")
        list_parser.add_argument("--priority", type=int, choices=[1, 2, 3], help="Filter by priority")
        list_parser.add_argument("--category", choices=["general", "ai", "indie", "saas", "developer", "directory"], help="Filter by category")
        list_parser.set_defaults(func=self.cmd_list)

        # Submit command
        submit_parser = subparsers.add_parser("submit", help="Start submission to a platform")
        submit_parser.add_argument("platform", help="Platform name")
        submit_parser.add_argument("--open", action="store_true", help="Open submission page in browser")
        submit_parser.set_defaults(func=self.cmd_submit)

        # Guide command
        guide_parser = subparsers.add_parser("guide", help="Get submission guidance for a platform")
        guide_parser.add_argument("platform", help="Platform name")
        guide_parser.set_defaults(func=self.cmd_guide)

        # Mark submitted command
        done_parser = subparsers.add_parser("done", help="Mark a platform as submitted")
        done_parser.add_argument("platform", help="Platform name")
        done_parser.add_argument("--url", help="Submission URL")
        done_parser.add_argument("--notes", default="", help="Notes")
        done_parser.set_defaults(func=self.cmd_done)

        # Mark approved command
        approved_parser = subparsers.add_parser("approved", help="Mark a submission as approved")
        approved_parser.add_argument("platform", help="Platform name")
        approved_parser.add_argument("--listing", help="Listing URL")
        approved_parser.set_defaults(func=self.cmd_approved)

        # Mark rejected command
        rejected_parser = subparsers.add_parser("rejected", help="Mark a submission as rejected")
        rejected_parser.add_argument("platform", help="Platform name")
        rejected_parser.add_argument("--reason", default="", help="Rejection reason")
        rejected_parser.set_defaults(func=self.cmd_rejected)

        # Checklist command
        checklist_parser = subparsers.add_parser("checklist", help="Generate prioritized submission checklist")
        checklist_parser.set_defaults(func=self.cmd_checklist)

        # Plan command
        plan_parser = subparsers.add_parser("plan", help="Get launch day plan")
        plan_parser.set_defaults(func=self.cmd_plan)

        # Export command
        export_parser = subparsers.add_parser("export", help="Export product info for copy-paste")
        export_parser.add_argument("platform", help="Platform name")
        export_parser.set_defaults(func=self.cmd_export)

        # Next command
        next_parser = subparsers.add_parser("next", help="Show next platforms to submit to")
        next_parser.add_argument("-n", type=int, default=5, help="Number of platforms to show")
        next_parser.set_defaults(func=self.cmd_next)

        return parser

    def cmd_init(self, args) -> int:
        """Initialize a new campaign."""
        print_header("Initializing Launch Campaign")

        product = ProductInfo(
            name=args.name,
            tagline=args.tagline,
            description=args.description,
            website_url=args.url,
            maker_name=args.maker_name,
            maker_email=args.maker_email,
            logo_path=args.logo,
            github_url=args.github,
            demo_url=args.demo,
            pricing_model=args.pricing,
            is_ai_product=args.ai,
            is_open_source=args.opensource,
        )

        self.agent.create_campaign(product)
        print_success(f"Campaign created for '{product.name}'")
        print_info(f"Tracking {len(PLATFORMS)} platforms")
        print_info(f"Campaign file: {self.agent.campaign_file}")

        return 0

    def cmd_status(self, args) -> int:
        """Show submission status."""
        status = self.agent.get_submission_status()

        if "error" in status:
            print_error(status["error"])
            return 1

        print_header(f"Launch Status: {status['product_name']}")

        stats = status["statistics"]
        print(f"\n{color('Progress:', Colors.BOLD)}")
        print(f"  Total platforms: {stats['total']}")
        print(f"  Not started: {format_status('not_started')} {stats['not_started']}")
        print(f"  In progress: {format_status('in_progress')} {stats['in_progress']}")
        print(f"  Submitted: {format_status('submitted')} {stats['submitted']}")
        print(f"  Approved: {format_status('approved')} {stats['approved']}")
        print(f"  Rejected: {format_status('rejected')} {stats['rejected']}")

        # Show approved listings
        if status["platforms"]["approved"]:
            print(f"\n{color('Approved Listings:', Colors.BOLD + Colors.GREEN)}")
            for p in status["platforms"]["approved"]:
                url = p.get("listing_url", "")
                print(f"  - {p['name']}: {url if url else 'No URL'}")

        # Show pending submissions
        if status["platforms"]["submitted"]:
            print(f"\n{color('Pending Approval:', Colors.BOLD + Colors.YELLOW)}")
            for p in status["platforms"]["submitted"]:
                print(f"  - {p['name']} (submitted {p['submitted_at'][:10] if p['submitted_at'] else 'N/A'})")

        return 0

    def cmd_list(self, args) -> int:
        """List all platforms."""
        print_header("Product Launch Platforms")

        platforms = PLATFORMS

        # Filter by priority
        if args.priority:
            platforms = [p for p in platforms if p.priority == args.priority]

        # Filter by category
        if args.category:
            cat_map = {
                "general": PlatformCategory.GENERAL,
                "ai": PlatformCategory.AI_FOCUSED,
                "indie": PlatformCategory.INDIE,
                "saas": PlatformCategory.SAAS,
                "developer": PlatformCategory.DEVELOPER,
                "directory": PlatformCategory.DIRECTORY,
            }
            category = cat_map.get(args.category)
            if category:
                platforms = [p for p in platforms if p.category == category]

        # Sort by priority
        platforms = sorted(platforms, key=lambda p: p.priority, reverse=True)

        print(f"\n{'Platform':<20} {'Priority':<10} {'Category':<12} {'Website'}")
        print("-" * 80)

        for p in platforms:
            priority = format_priority(p.priority)
            category = p.category.value.replace("_", " ").title()
            print(f"{p.name:<20} {priority:<19} {category:<12} {p.website}")

        print(f"\nTotal: {len(platforms)} platforms")
        return 0

    def cmd_submit(self, args) -> int:
        """Start submission to a platform."""
        result = self.agent.start_submission(args.platform)

        if "error" in result:
            print_error(result["error"])
            return 1

        print_header(f"Submitting to {args.platform}")
        print_success(f"Submission started")
        print_info(f"Submit URL: {result['submit_url']}")

        if args.open:
            print_info("Opening submission page in browser...")
            self.agent.open_submission_page(args.platform)

        return 0

    def cmd_guide(self, args) -> int:
        """Get submission guidance."""
        guidance = self.agent.get_platform_guidance(args.platform)

        if "error" in guidance:
            print_error(guidance["error"])
            return 1

        print_header(f"Submission Guide: {guidance['platform']}")

        print(f"\n{color('Website:', Colors.BOLD)} {guidance['website']}")
        print(f"{color('Submit URL:', Colors.BOLD)} {guidance['submit_url']}")
        print(f"{color('Type:', Colors.BOLD)} {guidance['submission_type']}")

        print(f"\n{color('Requirements:', Colors.BOLD)}")
        for req in guidance["requirements"]:
            print(f"  - {req}")

        print(f"\n{color('Tips:', Colors.BOLD + Colors.GREEN)}")
        for tip in guidance["tips"]:
            print(f"  * {tip}")

        if guidance.get("notes"):
            print(f"\n{color('Notes:', Colors.BOLD + Colors.CYAN)}")
            print(f"  {guidance['notes']}")

        if guidance.get("missing_requirements"):
            print(f"\n{color('Missing Requirements:', Colors.BOLD + Colors.RED)}")
            for req in guidance["missing_requirements"]:
                print(f"  ! {req}")

        return 0

    def cmd_done(self, args) -> int:
        """Mark platform as submitted."""
        result = self.agent.mark_submitted(args.platform, args.url, args.notes)

        if "error" in result:
            print_error(result["error"])
            return 1

        print_success(f"Marked {args.platform} as submitted")
        return 0

    def cmd_approved(self, args) -> int:
        """Mark submission as approved."""
        result = self.agent.mark_approved(args.platform, args.listing)

        if "error" in result:
            print_error(result["error"])
            return 1

        print_success(f"Marked {args.platform} as approved!")
        return 0

    def cmd_rejected(self, args) -> int:
        """Mark submission as rejected."""
        result = self.agent.mark_rejected(args.platform, args.reason)

        if "error" in result:
            print_error(result["error"])
            return 1

        print_warning(f"Marked {args.platform} as rejected")
        if args.reason:
            print(f"  Reason: {args.reason}")
        return 0

    def cmd_checklist(self, args) -> int:
        """Generate submission checklist."""
        checklist = self.agent.generate_submission_checklist()

        if not checklist:
            print_error("No active campaign. Run 'init' first.")
            return 1

        print_header("Submission Checklist")

        print(f"\n{'Platform':<20} {'Priority':<10} {'Status':<15} {'Ready'}")
        print("-" * 60)

        for item in checklist:
            priority = format_priority(item["priority"])
            status = format_status(item["status"])
            ready = color("Yes", Colors.GREEN) if item.get("ready", True) else color("No", Colors.RED)
            print(f"{item['platform']:<20} {priority:<19} {status:<24} {ready}")

        return 0

    def cmd_plan(self, args) -> int:
        """Show launch day plan."""
        plan = self.agent.get_launch_day_plan()

        print_header("Launch Day Plan")

        for phase, tasks in plan.items():
            phase_name = phase.replace("_", " ").title()
            print(f"\n{color(phase_name, Colors.BOLD + Colors.CYAN)}:")
            for task in tasks:
                print(f"  [ ] {task}")

        return 0

    def cmd_export(self, args) -> int:
        """Export product info."""
        text = self.agent.export_for_clipboard(args.platform)

        if text.startswith("No active"):
            print_error(text)
            return 1

        print_header(f"Product Info for {args.platform}")
        print(text)
        print_info("\nCopy the above text and paste into the submission form.")

        return 0

    def cmd_next(self, args) -> int:
        """Show next platforms to submit."""
        platforms = self.agent.get_next_platforms_to_submit(args.n)

        if not platforms:
            if not self.agent.campaign:
                print_error("No active campaign. Run 'init' first.")
                return 1
            print_success("All platforms have been submitted!")
            return 0

        print_header("Next Platforms to Submit")

        for i, p in enumerate(platforms, 1):
            priority = format_priority(p.priority)
            print(f"\n{i}. {color(p.name, Colors.BOLD)} {priority}")
            print(f"   URL: {p.submit_url}")
            print(f"   Notes: {p.notes}")

        return 0


def main() -> int:
    """Main entry point."""
    cli = CLI()
    return cli.run()


if __name__ == "__main__":
    sys.exit(main())
