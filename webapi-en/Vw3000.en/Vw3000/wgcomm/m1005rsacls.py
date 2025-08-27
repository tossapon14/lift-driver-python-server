# cython:language_level=3
import time
if 82 - 82: Iii1i
if 87 - 87: Ii % i1i1i1111I . Oo / OooOoo * I1Ii1I1 - I1I
from . wgpacket import WGTools
from . mMonitorInfo import mMonitorInfo
if 81 - 81: i1 + ooOOO / oOo0O00 * i1iiIII111 * IiIIii11Ii
if 84 - 84: ooo000 - Ooo0Ooo + iI1iII1I1I1i . IIiIIiIi11I1
def getCommData ( cmdudp , comm ) :
 iI111iiIi11i = 400
 OoOoo0o = 0
 comm . runStatus = - 1
 mMonitorInfo . wgConRPCCommonWebapi . run ( cmdudp , comm )
 while True :
  OoOoo0o += 1
  time . sleep ( 0.001 )
  if OoOoo0o > iI111iiIi11i :
   break
  if comm . runStatus >= 0 :
   if 11 - 11: i1I1 - O000o / O0OO0OooooOo * ii % Ii * i1
   OoOoo0o = 0
   if comm . runStatus == 0 :
    if 9 - 9: i1iiIII111
    if 10 - 10: ooOOO / IIiIIiIi11I1 * O000o / O0OO0OooooOo / O0OO0OooooOo
    if 61 - 61: Ooo0Ooo - I1I
    if 13 - 13: Ooo0Ooo
    return True
 return False
 if 46 - 46: iI1iII1I1I1i - Ii * Oo * Ii
 if 52 - 52: Oo + I1I / O000o / OooOoo - I1Ii1I1 - ooOOO
def getWGRsa ( conSN , comm ) :
 o0OoOOo00OOO = [ False , [ ] , [ ] ]
 i11ii1i1I = comm . getNewXid ( )
 IiI = [ 0 ] * 64
 IiI [ 0 ] = 0x37
 IiI [ 1 ] = 0x94
 WGTools . longToByte ( conSN , IiI , 4 , 4 )
 WGTools . longToByte ( i11ii1i1I , IiI , 40 , 4 )
 if getCommData ( IiI , comm ) :
  o00O000o0 = comm . recv [ 26 ]   # data comm from controller
  print(50,"WGRsa getCommData comm[26]={}".format(hex(o00O000o0)))
  oOoo = comm . recv [ 27 ]
 else :
  return o0OoOOo00OOO
 I1i1Ii = False
 if o00O000o0 == 0x10 :
  Ooo0OO = 0x08068000
 elif o00O000o0 == 0x9 :
  Ooo0OO = 0x08028000
  if comm . recv [ 27 ] < 0x80 :
   if comm . recv [ 21 ] == 0x66 :
    I1i1Ii = True
 else :
  print(63,"WGRsa append conSN",conSN)
  WGRsa . dealtCon . append ( conSN )
  WGRsa . invalidCon . append ( conSN )
  return o0OoOOo00OOO
 I1iIiiIIiIi = [ 0 ] * 1024
 I1iIiiIIiIi [ 0 ] = 0x37
 I1iIiiIIiIi [ 1 ] = 0xb0
 WGTools . longToByte ( conSN , I1iIiiIIiIi , 4 , 4 )
 WGTools . longToByte ( i11ii1i1I , I1iIiiIIiIi , 40 , 4 )
 WGTools . longToByte ( Ooo0OO , I1iIiiIIiIi , 8 , 4 )
 WGTools . longToByte ( 0xaa5555aa , I1iIiiIIiIi , 12 , 4 )
 WGTools . longToByte ( 0x990255aa , I1iIiiIIiIi , 64 , 4 )
 if getCommData ( I1iIiiIIiIi , comm ) :
  i1I11ii = comm . recv
 else :
  if I1i1Ii :
   WGRsa . dealtCon . append ( conSN )
   WGRsa . validCon . append ( conSN )
   if 21 - 21: Iii1i - I1Ii1I1
   return o0OoOOo00OOO
  if o00O000o0 == 0x9 and oOoo < 0xb7 :
   WGRsa . dealtCon . append ( conSN )
   WGRsa . invalidCon . append ( conSN )
   WGRsa . lowversionCon . append ( conSN )
   mMonitorInfo . printCHS ( "The device driver version is too low and needs to be upgraded SN={0: d} Please contact the agent or manufacturer." . format ( conSN ) )
   mMonitorInfo . wglog ( "The device driver version is too low and needs to be upgraded SN={0: d} Please contact the agent or manufacturer." . format ( conSN ) )
   return o0OoOOo00OOO
  return o0OoOOo00OOO
  
 I1iIiiIIiIi = [ 0 ] * 1024
 I1iIiiIIiIi [ 0 ] = 0x37
 I1iIiiIIiIi [ 1 ] = 0xb0
 Ooo0OO = Ooo0OO + 0x400
 WGTools . longToByte ( conSN , I1iIiiIIiIi , 4 , 4 )
 WGTools . longToByte ( i11ii1i1I , I1iIiiIIiIi , 40 , 4 )
 WGTools . longToByte ( Ooo0OO , I1iIiiIIiIi , 8 , 4 )
 WGTools . longToByte ( 0xaa5555aa , I1iIiiIIiIi , 12 , 4 )
 WGTools . longToByte ( 0x990255aa , I1iIiiIIiIi , 64 , 4 )
 if getCommData ( I1iIiiIIiIi , comm ) :
  iIIiii1iI = comm . recv
 else :
  return o0OoOOo00OOO
 OOO = i1I11ii [ 1024 - 128 + 64 + 20 + 4 : 1024 - 128 + 64 + 20 + 4 + 16 ]
 OooOoo0OO0OO0 = iIIiii1iI [ 64 + 20 + 4 : 64 + 20 + 4 + 256 ]
 if 66 - 66: ooo000
 o0OoOOo00OOO = [ True , OOO , OooOoo0OO0OO0 ]
 return o0OoOOo00OOO

def checklowVersionAgain ( conSN , comm ) :

 i11ii1i1I = comm . getNewXid ( )
 IiI = [ 0 ] * 64
 IiI [ 0 ] = 0x37
 IiI [ 1 ] = 0x94
 WGTools . longToByte ( conSN , IiI , 4 , 4 )
 WGTools . longToByte ( i11ii1i1I , IiI , 40 , 4 )
 if getCommData ( IiI , comm ) :
  o00O000o0 = comm . recv [ 26 ]
  oOoo = comm . recv [ 27 ]
 else :
  return
 if o00O000o0 == 0x9 and oOoo >= 0xb7 :
  if 44 - 44: Ooo0Ooo + i1i1i1111I + Iii1i - O000o
  if conSN in WGRsa . lowversionCon :
   WGRsa . dealtCon . remove ( conSN )
   WGRsa . invalidCon . remove ( conSN )
   WGRsa . lowversionCon . remove ( conSN )
  
class WGRsa ( object ) :
 dealtCon = [ ]
 invalidCon = [ ]
 validCon = [ ]
 lowversionCon = [ ]
# dd678faae9ac167bc83abf78e5cb2f3f0688d3a3
