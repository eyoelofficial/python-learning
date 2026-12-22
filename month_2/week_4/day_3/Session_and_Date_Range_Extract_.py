from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

start_uct = datetime(2026, 5, 15, 0, 0, tzinfo=timezone.utc)

end_uct = start_uct + timedelta(hours=5)

ny_tz = ZoneInfo("America/New_York")
start_ny = start_uct.astimezone(ny_tz)
end_ny = end_uct.astimezone(ny_tz)

print(f"utc: {start_uct} to {end_uct}")
print(f"NY: {start_ny} to end: {end_ny}")
print(ny_tz)

numbers = [1,2,3,4,5,6,7,8,9,0,1,2,3,4,5,6,7,8,9,0]

window = slice(3, 8)  
print(numbers[window]) 