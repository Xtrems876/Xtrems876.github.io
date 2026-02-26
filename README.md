# Wolna Niedziela - Shopping Sunday Calendar

An automated service that generates a calendar of shopping Sundays in Poland according to current law, published as an ICS file via GitHub Pages.

## What are Shopping Sundays?

"Niedziele handlowe" (shopping Sundays) are specific Sundays when retail shops are allowed to open in Poland. The dates are determined by Polish government decree and change annually.

### Calculation Algorithm

Shopping Sundays in Poland are determined by the following rules:

1. **January**: Last Sunday of the month
2. **April**: Last Sunday of the month
3. **June**: Last Sunday of the month
4. **August**: Last Sunday of the month
5. **Easter**: The Sunday directly preceding Easter Sunday (Palm Sunday - Niedziela Palmowa)
6. **December**: Three consecutive Sundays preceding December 25

**Note on December**: Previously there were two shopping Sundays in December, but since December 24 (Christmas Eve) became a statutory day off, a third shopping Sunday was added in early December to compensate for closed shops on that day.

This project automatically calculates these dates according to the official algorithm.

## Features

- 🤖 Automated calendar generation via GitHub Actions
- 📅 ICS calendar format compatible with all calendar apps (Google Calendar, Outlook, Apple Calendar, etc.)
- 🔄 Updates monthly to reflect any legal changes
- 📦 Published via GitHub Pages for easy subscription

## How to Subscribe

Add this calendar feed to your favorite calendar application:

```
https://[username].github.io/wolnaniedziela/calendar.ics
```

(Replace `[username]` with your GitHub username)

### Google Calendar
1. Open Google Calendar
2. Click "+" next to "Other calendars"
3. Select "Subscribe to calendar"
4. Paste the URL above
5. Click "Subscribe"

### Outlook / Microsoft Calendar
1. File → Open & Export → Import Calendar
2. Paste the URL above
3. Follow the prompts

### Apple Calendar / iCal
1. File → Import
2. Paste the URL above
3. Click "Import"

## How it works

1. **GitHub Actions** runs on a schedule (currently monthly)
2. A Python script calculates all shopping Sundays for the current year
3. An ICS calendar file is generated
4. The file is automatically committed and pushed to GitHub Pages
5. Your calendar app subscribes to the published ICS file

## Shopping Sundays in 2026

The following Sundays are shopping Sundays in Poland (2026), calculated according to official law:

**Fixed Sundays:**
- January 25, 2026 - Last Sunday of January
- April 26, 2026 - Last Sunday of April
- June 28, 2026 - Last Sunday of June
- August 30, 2026 - Last Sunday of August

**Easter-related:**
- March 29, 2026 - Palm Sunday (Niedziela Palmowa) - Sunday before Easter

**Christmas Period:**
- December 6, 2026 - Third Sunday before Christmas
- December 13, 2026 - Second Sunday before Christmas
- December 20, 2026 - First Sunday before Christmas

**Total: 8 shopping Sundays**

## License

MIT

## Disclaimer

These dates are based on current Polish law. Always verify important shopping plans with official government sources, as regulations may change.
