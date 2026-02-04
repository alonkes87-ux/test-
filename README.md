# Product Launch Agent

An AI-powered CLI tool to help you submit your product to multiple launch platforms efficiently.

## Supported Platforms

| Platform | Priority | Category | Website |
|----------|----------|----------|---------|
| Product Hunt | High | General | https://www.producthunt.com |
| Uneed | High | General | https://www.uneed.best |
| LaunchIgniter | Medium | Indie | https://launchigniter.com |
| Micro Launch | Medium | Indie | https://microlaunch.net |
| Foundrlist | Medium | Directory | https://www.foundrlist.com |
| Indie Hackers | Medium | Indie | https://www.indiehackers.com |
| LaunchDirectories | Medium | Directory | https://launchdirectories.com |
| SaaSHub | Medium | SaaS | https://www.saashub.com |
| AI Launch | Low | AI-focused | https://www.ailaunch.ai |
| AI Tools Online | Low | AI-focused | https://www.ai-tools-online.com |
| BetaList | Low | General | https://betalist.com |
| DevHunt | Low | Developer | https://devhunt.org |
| DirectoryHunt | Low | Directory | https://directoryhunt.com |
| Fazier | Low | Indie | https://fazier.com |

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/product-launch-agent.git
cd product-launch-agent

# Install the package
pip install -e .
```

Or run directly:

```bash
python main.py [command]
```

## Quick Start

### 1. Initialize Your Campaign

```bash
launch-agent init \
  --name "MyAwesomeApp" \
  --tagline "The best app for doing awesome things" \
  --description "A comprehensive tool that helps you do awesome things faster and better." \
  --url "https://myawesomeapp.com" \
  --maker-name "John Doe" \
  --maker-email "john@myawesomeapp.com"
```

Additional options:
- `--logo PATH` - Path to your logo image
- `--github URL` - GitHub repository URL
- `--demo URL` - Demo or live preview URL
- `--pricing MODEL` - Pricing model (free, freemium, paid, etc.)
- `--ai` - Mark as an AI product
- `--opensource` - Mark as open source

### 2. View Your Checklist

```bash
launch-agent checklist
```

### 3. Get Platform-Specific Guidance

```bash
launch-agent guide "Product Hunt"
```

### 4. Start a Submission

```bash
# Start and open in browser
launch-agent submit "Product Hunt" --open

# Just mark as started
launch-agent submit "Uneed"
```

### 5. Track Your Progress

```bash
# Mark as submitted
launch-agent done "Product Hunt" --url "https://producthunt.com/posts/myapp"

# Mark as approved
launch-agent approved "Product Hunt" --listing "https://producthunt.com/products/myapp"

# Mark as rejected (if applicable)
launch-agent rejected "BetaList" --reason "Not accepting new submissions"
```

### 6. View Status

```bash
launch-agent status
```

## Commands Reference

| Command | Description |
|---------|-------------|
| `init` | Initialize a new launch campaign |
| `status` | View submission status and statistics |
| `list` | List all platforms (with optional filters) |
| `submit PLATFORM` | Start submission to a platform |
| `guide PLATFORM` | Get detailed submission guidance |
| `done PLATFORM` | Mark a platform as submitted |
| `approved PLATFORM` | Mark a submission as approved |
| `rejected PLATFORM` | Mark a submission as rejected |
| `checklist` | Generate prioritized submission checklist |
| `plan` | Get launch day action plan |
| `export PLATFORM` | Export product info for copy-paste |
| `next` | Show next platforms to submit to |

## Filtering Platforms

```bash
# Filter by priority (1=Low, 2=Medium, 3=High)
launch-agent list --priority 3

# Filter by category
launch-agent list --category ai
launch-agent list --category indie
launch-agent list --category developer
```

## Launch Day Tips

1. **Product Hunt**: Launch at 12:01 AM PST on Tuesday-Thursday
2. **Prepare your community**: Notify supporters before launch
3. **First comment**: Have your story ready for Product Hunt
4. **Engage**: Respond to every comment on launch day
5. **Social media**: Share updates throughout the day

Get the full launch day plan:

```bash
launch-agent plan
```

## Data Storage

Campaign data is stored in `~/.product_launch/campaign.json`. This includes:
- Product information
- Submission status for each platform
- Timestamps and notes

## License

MIT License - feel free to use and modify for your own launches!
