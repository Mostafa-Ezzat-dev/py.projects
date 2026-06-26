import time

def stop_watch() :
    input("press entr the start time")
    start_time = time.time()
    
    
    input("press entr the end time")
    end_time = time.time()
    
    elapsed_time = end_time - start_time
    
    print("elapsed time is : ", round(elapsed_time ,2) ,"seconds")
    
stop_watch()