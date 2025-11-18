import numpy as np
import sys

def getParallel(A, B):
    C = A * B/(A + B)
    return C

def printItems(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}:  {value}")

def getAttributes(instance):
    ListofPrintedSrtings = []
    for key, value in instance.__dict__.items():
        if isinstance(value, float):
            FormattedValue = f'{value:.2e}'
        else:
            FormattedValue = value
        PrintedString = f"{key:25}: {FormattedValue:>18}| "
        ListofPrintedSrtings.append(PrintedString)
    return ListofPrintedSrtings

def printAttributes(*args):
    TupleofItems = []
    ListofPrintedStrings = []
    for arg in args:
        if not TupleofItems:
            TupleofItems = getAttributes(arg)
        else:
            TempList = []
            TupleofItems = zip(TupleofItems,getAttributes(arg))
            for item in TupleofItems:
                TempList.append(''.join(str(element) for element in item))
            TupleofItems = TempList
    ListofPrintedStrings = TupleofItems
    for item in ListofPrintedStrings:
        print(item)
        print(f'{'-' * 45}|-' * len(args))

def clearScreen():
    sys.stdout.write("\033[2J")
    sys.stdout.flush

def moveCursorToTop():
    sys.stdout.write("\033[1;50H")
    sys.stdout.flush()

def findGain(NumberOfMosfets, gm, ro, RD):
    RDown = gm[1] * ro[1] * ro[0]
    RUp = gm[2] * ro[2] * ro[3]
    match NumberOfMosfets:
        case 1:
            Gain = -getParallel(gm[0] * ro[0], RD)
        case 2:
            Gain = -gm[0] * getParallel(RDown, RD)
        case 3:
            Gain = -gm[0] * getParallel(RDown, ro[2])
        case 4:
            Gain = -gm[0] * getParallel(RDown, RUp)
        case _:
            Gain = 'INVALID'
    return Gain

def findRegionOfNMOS(Vds, Vgs, Vto, WL, KN):
    if Vgs < Vto:
        region = 'Cutoff'
        CalculatedDrainCurrent = 0
    elif Vds < Vgs - Vto:
        region = 'Linear'
        CalculatedDrainCurrent = KN * (2 * (Vgs - Vto) * Vds - Vds ** 2)
    else:
        region = 'Saturation'
        CalculatedDrainCurrent = .5 * KN * WL * ((Vgs - Vto) ** 2)
    return region, CalculatedDrainCurrent

def findRegionOfPMOS(Vds, Vgs, Vto, WL, KN):
    if abs(Vgs) < abs(Vto):
        region = 'Cutoff'
        CalculatedDrainCurrent = 0
    elif abs(Vds) < abs(Vgs) - abs(Vto):
        region = 'Linear'
        CalculatedDrainCurrent = KN * (2 * (Vgs - Vto) * Vds - Vds ** 2)
    else:
        region = 'Saturation'
        CalculatedDrainCurrent = .5 * KN * WL * ((Vgs - Vto) ** 2)
    return region, CalculatedDrainCurrent

def findMosfetVoltagesForDrainCurrent(Current, MosfetParams):
    OverdriveVoltages = np.sqrt(2 * Current/np.multiply(MosfetParams[2], MosfetParams[3]))
    GateToSourceVoltages = OverdriveVoltages + MosfetParams[0]
    DrainToSourceVoltages = GateToSourceVoltages + 0.1
    MosfetPotentials = np.array([DrainToSourceVoltages, GateToSourceVoltages])
    return (MosfetPotentials)