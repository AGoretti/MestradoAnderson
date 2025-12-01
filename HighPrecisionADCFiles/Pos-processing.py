'''
This is a program to process the output data from the Low-cost EMM-ARM test to identify the
first natural frequency and calculate the modulus of elasticity of the cement paste.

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

'''


#Importing the libraries

import numpy as np
from matplotlib import pyplot as plt
#from scipy.fft import fft, fftfreq
from scipy import signal
from scipy.signal import find_peaks
from tkinter.filedialog import askopenfilename

# ** Enter the experimental data

pi=np.pi

#de= 25   # External diameter [mm]
di= 16.5 #* Internal diameter [mm]
mt= 4.1   #* Mass on the top [g]
L=  200 #* Free span length of the beam [mm]
mb= 107.97 #* Mass of the free span of mix beam = pV [g]
m= (33*mb/140)+mt  # Equivalent mass on the top [g]
#I= (pi*((de**4)-(di**4))) / 64    # The moment of inertia of the beam cross-section [mm^4]


# Additional data to compute the modulus of elasticity of the cement paste

EI_mold= 11.12#* Mold stiffness [Pa.m^4]
#di= 0             # External diameter of the cement paste (Internal diameter of the mold) [mm]
I_cement= ((pi*(di**4)) / 64)/(10**12)   # The moment of inertia of the beam cross-section [m^4]




# ** Loading the data

'''
numpy.loadtxt(fname, dtype = float, comments=’#’, delimiter=None, 
              converters=None, skiprows=0, usecols=None, unpack=False, 
              ndmin=0, encoding=’bytes’, max_rows=None, *, like= None)
'''
data = np.loadtxt(askopenfilename(),skiprows=6)

# ** Enter  the sampling rate and duration

DURATION = 5 # Duration [s]
N = len(data) # Number of data
SAMPLE_RATE = N/ DURATION # Sampling frequency [Hz] (LENGTH OF VECTOR)

# ** Enter the Frequency limits

fc = 100 #Definição da frequência de corte dos filtros (cut-off frequency)  [Hz]
fc_High = 5 #Definição da frequência de corte dos filtros (cut-off frequency) [Hz]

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

#print("fp_limits=",fp_limits)
#print("Sp_limits=", Sp_limits)
#print ("fn=",fn)


# Calculate the Modulus of Elasticity

EI_composite =((2*pi*fn)**2)*m*(L**3)/3/(10**12)
EI_cement= EI_composite-EI_mold
E_cement=EI_cement/I_cement /(10**9)

print("fn= ",fn, "[Hz]")
print("EI of the Composite= ", EI_composite, " [Pa.m^4]")
print("E of the cement paste= ", E_cement, " [GPa]")


#Plotting

# Plotting the time domain graph
plt.subplot(1, 2, 1)
plt.plot(x,data)
plt.title("Time domain")
plt.xlabel('Time [s]')
plt.ylabel('Acceleration [g]')


plt.subplot(1, 2, 2)
#fig = plt.figure()
#ax = fig.subplots()
plt.plot(f,S)
plt.title("Frequency domain")
plt.xlabel('Frequency [Hz]')
plt.ylabel('PSD [g^2/Hz]')
plt.ylim([-1, max_S+5])
plt.xlim([fc_High,fc])
plt.scatter(peaks_pos,height, color='r', label= " fn= "+str(round(fn,2))+"Hz \n E_cement= "
                                                + str(round(E_cement,2))+ "GPa")
plt.legend()
plt.show()

