"""Flask web application for Product Launch Agent."""

from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from pathlib import Path
import webbrowser
import threading

from ..agent import ProductLaunchAgent
from ..models import ProductInfo, SubmissionStatus
from ..platforms import PLATFORMS, PlatformCategory, get_platform_by_name


app = Flask(__name__)
app.secret_key = "product-launch-agent-secret-key"

# Initialize agent
agent = ProductLaunchAgent()


@app.route("/")
def index():
    """Dashboard home page."""
    campaign = agent.get_campaign()
    platforms_data = []

    for platform in PLATFORMS:
        record = None
        if campaign:
            record = campaign.get_submission(platform.name)

        platforms_data.append({
            "name": platform.name,
            "website": platform.website,
            "submit_url": platform.submit_url,
            "priority": platform.priority,
            "category": platform.category.value,
            "status": record.status.value if record else "not_started",
            "notes": platform.notes,
        })

    # Sort by priority (high to low)
    platforms_data.sort(key=lambda x: x["priority"], reverse=True)

    stats = None
    if campaign:
        stats = campaign.get_stats()

    return render_template(
        "index.html",
        campaign=campaign,
        platforms=platforms_data,
        stats=stats,
    )


@app.route("/setup", methods=["GET", "POST"])
def setup():
    """Product setup page."""
    if request.method == "POST":
        # Get form data
        product = ProductInfo(
            name=request.form.get("name", ""),
            tagline=request.form.get("tagline", ""),
            description=request.form.get("description", ""),
            website_url=request.form.get("website_url", ""),
            maker_name=request.form.get("maker_name", ""),
            maker_email=request.form.get("maker_email", ""),
            maker_twitter=request.form.get("maker_twitter", "") or None,
            github_url=request.form.get("github_url", "") or None,
            demo_url=request.form.get("demo_url", "") or None,
            pricing_model=request.form.get("pricing_model", "free"),
            is_ai_product="is_ai_product" in request.form,
            is_open_source="is_open_source" in request.form,
            first_comment=request.form.get("first_comment", "") or None,
        )

        # Handle features (comma-separated)
        features_text = request.form.get("features", "")
        if features_text:
            product.features = [f.strip() for f in features_text.split(",") if f.strip()]

        # Handle competitors (comma-separated)
        competitors_text = request.form.get("competitors", "")
        if competitors_text:
            product.competitors = [c.strip() for c in competitors_text.split(",") if c.strip()]

        agent.create_campaign(product)
        flash("Campaign created successfully!", "success")
        return redirect(url_for("index"))

    # Pre-fill form if campaign exists
    campaign = agent.get_campaign()
    product = campaign.product if campaign else None

    return render_template("setup.html", product=product)


@app.route("/platform/<name>")
def platform_detail(name):
    """Platform detail page with submission guidance."""
    platform = get_platform_by_name(name)
    if not platform:
        flash(f"Platform '{name}' not found", "error")
        return redirect(url_for("index"))

    guidance = agent.get_platform_guidance(name)
    campaign = agent.get_campaign()
    record = None
    if campaign:
        record = campaign.get_submission(name)

    return render_template(
        "platform.html",
        platform=platform,
        guidance=guidance,
        record=record,
        campaign=campaign,
    )


@app.route("/platform/<name>/start", methods=["POST"])
def start_submission(name):
    """Start submission to a platform."""
    result = agent.start_submission(name)
    if "error" in result:
        flash(result["error"], "error")
    else:
        flash(f"Started submission to {name}", "success")
    return redirect(url_for("platform_detail", name=name))


@app.route("/platform/<name>/submit", methods=["POST"])
def mark_submitted(name):
    """Mark a platform as submitted."""
    submission_url = request.form.get("submission_url", "")
    notes = request.form.get("notes", "")

    result = agent.mark_submitted(name, submission_url or None, notes)
    if "error" in result:
        flash(result["error"], "error")
    else:
        flash(f"Marked {name} as submitted!", "success")
    return redirect(url_for("platform_detail", name=name))


@app.route("/platform/<name>/approved", methods=["POST"])
def mark_approved(name):
    """Mark a submission as approved."""
    listing_url = request.form.get("listing_url", "")

    result = agent.mark_approved(name, listing_url or None)
    if "error" in result:
        flash(result["error"], "error")
    else:
        flash(f"{name} approved! Congratulations!", "success")
    return redirect(url_for("platform_detail", name=name))


@app.route("/platform/<name>/rejected", methods=["POST"])
def mark_rejected(name):
    """Mark a submission as rejected."""
    reason = request.form.get("reason", "")

    result = agent.mark_rejected(name, reason)
    if "error" in result:
        flash(result["error"], "error")
    else:
        flash(f"Marked {name} as rejected", "warning")
    return redirect(url_for("platform_detail", name=name))


@app.route("/plan")
def launch_plan():
    """Launch day plan page."""
    plan = agent.get_launch_day_plan()
    return render_template("plan.html", plan=plan)


@app.route("/api/stats")
def api_stats():
    """API endpoint for stats."""
    campaign = agent.get_campaign()
    if not campaign:
        return jsonify({"error": "No campaign"})
    return jsonify(campaign.get_stats())


def run_server(host="127.0.0.1", port=5000, debug=False, open_browser=True):
    """Run the Flask development server."""
    if open_browser:
        def open_browser_delayed():
            import time
            time.sleep(1)
            webbrowser.open(f"http://{host}:{port}")

        thread = threading.Thread(target=open_browser_delayed)
        thread.daemon = True
        thread.start()

    app.run(host=host, port=port, debug=debug)


if __name__ == "__main__":
    run_server(debug=True)
