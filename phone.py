import phonenumbers
from phonenumbers import geocoder, carrier, timezone

# Replace with the number you want to track
number = "+255714205294"  # Example Tanzanian number

# Parse number
parsed_number = phonenumbers.parse(number)

# Get region info
region = geocoder.description_for_number(parsed_number, 'en')
provider = carrier.name_for_number(parsed_number, 'en')
timezones = timezone.time_zones_for_number(parsed_number)

print("Region:", region)
print("Carrier:", provider)
print("Time zones:", timezones)