import time 

def countdown_timer(duration_seconds): # defines a reusable function 
    while duration_seconds > 0: 
        minutes, seconds = divmod(duration_seconds, 60) # calculates minutes and remaining seconds says that a min is 60 sec
        timer_display = f"{minutes:02d} : {seconds:02d}"  # formats the time 
        print(timer_display, end='\r') # prints timer display 
        time.sleep(1) # pause for 1 second 
        duration_seconds -= 1
    print("Times up")

countdown_duration = int(input("Enter your time in seconds: "))
countdown_timer(countdown_duration) # With the value aquired from the previous line run the fuction with it 
