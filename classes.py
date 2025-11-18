import functions as fun


#Mosfet Parameters = [ThresholdVoltages, ChannelLengthModParams, TransconductanceParams, WidthLengthRatios]

class Mosfet:
    NumberOfMosfets = 0
    ListofMosfets = []

    def __init__(self, MosfetParams, VoltagePotentials):
        Mosfet.NumberOfMosfets += 1
        self.name =                  f'M{Mosfet.NumberOfMosfets}'
        self.ThresholdVoltage =      MosfetParams[0]
        self.ChannelLengthModParam = MosfetParams[1]
        self.TransconductanceParam = MosfetParams[2]
        self.LengthWidthRatio =      MosfetParams[3]
        self.DrainToSourceVoltage =  VoltagePotentials[0]
        self.GateToSourceVoltage =   VoltagePotentials[1]

class NMOS(Mosfet):
    def __init__(self, MosfetParams, VoltagePotentials, SourcePotential):
        Mosfet.ListofMosfets.append(self)
        super().__init__(MosfetParams, VoltagePotentials)
        self.Region, self.DrainCurrent = fun.findRegionOfNMOS(self.DrainToSourceVoltage, 
                                                              self.GateToSourceVoltage, 
                                                              self.ThresholdVoltage, 
                                                              self.LengthWidthRatio, 
                                                              self.TransconductanceParam)
        self.SourcePotential = SourcePotential
        self.DrainPotential  = self.DrainToSourceVoltage + SourcePotential
        self.GatePotential   = self.GateToSourceVoltage  + SourcePotential
        self.Transconductance = 2 * self.ChannelLengthModParam * (self.GateToSourceVoltage - self.ThresholdVoltage)
        self.IntrinsicResistance = 1 / (self. TransconductanceParam * self.DrainCurrent)

    def recalculate(self, GateTosSourceVoltage, DrainToSourceVoltage):
        self.GateToSourceVoltage = GateTosSourceVoltage
        self.DrainToSourceVoltage = DrainToSourceVoltage
        self.Region, self.DrainCurrent = fun.findRegionOfNMOS(self.DrainToSourceVoltage, 
                                                              self.GateToSourceVoltage, 
                                                              self.ThresholdVoltage, 
                                                              self.LengthWidthRatio, 
                                                              self.TransconductanceParam)
        self.DrainPotential  = self.DrainToSourceVoltage + self.SourcePotential
        self.GatePotential   = self.GateToSourceVoltage  + self.SourcePotential
        self.Transconductance = 2 * self.ChannelLengthModParam * (self.GateToSourceVoltage - self.ThresholdVoltage)
        self.IntrinsicResistance = 1 / (self. TransconductanceParam * self.DrainCurrent)

class PMOS(Mosfet):
    def __init__(self, MosfetParams, VoltagePotentials, DrainPotential):
        Mosfet.ListofMosfets.append(self)
        super().__init__(MosfetParams, VoltagePotentials)
        self.Region, self.DrainCurrent = fun.findRegionOfPMOS(self.DrainToSourceVoltage, 
                                                              self.GateToSourceVoltage, 
                                                              self.ThresholdVoltage, 
                                                              self.LengthWidthRatio,
                                                              self.TransconductanceParam)
        self.DrainPotential = DrainPotential
        self.SourcePotential  = self.DrainToSourceVoltage + DrainPotential
        self.GatePotential   = self.SourcePotential - self.GateToSourceVoltage
        self.Transconductance = 2 * self.ChannelLengthModParam * (self.GateToSourceVoltage - self.ThresholdVoltage)
        self.IntrinsicResistance = 1 / (self. TransconductanceParam * self.DrainCurrent)

class NewMosfet():

    def __init__(self, MosfetParams, VoltagePotentials):
        self.name =                  f'M{Mosfet.NumberOfMosfets}'
        self.ThresholdVoltage =      MosfetParams[0]
        self.ChannelLengthModParam = MosfetParams[1]
        self.TransconductanceParam = MosfetParams[2]
        self.LengthWidthRatio =      MosfetParams[3]
        self.DrainPotential =        VoltagePotentials[0]
        self.GatePotential =         VoltagePotentials[1]
        self.SourcePotiential =      VoltagePotentials[2]
        self.DrainToSourceVoltage =  self.DrainPotential - self.SourcePotiential
        self.GatetoSourceVoltage =   self.GatePotential - self.SourcePotiential

class NewNMOS(Mosfet):
    def __init__(self, MosfetParams, VoltagePotentials):

        super().__init__(MosfetParams, VoltagePotentials)
        self.Region, self.DrainCurrent = fun.findRegionOfNMOS(self.DrainToSourceVoltage, 
                                                              self.GateToSourceVoltage, 
                                                              self.ThresholdVoltage, 
                                                              self.LengthWidthRatio, 
                                                              self.TransconductanceParam)
        self.Transconductance = 2 * self.ChannelLengthModParam * (self.GateToSourceVoltage - self.ThresholdVoltage)
        self.IntrinsicResistance = 1 / (self. TransconductanceParam * self.DrainCurrent)