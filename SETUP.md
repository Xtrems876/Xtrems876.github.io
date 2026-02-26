# Setup Guide - Wolna Niedziela

This guide will help you set up the Polish Shopping Sundays calendar service.

## Prerequisites

- GitHub account
- Git installed locally (optional, but recommended)

## Initial Setup

### 1. Create a GitHub Repository

1. Go to [github.com/new](https://github.com/new)
2. Create a new repository named `wolnaniedziela` (or your preferred name)
3. Initialize with README, .gitignore (Python), and MIT License
4. Clone the repository to your local machine or upload the files directly

### 2. Enable GitHub Pages

1. Go to your repository Settings
2. Navigate to **Pages** (in the left sidebar)
3. Set the following:
   - **Source**: Deploy from a branch
   - **Branch**: `main` 
   - **Folder**: `/ (root)` or `/docs`
4. Click "Save"

Your calendar will be available at: `https://<username>.github.io/<reponame>/calendar.ics`

### 3. Upload Project Files

If you haven't already, add these files to your repository:

```
.
├── .github/
│   └── workflows/
│       └── generate-calendar.yml
├── scripts/
│   └── generate_calendar.py
├── calendar.ics
├── shopping_sundays.json
├── _config.yml
├── .gitignore
└── README.md
```

### 4. Configure GitHub Actions

The workflow file is already configured but you may need to:

1. Go to **Settings** → **Actions** → **General**
2. Under "Workflow permissions", select:
   - ✅ Read and write permissions
   - ✅ Allow GitHub Actions to create and approve pull requests
3. Enable Pages deployment

### 5. Run the Workflow

1. Go to **Actions** tab in your repository
2. Select **"Generate Shopping Sundays Calendar"**
3. Click **"Run workflow"**
4. The workflow will:
   - Generate/update the calendar files
   - Deploy to GitHub Pages
   - Create a commit with changes

## Calendar Subscription URLs

After setup, share these URLs with users:

### Full Calendar Feed
```
https://<username>.github.io/<reponame>/calendar.ics
```

### JSON Data (for integrations)
```
https://<username>.github.io/<reponame>/shopping_sundays.json
```

## How Users Can Subscribe

### Google Calendar
1. Open Google Calendar
2. Click "+" next to "Other calendars"
3. Choose "Subscribe to calendar"
4. Paste: `https://<username>.github.io/<reponame>/calendar.ics`
5. Click "Subscribe"

### Outlook/Microsoft 365
1. Click "Add calendar"
2. Select "Subscribe from web" or "Import calendar"
3. Paste the URL
4. Follow the prompts

### Apple Calendar / macOS
1. File → Import
2. Paste the URL
3. Select the calendar and confirm

### Thunderbird
1. Right-click calendar list
2. Select "New calendar" → "On the Network"
3. Choose "iCalendar (ICS)"
4. Paste the URL

## Updating Shopping Sundays Dates

The calendar is set to update automatically on the **1st of each month** via GitHub Actions.

To manually update dates:

1. Edit `scripts/generate_calendar.py`
2. Update the `SHOPPING_SUNDAYS_2026` list with new dates
3. Push the changes - the workflow will run automatically
4. Calendar will be updated and deployed

### Date Format
Dates must be in `YYYY-MM-DD` format:
```python
SHOPPING_SUNDAYS_2026 = [
    "2026-01-25",
    "2026-02-22",
    # ... add more dates
]
```

## Monitoring Workflow Status

1. Go to your repository's **Actions** tab
2. Click the latest workflow run
3. Review the logs and deployment status
4. Check the deployment URL in the summary

## Troubleshooting

### Calendar not updating after push
- Wait a few minutes for the workflow to complete
- Check the **Actions** tab for any failed runs
- Verify GitHub Pages is enabled and pointing to the correct branch

### ICS file won't import to calendar app
- Ensure the file is valid: Try opening it in a text editor
- The file should start with `BEGIN:VCALENDAR` and end with `END:VCALENDAR`
- Try downloading the file and importing locally instead of subscribing to the URL

### GitHub Pages not showing files
- Verify **Settings** → **Pages** is enabled
- Wait up to 5 minutes for deployment
- Check the deployment status in **Actions** → **Deploy to GitHub Pages**

## License

This project is licensed under the MIT License.

## Support

For issues or questions:
1. Check the [GitHub Issues](../../issues) section
2. Review this setup guide
3. Consult the main [README.md](../README.md)
