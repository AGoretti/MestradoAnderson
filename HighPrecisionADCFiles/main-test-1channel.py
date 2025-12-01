import time
import ADS1256
import RPi.GPIO as GPIO



try:
    ADC = ADS1256.ADS1256()
    ADC.ADS1256_init()
    

    while(1):
        
        ADC_Value = ADC.ADS1256_GetChannalValue(7)
        
        v=ADC_Value*5.0/0x7fffff
        a=(v-1.65)/0.3
        
        print(a)
        time.sleep(2)
        


        
            
except KeyboardInterrupt:
    GPIO.cleanup()
    print ("\r\nProgram end     ")
    exit()    