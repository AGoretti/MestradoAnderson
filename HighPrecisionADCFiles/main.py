import time
import ADS1256
import RPi.GPIO as GPIO
import sys




try:
    ADC = ADS1256.ADS1256()
    ADC.ADS1256_init()
    
    list1 = []
    list2 = []
    list3 = []
    #list4 = []


    i=1    

    GPIO.setwarnings(False)
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(6, GPIO.OUT)
    GPIO.setup(13, GPIO.OUT)
    GPIO.setup(19, GPIO.OUT)
    #GPIO.setup(26, GPIO.OUT)



    while(i<=2016): # 6 vezes por hora x24 horas x14 dias
        
        #time.sleep(0.5)
        DURATION = 5
    
        GPIO.output(6,0)
        time.sleep(0.02)
        GPIO.output(6,1)
        #time.sleep(0.05)
        
        t_end = time.time() + DURATION # Sampling Duration
    
        print("Starting sample 1...")
        
        while time.time() < t_end:
        
            v1=ADC.ADS1256_GetChannalValue(7)*5.0/0x7fffff
            a1= (v1-1.65)/0.3
            
            list1.append(a1)
            
            
        filename = time.strftime("%Y-%m-%d-%H-%M-%S")
        with open("/home/pi/Desktop/High precison ADC files/Sample 1/"+filename+" - Captura "+str(i),"w") as file: #inserir nome do arquivo no primeiro argumento        
            file.write("This is file number "+str(i)+"\n")

            c1= len(list1)
            freq1 = c1/DURATION
            f1= str(round(freq1, 1))
            file.write(str(c1) + " catches" "\n")
            file.write("Frequency = " + f1 + " Hz" "\n")
            file.write("Sampling duration = "+ str(DURATION)+'s \n')
            file.write(str(t_end)+"\n")
            file.write(str(f1)+"\n")
        
            for item in list1:
                file.write("%s\n" % item)
                
        time.sleep(1)
        
        #--------------------------------------------------------------------------------
        
        
        GPIO.output(13,0)
        time.sleep(0.02)
        GPIO.output(13,1)
        #time.sleep(0.05)
        
        t_end = time.time() + DURATION # Sampling Duration
        
        print("Starting sample 2...")
    
        while time.time() < t_end:
        
            v2=ADC.ADS1256_GetChannalValue(6)*5.0/0x7fffff
            a2= (v2-1.65)/0.3
            
            list2.append(a2)
            
            
        filename = time.strftime("%Y-%m-%d-%H-%M-%S")
        with open("/home/pi/Desktop/High precison ADC files/Sample 2/"+filename+" - Captura "+str(i),"w") as file: #inserir nome do arquivo no primeiro argumento        
            file.write("This is file number "+str(i)+"\n")

            c2= len(list2)
            freq2 = c2/DURATION
            f2= str(round(freq2, 1))
            file.write(str(c2) + " catches" "\n")
            file.write("Frequency = " + f2 + " Hz" "\n")
            file.write("Sampling duration = "+ str(DURATION)+'s \n')
            file.write(str(t_end)+"\n")
            file.write(str(f2)+"\n")
        
            for item in list2:
                file.write("%s\n" % item)
                
        time.sleep(1)
        
        #-----------------------------------------------------------------------------------------
        
        GPIO.output(19,0)
        time.sleep(0.02)
        GPIO.output(19,1)
        #time.sleep(0.05)
        
        t_end = time.time() + DURATION # Sampling Duration
        
        print("Starting sample 3...")
        
        while time.time() < t_end:
        
            v3=ADC.ADS1256_GetChannalValue(5)*5.0/0x7fffff
            a3= (v3-1.65)/0.3
            
            list3.append(a3)
            
            
        filename = time.strftime("%Y-%m-%d-%H-%M-%S")
        with open("/home/pi/Desktop/High precison ADC files/Sample 3/"+filename+" - Captura "+str(i),"w") as file: #inserir nome do arquivo no primeiro argumento        
            file.write("This is file number "+str(i)+"\n")

            c3= len(list3)
            freq3 = c3/DURATION
            f3= str(round(freq3, 1))
            file.write(str(c3) + " catches" "\n")
            file.write("Frequency = " + f3 + " Hz" "\n")
            file.write("Sampling duration = "+ str(DURATION)+'s \n')
            file.write(str(t_end)+"\n")
            file.write(str(f3)+"\n")
        
            for item in list3:
                file.write("%s\n" % item)
                
        sleepDuration=60
        
        for remaining in range(sleepDuration,0,-1):
            sys.stdout.write(f"\rPlease wait {remaining} seconds for the next section")
            sys.stdout.flush()
            time.sleep(1)
        
        print("\rTime's up! Moving to the next section.")
        
        list1 = []
        list2 = []
        list3 = []
        list4 = []
   
                          
        i=i+1
    
        #time.sleep(6) #Gap duration
        
except KeyboardInterrupt:
    GPIO.cleanup()
    print ("\r\nProgram end     ")
    exit() 
        