# Contributing

Thank you for interest in contributing to Wolna Niedziela!

## Reporting Issues

If you notice incorrect shopping sunday dates or have suggestions:

1. Check if the issue already exists
2. Open a new issue with:
   - The date or period in question
   - Reference to official Polish government sources
   - Screenshots or documentation if helpful

## Updating Shopping Sundays

Polish shopping sunday regulations change annually. To update the dates:

### 1. Verify Dates
Consult official sources:
- Polish Ministry of Trade: https://www.mpit.gov.pl/
- Government regulations: https://isap.sejm.gov.pl/

### 2. Update the Code
Edit [scripts/generate_calendar.py](scripts/generate_calendar.py):

```python
SHOPPING_SUNDAYS_2026 = [
    "2026-01-25",  # January - Last Sunday
    "2026-02-22",  # February - Last Sunday
    # ... update with new dates
]
```

### 3. Test Locally
```bash
python scripts/generate_calendar.py
```

This generates:
- `calendar.ics` - ICS format for calendar apps
- `shopping_sundays.json` - JSON format for integrations

Verify:
- All dates are Sundays
- All dates are in YYYY-MM-DD format
- The ICS file is valid (can open in text editor or calendar app)

### 4. Submit Changes
- Fork the repository
- Create a feature branch: `git checkout -b docs/update-2026-dates`
- Commit: `git commit -m "docs: update shopping sundays for 2026"`
- Push and create a Pull Request

## Code Style

- Use clear, descriptive commit messages
- Add comments for complex logic
- Follow PEP 8 for Python code
- Keep the README up to date with changes

## Testing

Before committing:

```bash
# Run the script to ensure it works
python scripts/generate_calendar.py

# Verify generated files exist
ls -la calendar.ics shopping_sundays.json

# Check ICS file validity
head -5 calendar.ics  # Should start with BEGIN:VCALENDAR
tail -1 calendar.ics  # Should end with END:VCALENDAR
```

## Questions?

Open an issue or check [SETUP.md](SETUP.md) for detailed setup instructions.

### License

By contributing, you agree that your contributions will be licensed under the project's MIT License.
