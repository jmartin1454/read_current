#!/usr/bin/python3

# Connect to the Agilent 34411A multimeter

import pyvisa
rm = pyvisa.ResourceManager('@py')
print(rm.list_resources())
# ('ASRL1::INSTR', 'ASRL2::INSTR', 'GPIB0::12::INSTR')
inst = rm.open_resource('USB0::2391::2567::MY48002584::0::INSTR')
print(inst.query("*IDN?"))

# Configure to read current

inst.write("CONF:CURR:DC")

import time

for i in range(10):
    time.sleep(1)
    print(inst.query("READ?"))
