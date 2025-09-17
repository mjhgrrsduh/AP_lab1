# Read input values
t = int(input())
h = int(input())
m = int(input())

# Calculate total minutes from midnight
start_minutes = h * 60 + m

# Calculate time for alarm in total minutes
alarm_minutes = start_minutes + t

# Calculate alarm hour and minute
alarm_hour = alarm_minutes // 60
alarm_minute = alarm_minutes % 60

# Print results
print("Години будильника:", alarm_hour)
print("Хвилини будильника:", alarm_minute)