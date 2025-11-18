import numpy as np
import functions as fun
import classes as mos

# Parameters
ThresholdVoltages =       np.array([0.70, 0.70, 0.70, 0.70], dtype=float)
ChannelLengthModParams =  np.array([0.01, 0.01, 0.01, 0.01], dtype=float)
TransconductanceParams =  np.array([5e-4, 5e-4, 5e-4, 5e-4], dtype=float)
WidthLengthRatiosParams = np.array([50.0, 50.0, 50.0, 50.0], dtype=float)
MosfetParams =            np.array([ThresholdVoltages, 
                                    ChannelLengthModParams, 
                                    TransconductanceParams, 
                                    WidthLengthRatiosParams], dtype=float)
DesiredCurrent = 100e-3
DesiredGain = 10**(45/20)
Ground = 0

# Potentials
MosfetPotentials = fun.findMosfetVoltagesForDrainCurrent(DesiredCurrent, MosfetParams)
VoltagePotentials= np.array([[2, 1, 0], 
                             [4, 3, 2],
                             [4, 5, 6],
                             [6, 7, 8]])

#Calculations
OutputResistances = 1 / (DesiredCurrent * ChannelLengthModParams)
Transconductances = 2 * TransconductanceParams * MosfetPotentials[0]

Rup = Transconductances[1] * OutputResistances[1] * OutputResistances[0] 
Rdown = Transconductances[2] * OutputResistances[2] * OutputResistances[3]
gm = DesiredGain/fun.getParallel(Rup, Rdown)

#initialize Mosfets
M1 = mos.NewNMOS(MosfetParams[:,0],VoltagePotentials[0])
M2 = mos.NewNMOS(MosfetParams[:,1],VoltagePotentials[1])

fun.printAttributes(M1,M2)
