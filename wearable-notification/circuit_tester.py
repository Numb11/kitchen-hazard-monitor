from machine import Pin, PWM
import time

buzzer = PWM(Pin(6))
buzzer.freq(200)



pwm_test_levels = {
    
    "20%": int(65535 * 0.2),
    "40%": int(65535 * 0.4),
    "60%": int(65535 * 0.6),
    "80%": int(65535 * 0.8),
    "100%": 65535,
}

results = []

while True:
    for percentage, pwm in pwm_test_levels.items():
        print("Testing at", percentage)
        
        buzzer.duty_u16(pwm)
        time.sleep(3)
        recorded = input("Results recorded? (Y/N)")
        if recorded == "Y":
            buzzer.duty_u16(0)
            print("Pausing test")
            time.sleep(1)
            print("Starting test in 3")
            time.sleep(3)
