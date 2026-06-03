import time 
def get_time ():
    now = time.time()
    days = int (now // (60 * 60 * 24))
    days_remainder = now % (60 * 60 * 24)
    hours = days_remainder // (60 * 60)
    hours_remainder = days_remainder % (60 * 60)
    minutes = int(hours_remainder // 60)
    seconds = hours_remainder % 60
    print (f" {days} days {hours} horas {minutes} minutos {seconds:02}segundos se passaram desde a época")
    
get_time()
    
    
