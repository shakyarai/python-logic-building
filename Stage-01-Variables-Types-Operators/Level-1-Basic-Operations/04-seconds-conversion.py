seconds = int(input("Enter the number of seconds:"));
total_minutes = seconds //60
hours = total_minutes // 60
remaining_minutes = total_minutes % 60
remaining_seconds = seconds % 60;
print("Time:", hours, "hours and", remaining_minutes, "mintues and", remaining_seconds, "seconds")