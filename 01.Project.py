time = int(input ("Enter a Time: "))

# Seconds in an minute - 60
# Seconds in an hour - 3600
# Seconds in a day 86400
# Seconds in a year 31536000

years = time // 31536000
time = time - (years * 31536000)

days = time // 86400
time = time - (days * 86400)

hours = time // 3600
time = time - (hours * 3600)

minutes = time // 60
time = time - (minutes * 60)

seconds = time

print(f"Years: {int(years)}")
print(f"Days: {int(days)}")
print(f"Hours: {int(hours)}")
print(f"Minutes: {int(minutes)}")
print(f"Seconds: {int(seconds)}")