# Easy Setup Guide (No Coding Required!)

## What This Does
This tool automatically fills out submission forms on 14 product launch websites.
You just need to review each form and click Submit.

---

## Step 1: Install Python

1. Go to: https://www.python.org/downloads/
2. Click the big yellow "Download" button
3. Run the installer
4. **IMPORTANT:** Check the box "Add Python to PATH" at the bottom!
5. Click "Install Now"

---

## Step 2: Download This Project

1. Go to: https://github.com/alonkes87-ux/test-
2. Click the green "Code" button
3. Click "Download ZIP"
4. Extract the ZIP to your Desktop

---

## Step 3: Edit Your Product Info

1. Open the `my_product.json` file with Notepad
2. Replace the example text with YOUR product info:

```
{
    "product": {
        "name": "Your App Name Here",
        "tagline": "Your catchy tagline here",
        "description": "Describe your product here...",
        "website_url": "https://yourwebsite.com",
        "pricing": "Free"
    },
    "maker": {
        "name": "Your Name",
        "email": "you@email.com",
        "twitter": "@yourtwitter"
    }
}
```

3. Save the file (Ctrl+S)

---

## Step 4: Install (One Time Only)

1. Double-click `INSTALL_WINDOWS.bat`
2. Wait for it to finish (takes 1-2 minutes)
3. Press any key when done

---

## Step 5: Run the Auto-Filler

1. Double-click `RUN_AUTOFILL.bat`
2. A browser will open automatically
3. For each platform:
   - The form will be filled with your info
   - Review it and make any changes
   - Click Submit
   - Press Enter in the black window to continue to the next platform

---

## Platforms Included (14 total)

| Priority | Platform |
|----------|----------|
| High | Product Hunt, Uneed |
| Medium | Micro Launch, Indie Hackers, SaaSHub, BetaList |
| Medium | LaunchIgniter, Foundrlist, LaunchDirectories |
| Low | DevHunt, DirectoryHunt, Fazier |
| AI Only | AI Launch, AI Tools Online |

---

## Tips

- **Product Hunt**: Create an account first at producthunt.com
- **Indie Hackers**: Log in before running the tool
- **DevHunt**: Requires GitHub login
- **AI platforms**: Only submit if your product uses AI

---

## Need Help?

If something doesn't work:
1. Make sure Python is installed (type `python --version` in Command Prompt)
2. Make sure you ran INSTALL_WINDOWS.bat first
3. Check that my_product.json has no errors (all quotes and commas in place)
