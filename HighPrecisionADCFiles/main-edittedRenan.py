import time
import ADS1256
import RPi.GPIO as GPIO
import sys
import numpy as np
import os
from matplotlib import pyplot as plt
from scipy import signal
from scipy.signal import find_peaks

plt.ion()

def get_latest_file(folder_path):
    """Finds the most recent file in the given folder."""
    files = [os.path.join(folder_path, f) for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f))]
    if not files:
        raise FileNotFoundError(f"No files found in {folder_path}")
    return max(files, key=os.path.getctime)

def processSessionData():
    """Processes the last created file in each sample folder and computes elasticity."""
    base_path = os.path.dirname(os.path.abspath(__file__))
    sample_folders = ["Sample 1", "Sample 2", "Sample 3"]
    
    pi = np.pi
    di = 16.75  # Internal diameter [mm]
    mt = 4.1  # Mass on the top [g]
    L = 350  # Free span length of the beam [mm]
    mb = 188.3707865  # Mass of the free span of mix beam [g]
    m = (33 * mb / 140) + mt  # Equivalent mass on the top [g]
    EI_mold = 15.241350523651628  # Mold stiffness [Pa.m^4]
    I_cement = ((pi * (di**4)) / 64) / (10**12)  # Moment of inertia [m^4]
    
    #fig, axes = plt.subplots(3, 2, figsize=(6, 6))  # 3 rows and 2 columns
    # Flatten the axes array to make it easier to index
    #axes = axes.flatten()
    
    for idx, folder in enumerate(sample_folders):
        folder_path = os.path.join(base_path, folder)
        latest_file = get_latest_file(folder_path)
        print("======================================")
        print(f"Processing file: {latest_file}")
        data = np.loadtxt(latest_file, skiprows=5)
        
        DURATION = 5
        N = len(data)
        SAMPLE_RATE = N / DURATION
        
        fc = 50
        fc_High = 0
        
        x = np.linspace(0, DURATION, N, endpoint=False)
        y = data - np.mean(data[int(len(data) / 2):])
        
        f, S = signal.welch(y, SAMPLE_RATE, nperseg=5 * SAMPLE_RATE)
        S = S * 10**9
        
        peaks = find_peaks(S, height=1, threshold=1, distance=1, prominence=1)
        height = peaks[1]['peak_heights']
        peaks_pos = f[peaks[0]]
        
        fp_limits = [i for i in peaks_pos if fc_High <= i <= fc]
        Sp_limits = [height[i] for i in range(peaks_pos.tolist().index(fp_limits[0]), len(fp_limits) + peaks_pos.tolist().index(fp_limits[0]))]
        
        max_S = max(Sp_limits)
        fn = fp_limits[Sp_limits.index(max_S)]
        
        EI_composite = ((2 * pi * fn) ** 2) * m * (L ** 3) / 3 / (10 ** 12)
        EI_cement = EI_composite - EI_mold
        E_cement = EI_cement / I_cement / (10 ** 9)
        
        print("fn= ", fn, "[Hz]")
        print("EI of the Composite= ", EI_composite, " [Pa.m^4]")
        print("E of the cement paste= ", E_cement, " [GPa]")
        
        # Plot the time-domain graph in the first column of the corresponding row
        #axes[2*idx].plot(x, y)
        #axes[2*idx].set_ylim(-0.5, 0.5)
        #axes[2*idx].set_title(f"Time domain - {folder}")
        #axes[2*idx].set_xlabel('Time [s]',fontsize=6)
        #axes[2*idx].set_ylabel('Acceleration [g]',fontsize=6)
        
        # Plot the frequency-domain graph in the second column of the corresponding row
        '''axes[2*idx + 1].plot(f, S)
        axes[2*idx + 1].set_title(f"Frequency domain - {folder}")
        axes[2*idx + 1].set_xlabel('Frequency [Hz]',fontsize=6)
        axes[2*idx + 1].set_ylabel('PSD [g2/Hz]x10^9',fontsize=6)
        axes[2*idx + 1].set_ylim([-1, max_S + 10000])
        axes[2*idx + 1].set_xlim([fc_High, fc])
        axes[2*idx + 1].scatter(fn, max_S, color='r', label=f"fn= {round(fn,2)} Hz\nE_cement= {round(E_cement,2)} GPa")
        axes[2*idx + 1].legend(fontsize='small')
        '''
    # Adjust layout for better spacing between subplots
    #plt.tight_layout()  # Adjust layout to fit the suptitle
    
    #plt.pause(0.1)
    


print("Script started execution!")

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



    while(i<=2016): # 6 vezes x24 horas x14 dias
        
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
        with open("Sample 1/"+filename+"-Captura_"+str(i),"w") as file: #inserir nome do arquivo no primeiro argumento        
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
        with open("Sample 2/"+filename+"-Captura_"+str(i),"w") as file: #inserir nome do arquivo no primeiro argumento        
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
        with open("Sample 3/"+filename+"-Captura_"+str(i),"w") as file: #inserir nome do arquivo no primeiro argumento        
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
        
        sleepDuration=300
        
        print("======================================")
        print(f"Processing session data")
        try:
            processSessionData()
        except Exception as e:
            print(f"Could not process session data. An error occurred: {e}")
        print("======================================")
        
        for remaining in range(sleepDuration,0,-1):
            print(f"Please wait {remaining} seconds")
            #sys.stdout.write(f"\rPlease wait {remaining} seconds for the next section")
            #sys.stdout.flush()
            time.sleep(1)
        
        plt.close('all')
        
        print("\rTime's up! Moving to the next section.")
        
        #print(f"Please wait {sleepDuration} seconds for the next section")
    
        list1 = []
        list2 = []
        list3 = []
        list4 = []
   
                          
        i=i+1
    
        #time.sleep(sleepDuration) #Gap duration
        
except KeyboardInterrupt:
    GPIO.cleanup()
    print ("\r\nProgram end     ")
    exit() 
        
