def greeting_bot(name, time_of_day):
    if time_of_day < 0 or time_of_day > 24:
        return "That is an invalid time"
    elif time_of_day <=11:
        return f" Good morning, {name}"
    elif time_of_day <=16:
        return f"Good afternoon, {name}!"
    else:
        return f"Good evening, {name}!"
    
    

print(greeting_bot("michelle" ,200))    