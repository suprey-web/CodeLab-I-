# Configuration for security
password = "12345"
attempts_left = 5

# Loop until correct password or no attempts remain
while attempts_left > 0:
    entry = input(f"Password required ({attempts_left} left): ")
    
    if entry == password:
        print("Access Granted.")
        break
    else:
        attempts_left -= 1
        print("Wrong password.")

# Trigger alert if limit is reached
if attempts_left == 0:
    print("Maximum attempts reached. Alerting the authorities!")