# Date of birth
dob = (17, 5, 2003)

day = dob[0]
month = dob[1]
year = dob[2]
# ------------------------
# 'Zeller's' Formula
# ------------------------
m = month
y = year
if m < 3:
    m += 12
    y -= 1
K = y % 100
J = y // 100
h = (day + ((13 * (m + 1)) // 5) + K + (K // 4) + (J // 4) + (5 * J)) % 7
weekdays = [
    "Saturday",
    "Sunday",
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday"
]
birth_day = weekdays[h]
# ------------------------
# Leap year checker
# ------------------------
def leap_year(year):
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    if year % 4 == 0:
        return True
    return False
# ------------------------
# Number of days in a month
# ------------------------
def days_in_month(month, year):
    month_days = [31, 28, 31, 30, 31, 30,
                  31, 31, 30, 31, 30, 31]
    if month == 2 and leap_year(year):
        return 29
    return month_days[month - 1]
# Example current date
today_day = 17
today_month = 6
today_year = 2026
# ------------------------
# Convert date to total days
# ------------------------
def total_days(day, month, year):
    total = 0
    for y in range(1, year):
        if leap_year(y):
            total += 366
        else:
            total += 365
    for m in range(1, month):
        total += days_in_month(m, year)
    total += day
    return total
days_old = total_days(
    today_day,
    today_month,
    today_year
) - total_days(
    day,
    month,
    year
)
# Next birthday
next_birthday_year = today_year
if (today_month > month) or (today_month == month and today_day > day):
    next_birthday_year += 1

days_to_birthday = (
    total_days(day, month, next_birthday_year)
    - total_days(today_day, today_month, today_year)
)
print("-" * 40)
print("BIRTHDAY REPORT")
print("-" * 40)
print("Date of Birth :", dob)
print("Day Born      :", birth_day)
print("Days Old      :", days_old)
print("Days To Birthday :", days_to_birthday)
print("-" * 40)


       # Question 4:
"""List your 10 favourite songs as tuples: `(title, artist, duration_seconds, genre)`. Find total duration in hh:mm:ss, all unique genres as a set, the longest and shortest track, songs over 3 minutes, and how many songs each artist appears in."""

# (title, artist, duration_seconds, genre)
songs = [
    ("Blinding Lights", "The Weeknd", 200, "Pop"),
    ("Shape of You", "Ed Sheeran", 233, "Pop"),
    ("Bohemian Rhapsody", "Queen", 354, "Rock"),
    ("Believer", "Imagine Dragons", 204, "Rock"),
    ("Levitating", "Dua Lipa", 203, "Pop"),
    ("Lose Yourself", "Eminem", 326, "Hip-Hop"),
    ("Someone Like You", "Adele", 285, "Soul"),
    ("Thunder", "Imagine Dragons", 187, "Rock"),
    ("Bad Guy", "Billie Eilish", 194, "Alternative"),
    ("Hello", "Adele", 295, "Soul")
]

# -------------------------------------------------
# Total duration
# -------------------------------------------------
total_seconds = sum(song[2] for song in songs)

hours = total_seconds // 3600
minutes = (total_seconds % 3600) // 60
seconds = total_seconds % 60

# -------------------------------------------------
# Unique genres
# -------------------------------------------------
genres = {song[3] for song in songs}

# -------------------------------------------------
# Longest and shortest tracks
# -------------------------------------------------
longest_track = max(songs, key=lambda song: song[2])
shortest_track = min(songs, key=lambda song: song[2])

# -------------------------------------------------
# Songs over 3 minutes (>180 seconds)
# -------------------------------------------------
over_3_minutes = [song for song in songs if song[2] > 180]

# -------------------------------------------------
# Count songs per artist
# -------------------------------------------------
artist_counts = {}

for title, artist, duration, genre in songs:
    artist_counts[artist] = artist_counts.get(artist, 0) + 1

# -------------------------------------------------
# Report
# -------------------------------------------------
print("=" * 60)
print("SONG COLLECTION REPORT")
print("=" * 60)

print("\nSongs:")
for title, artist, duration, genre in songs:
    print(f"{title:20} | {artist:15} | {duration:3}s | {genre}")

print("\nTotal Duration:")
print(f"{hours:02d}:{minutes:02d}:{seconds:02d}")

print("\nUnique Genres:")
for genre in sorted(genres):
    print("-", genre)

print("\nLongest Track:")
print(
    f"{longest_track[0]} by {longest_track[1]} "
    f"({longest_track[2]} seconds)"
)

print("\nShortest Track:")
print(
    f"{shortest_track[0]} by {shortest_track[1]} "
    f"({shortest_track[2]} seconds)"
)

print("\nSongs Over 3 Minutes:")
for title, artist, duration, genre in over_3_minutes:
    print(f"- {title} ({duration}s)")

print("\nSongs Per Artist:")
for artist, count in sorted(artist_counts.items()):
    print(f"{artist}: {count}")

print("=" * 60)



#  QUESTION 2


from datetime import date

# Current year
current_year = date.today().year

# List of buildings: (building_name, type, year_built)
buildings = [
    ("Central Library", "Library", 1985),
    ("City Hall", "Government", 1972),
    ("Sunrise Mall", "Commercial", 2005),
    ("Greenwood School", "Educational", 1998),
    ("Sky Tower", "Office", 2018),
    ("St. Mary's Church", "Religious", 1960),
    ("Riverside Hospital", "Healthcare", 2010),
    ("Heritage Museum", "Museum", 1950)
]

# Find oldest building
oldest_building = min(buildings, key=lambda b: b[2])

# Find unique building types
unique_types = {building[1] for building in buildings}

# Buildings built after 2000
after_2000 = [building for building in buildings if building[2] > 2000]

# Average age
ages = [current_year - building[2] for building in buildings]
average_age = sum(ages) / len(ages)

# Print report
print("=" * 50)
print("STREET BUILDINGS REPORT")
print("=" * 50)

print("\nAll Buildings:")
for name, btype, year in buildings:
    print(f"- {name:20} | {btype:12} | Built: {year}")

print("\nOldest Building:")
print(f"{oldest_building[0]} ({oldest_building[1]}) - Built in {oldest_building[2]}")

print("\nUnique Building Types:")
for btype in sorted(unique_types):
    print(f"- {btype}")

print("\nBuildings Built After 2000:")
for name, btype, year in after_2000:
    print(f"- {name} ({btype}) - {year}")

print(f"\nAverage Building Age: {average_age:.2f} years")

print("\nBuilding Ages:")
for name, btype, year in buildings:
    age = current_year - year
    print(f"- {name}: {age} years old")

print("=" * 50)




# QUESTION 3:

"""Create a list of at least 15 contact names from your own phone. Deliberately repeat 5 with slight variations (e.g. "Tunde" and "tunde " with a trailing space). Write a program that cleans whitespace, normalises case, detects duplicates using sets, and prints a cleaned contact list with a duplicate report."""



# Contact list with deliberate duplicates
contacts = [
    "Tunde",
    "tunde ",
    " Mary",
    "MARY",
    "John",
    "john ",
    "Aisha",
    "AISHA ",
    "Chinedu",
    " chinedu",
    "Grace",
    "Michael",
    "David",
    "Esther",
    "Samuel",
    "Ngozi",
    "Peter",
    "Blessing",
    "Emeka",
    "Ruth"
]

print("ORIGINAL CONTACTS")
print("-" * 40)
for contact in contacts:
    print(repr(contact))

# Clean contacts: remove extra spaces and normalize case
cleaned_contacts = [contact.strip().title() for contact in contacts]

# Detect duplicates
seen = set()
duplicates = set()
unique_contacts = []

for contact in cleaned_contacts:
    if contact in seen:
        duplicates.add(contact)
    else:
        seen.add(contact)
        unique_contacts.append(contact)

# Report
print("\n" + "=" * 50)
print("CLEANED CONTACT REPORT")
print("=" * 50)

print("\nTotal Original Contacts:", len(contacts))
print("Unique Contacts:", len(unique_contacts))
print("Duplicate Contacts Found:", len(duplicates))

print("\nCLEANED CONTACT LIST")
print("-" * 40)
for contact in sorted(unique_contacts):
    print(contact)

print("\nDUPLICATE REPORT")
print("-" * 40)

if duplicates:
    for contact in sorted(duplicates):
        count = cleaned_contacts.count(contact)
        print(f"{contact} appeared {count} times")
else:
    print("No duplicates found")

print("\nSET OF UNIQUE CONTACTS")
print("-" * 40)
print(set(unique_contacts))