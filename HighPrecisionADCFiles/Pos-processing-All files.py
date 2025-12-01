'''
This is a program to process the output data from the Low-cost EMM-ARM test to identify the
first natural frequency and calculate the modulus of elasticity of the cement paste of all the files in a folder.

As the input of this software you should give this following data to the program:

1. Internal diameter of the mold [mm]
2. Mass of the beam = pV [g]
3. Mass on the top of the beam [g]
4. Free span length of the beam [mm]
5. Mold stiffness [Pa.m^4] ( This also can be calculated by this software using the
                             output experimental data of the empty mold)
6. Sampling duration [s]
7. Low-cut-off frequency [Hz] ( The maximum value that this can be is equal to half the sampling frequency-
                               Nyquist theorem)
8. high-cut-off frequency [Hz]
9. Diferença entre tempo de mistura de agua com cimento e o primeiro registro [h]

'''


#Importing the libraries

import numpy as np
import os
from scipy import signal
from scipy.signal import find_peaks
from tkinter.filedialog import askopenfilename

# ** Enter the experimental data

pi=np.pi

#de= 25   # External diameter [mm]
di= 16.5 #* Internal diameter [mm]
mt= 3.1   #* Mass on the top [g]
L=  352  #* Free span length of the beam [mm]
mb= 193.42  #* Mass of the free span of mix beam = pV [g]
dt= 2  #Diferença entre tempo de mistura de agua com cimento e o primeiro registro [h]
m= (33*mb/140)+mt  # Equivalent mass on the top [g]
#I= (pi*((de**4)-(di**4))) / 64    # The moment of inertia of the beam cross-section [mm^4]


# Additional data to compute the modulus of elasticity of the cement paste

EI_mold= 8.2 #* Mold stiffness [Pa.m^4]
#di= 0             # External diameter of the cement paste (Internal diameter of the mold) [mm]
I_cement= ((pi*(di**4)) / 64)/(10**12)   # The moment of inertia of the beam cross-section [m^4]




# ** Loading the data

list_E=[]
list_f=[]
list_T=[]

'''
numpy.loadtxt(fname, dtype = float, comments=’#’, delimiter=None, 
              converters=None, skiprows=0, usecols=None, unpack=False, 
              ndmin=0, encoding=’bytes’, max_rows=None, *, like= None)
'''


for file in os.listdir("Sample 3"):

    data = np.loadtxt(os.path.join("Sample 3", file),skiprows=6)
    time = np.loadtxt(os.path.join("Sample 3", file), skiprows=4)

    # ** Enter  the sampling rate and duration

    DURATION = 5 # Duration [s]
    N = len(data) # Number of data
    SAMPLE_RATE = N/ DURATION # Sampling frequency [Hz] (LENGTH OF VECTOR)

    # ** Enter the Frequency limits

    fc = 50 #Definição da frequência de corte dos filtros (cut-off frequency)  [Hz]
    fc_High = 0 #Definição da frequência de corte dos filtros (cut-off frequency) [Hz]

    #----------------------------------------------------------------------------------------------------------------


    # Defining the time variables

    x=np.linspace(0,DURATION,N, endpoint=False)
    y=data


    # Welch method (Frequency domain variables)

    f, S = signal.welch(y, SAMPLE_RATE, nperseg=3*SAMPLE_RATE)

    S=S*10**8


    # Peak piking
    peaks = find_peaks(S, height=1, threshold=1, distance=1, prominence=1)
    height = peaks[1]['peak_heights']
    peaks_pos=f[peaks[0]]

    h=[i for i in height]
    p=[i for i in peaks_pos]

    # Identify the max

    fp_limits=[i for i in p if fc_High<=i<=fc]
    Sp_limits=[h[i] for i in range(p.index(fp_limits[0]),len(fp_limits)+p.index(fp_limits[0]))]

    max_S = max(Sp_limits)  # Find the maximum y value
    fn = fp_limits[Sp_limits.index(max_S)]  # Find the x value corresponding to the maximum y value


    # Calculate the Modulus of Elasticity

    EI_composite =((2*pi*fn)**2)*m*(L**3)/3/(10**12)
    EI_cement= EI_composite-EI_mold
    E_cement=EI_cement/I_cement /(10**9)
    list_E.append(E_cement)
    #if  list_E[len(list_E)-1] - 0.7 < E_cement:
       # list_E.append(E_cement)

    # Add time to the Modulus of Elasticity

    list_T.append(time[0])
    list_f.append(fn)

#list_T= ((list_T- list_T[0])/3600) + dt


# Salvar os resultados em um arquivo txt


'''
with open("Modulos.txt", "w") as file:  # inserir nome do arquivo no primeiro argumento
    for item in list_E:
        file.write("%s\n" % item)

with open("Tempos.txt", "w") as file:  # inserir nome do arquivo no primeiro argumento
    for item in list_T:
        file.write("%s\n" % item)
        
'''

with open("Results3.txt", "w") as file:

    file.write("E [Gpa], T [h], fn [Hz]\n")

    for index in range(len(list_E)):
        file.write(str(list_E[index]) + "," + str(list_T[index]) + "," + str(list_f[index]) + "\n")
    file.close()



print("Process finished")
