time_str = '1h 45m,360s,25m,30m 120s,2h 60s'
total_minutes = 0
for time_part in time_str.split(','):
    for time in time_part.split():
        if 'h' in time:
            hours = int(time.replace('h', ''))
            total_minutes += hours * 60
        elif 'm' in time:
            minutes = int(time.replace('m', ''))
            total_minutes += minutes
        elif 's' in time:
            seconds = int(time.replace('s', ''))
            total_minutes += seconds // 60
print("Общее количество минут:", total_minutes)