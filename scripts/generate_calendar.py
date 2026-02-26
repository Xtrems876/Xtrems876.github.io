#!/usr/bin/env python3
"""
Generate ICS calendar for Polish Shopping Sundays (Niedziele handlowe).

Shopping sundays are specific Sundays when retail shops are allowed to open in Poland.
This script generates a calendar in ICS format that can be subscribed to.

Algorithm for calculating shopping sundays:
- January: Last Sunday of the month
- April: Last Sunday of the month
- June: Last Sunday of the month
- August: Last Sunday of the month
- Easter: The Sunday directly preceding Easter Sunday (Palm Sunday - Niedziela Palmowa)
- December: Three consecutive Sundays preceding December 25
"""

from datetime import datetime, timedelta
from pathlib import Path
import json


def calculate_easter(year: int) -> datetime:
    """
    Calculate Easter Sunday using the Computus algorithm (Meeus/Jones/Butcher).
    
    Args:
        year: The year to calculate Easter for
    
    Returns:
        datetime object for Easter Sunday
    """
    a = year % 19
    b = year // 100
    c = year % 100
    d = b // 4
    e = b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i = c // 4
    k = c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    month = (h + l - 7 * m + 114) // 31
    day = ((h + l - 7 * m + 114) % 31) + 1
    
    return datetime(year, month, day)


def get_last_sunday(year: int, month: int) -> datetime:
    """
    Get the last Sunday of a given month.
    
    Args:
        year: The year
        month: The month (1-12)
    
    Returns:
        datetime object for the last Sunday of the month
    """
    # Get the first day of next month
    if month == 12:
        next_month = datetime(year + 1, 1, 1)
    else:
        next_month = datetime(year, month + 1, 1)
    
    # Get the last day of the month
    last_day = next_month - timedelta(days=1)
    
    # Find the last Sunday by going backwards
    days_since_sunday = (last_day.weekday() - 6) % 7
    last_sunday = last_day - timedelta(days=days_since_sunday)
    
    return last_sunday


def calculate_shopping_sundays(year: int) -> list:
    """
    Calculate all shopping sundays for a given year.
    
    Args:
        year: The year to calculate for
    
    Returns:
        List of dates in format 'YYYY-MM-DD' sorted chronologically
    """
    shopping_sundays = []
    
    # January: Last Sunday
    shopping_sundays.append(get_last_sunday(year, 1))
    
    # April: Last Sunday
    shopping_sundays.append(get_last_sunday(year, 4))
    
    # June: Last Sunday
    shopping_sundays.append(get_last_sunday(year, 6))
    
    # August: Last Sunday
    shopping_sundays.append(get_last_sunday(year, 8))
    
    # Easter: Palm Sunday (Sunday before Easter)
    easter = calculate_easter(year)
    palm_sunday = easter - timedelta(days=7)
    shopping_sundays.append(palm_sunday)
    
    # December: Three Sundays preceding December 25
    christmas = datetime(year, 12, 25)
    
    # Find the last Sunday before or on December 25
    days_back = (christmas.weekday() - 6) % 7
    if days_back == 0:
        # Dec 25 is Sunday, so start from Dec 18
        first_sunday = christmas - timedelta(days=7)
    else:
        first_sunday = christmas - timedelta(days=days_back)
    
    # Add three consecutive Sundays before Christmas
    shopping_sundays.append(first_sunday)
    shopping_sundays.append(first_sunday - timedelta(days=7))
    shopping_sundays.append(first_sunday - timedelta(days=14))
    
    # Sort and convert to strings
    shopping_sundays.sort()
    return [d.strftime("%Y-%m-%d") for d in shopping_sundays]

def generate_ics_calendar(shopping_sundays: list) -> str:
    """
    Generate an ICS calendar file content for shopping sundays.
    
    Args:
        shopping_sundays: List of dates in format 'YYYY-MM-DD'
    
    Returns:
        ICS calendar content as string
    """
    ics_lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//Wolna Niedziela//Shopping Sundays Calendar//EN",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        "X-WR-CALNAME:Shopping Sundays (Niedziele Handlowe)",
        "X-WR-TIMEZONE:Europe/Warsaw",
        "X-WR-CALDESC:Polish shopping sundays when shops are allowed to open",
        "BEGIN:VTIMEZONE",
        "TZID:Europe/Warsaw",
        "BEGIN:STANDARD",
        "DTSTART:19701025T030000",
        "RDATE:19701025T030000",
        "TZOFFSETFROM:+0200",
        "TZOFFSETTO:+0100",
        "TZNAME:CET",
        "END:STANDARD",
        "BEGIN:DAYLIGHT",
        "DTSTART:19700329T020000",
        "RDATE:19700329T020000",
        "TZOFFSETFROM:+0100",
        "TZOFFSETTO:+0200",
        "TZNAME:CEST",
        "END:DAYLIGHT",
        "END:VTIMEZONE",
    ]
    
    # Add calendar entries
    for date_str in shopping_sundays:
        date_obj = datetime.strptime(date_str, "%Y-%m-%d")
        
        # Create a unique ID based on date
        uid = f"shopping-sunday-{date_str}@wolnaniedziela"
        
        # Format date for ICS (YYYYMMDD)
        date_formatted = date_obj.strftime("%Y%m%d")
        
        # Create event - all-day event
        event = [
            "BEGIN:VEVENT",
            f"UID:{uid}",
            f"DTSTAMP:{datetime.now().strftime('%Y%m%dT%H%M%SZ')}",
            f"DTSTART;VALUE=DATE:{date_formatted}",
            f"SUMMARY:Shopping Sunday (Niedziela Handlowa)",
            "DESCRIPTION:Shopping Sunday - shops are allowed to open",
            "CATEGORIES:Shopping,Poland",
            "STATUS:CONFIRMED",
            "TRANSP:TRANSPARENT",
            "END:VEVENT",
        ]
        
        ics_lines.extend(event)
    
    ics_lines.append("END:VCALENDAR")
    
    return "\n".join(ics_lines)

def main():
    """Generate and save the ICS calendar file."""
    # Get current year
    current_year = datetime.now().year
    
    script_dir = Path(__file__).parent.parent
    calendar_file = script_dir / "calendar.ics"
    
    # Calculate shopping sundays for current year
    shopping_sundays = calculate_shopping_sundays(current_year)
    
    print("Generating shopping sundays calendar...")
    print(f"Year: {current_year}")
    print(f"Found {len(shopping_sundays)} shopping sundays")
    
    # Generate ICS content
    ics_content = generate_ics_calendar(shopping_sundays)
    
    # Write to file
    calendar_file.write_text(ics_content)
    print(f"Calendar saved to: {calendar_file}")
    print(f"File size: {len(ics_content)} bytes")
    
    # Also save a JSON version for reference
    json_file = script_dir / "shopping_sundays.json"
    json_data = {
        "year": current_year,
        "count": len(shopping_sundays),
        "dates": shopping_sundays,
        "generated": datetime.now().isoformat(),
    }
    json_file.write_text(json.dumps(json_data, indent=2))
    print(f"JSON reference saved to: {json_file}")

if __name__ == "__main__":
    main()
