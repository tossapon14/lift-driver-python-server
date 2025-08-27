# cython:language_level=3
import configparser
import http
if 82 - 82: Iii1i
import sys
import threading
import time
import binascii
import json
import logging
import time
if 87 - 87: Ii % i1i1i1111I . Oo / OooOoo * I1Ii1I1 - I1I
if 81 - 81: i1 + ooOOO / oOo0O00 * i1iiIII111 * IiIIii11Ii
if 84 - 84: ooo000 - Ooo0Ooo + iI1iII1I1I1i . IIiIIiIi11I1
if 98 - 98: I11iiIi11i1I % oOO
from collections import deque
from http . client import HTTPConnection
from queue import Queue
if 31 - 31: i1I
if 9 - 9: IiI11Ii111 / oOo0O00 / IiIIii11Ii - I11iiIi11i1I - iI1iII1I1I1i
if 16 - 16: i1i1i1111I / i1iiIII111
from twisted . internet . protocol import DatagramProtocol
if 3 - 3: i1 % i1 % i1i1i1111I . Ii * i1
from twisted . internet import defer
if 9 - 9: i1iiIII111
if 10 - 10: ooOOO / IIiIIiIi11I1 * oOO / i1I / i1I
from . wgpacket import WGControllerinfo , WGCommand , wgGlobal , WGPacket
if 61 - 61: Ooo0Ooo - I1I
if 13 - 13: Ooo0Ooo
import os
if 46 - 46: iI1iII1I1I1i - Ii * Oo * Ii
if 52 - 52: Oo + I1I / oOO / OooOoo - I1Ii1I1 - ooOOO
class wgcontrollerDoorStatus ( object ) :
 sn = 0
 ds1 = 0
 ds2 = 0
 ds3 = 0
 ds4 = 0
 refreshTimeFrom1970 = time . time ( )
 appError = 0
 warndoor = ( 0 , 0 , 0 , 0 )
 forceClosedWarn = 0
 fireWarn = 0
 externboardValue = 0
 externboardExisted = 0
 refreshTimeFrom1970MQTT = time . time ( )
 if 60 - 60: iI1iII1I1I1i . oOO
 if 13 - 13: oOO
class wgConRPCLongTime ( DatagramProtocol ) :
 runStatus = - 1
 _Global_xid = 0
 _xid = 0
 recv = None
 debugSendCnt = 0
 debugRecvCnt = 0
 if 2 - 2: i1
 if 22 - 22: IIiIIiIi11I1 - ooo000 / I1Ii1I1 . ooo000
 if 1 - 1: iI1iII1I1I1i + Ooo0Ooo + oOO * IIiIIiIi11I1
 if 20 - 20: I1I + Ii
 if 75 - 75: Ii % i1iiIII111 * Ii . IIiIIiIi11I1 % I11iiIi11i1I % I1Ii1I1
 if 8 - 8: I1Ii1I1 . IiI11Ii111 . i1 . Oo - i1I
 if 32 - 32: Ii % i1i1i1111I % i1I - I11iiIi11i1I % i1iiIII111
 if 34 - 34: i1iiIII111 * i1
 if 34 - 34: oOo0O00 / i1iiIII111 - Iii1i . iI1iII1I1I1i
 if 80 - 80: i1i1i1111I . I1I % ooOOO % IiIIii11Ii / i1i1i1111I
 def __init__ ( self ) :
  self . command = None
  self . port = 0
  self . ip = None
  self . runticks = time . time ( )
  if 32 - 32: I1Ii1I1 + oOO - oOo0O00
 def getNewXid ( self ) :
  wgConRPCLongTime . _Global_xid = wgConRPCLongTime . _Global_xid + 1
  if ( ( wgConRPCLongTime . _Global_xid >= 0x4fffffff ) or ( wgConRPCLongTime . _Global_xid < 0x40000001 ) ) :
   wgConRPCLongTime . _Global_xid = 0x40000001
  self . _xid = wgConRPCLongTime . _Global_xid
  return self . _xid
  if 79 - 79: Iii1i % oOO * Oo + ooOOO / Oo . oOO
 def startProtocol ( self ) :
  pass
  if 20 - 20: IiI11Ii111 + i1iiIII111 / I1I
 def run ( self , ip , port , command ) :
  self . runStatus = - 1
  self . ip = ip
  self . port = port
  self . command = command
  self . tryagain ( )
  if 88 - 88: I11iiIi11i1I + ooOOO - i1i1i1111I . Ooo0Ooo * Ii + Iii1i
 def tryagain ( self ) :
  self . transport . write ( self . command , ( self . ip , self . port ) )
  if wgGlobal . debugWEBAPI :
   wgConRPCLongTime . debugSendCnt = wgConRPCLongTime . debugSendCnt + 1
   mMonitorInfo . printCHS ( "wgConRPC Send: {} 发送 {}#  {}" . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) ,
 wgConRPCLongTime . debugSendCnt ,
 binascii . hexlify ( self . command ) ) )
   mMonitorInfo . wglog (
 "wgConRPC Send: {} 发送 {}#  {}" . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) ,
 wgConRPCLongTime . debugSendCnt ,
 binascii . hexlify ( self . command ) ) )
   if 43 - 43: ooOOO * I1Ii1I1
   if 95 - 95: Ooo0Ooo % Iii1i % i1i1i1111I . OooOoo
 cmdWithResponseLocbyte8 = [ 0x40 ,
 0x50 ,
 0x52 ,
 0x54 ,
 0x56 ,
 0xB2 ,
 0x8a , 0x88 ,
 0xcc ,
 0x8e ,
 0
 ]
 if 70 - 70: IiIIii11Ii
 def datagramReceived ( self , data , addr ) :
  self . runticks = time . time ( )
  if 75 - 75: Ooo0Ooo / Ii / IiIIii11Ii + IiIIii11Ii . I1I
  if wgGlobal . debugWEBAPI :
   wgConRPCLongTime . debugRecvCnt = wgConRPCLongTime . debugRecvCnt + 1
   mMonitorInfo . printCHS (
 "wgConRPC datagramReceived: {} 接收 {}#  {}" . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) ,
 wgConRPCLongTime . debugRecvCnt , binascii . hexlify (
 data ) ) )
   mMonitorInfo . wglog ( "wgConRPC datagramReceived: {} 接收 {}#  {}" . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) ,
 wgConRPCLongTime . debugRecvCnt ,
 binascii . hexlify (
 data ) ) )
  if len ( data ) % 64 == 0 :
   print("mMonitorInfo 128",data)
   i1I11ii = WGPacket ( data , addr )
   if i1I11ii . controllerSN == 0 :
    if 21 - 21: Iii1i - I1Ii1I1
    self . runStatus = 2
   elif i1I11ii . sid == self . _xid :
    if 95 - 95: i1 - I1Ii1I1 + Oo
    self . recv = data
    self . runStatus = 0
    if i1I11ii . cmdtype == 0 :
     if 49 - 49: IIiIIiIi11I1
     pass
    elif i1I11ii . functionID in self . cmdWithResponseLocbyte8 :
     if data [ 8 ] == 1 :
      if 29 - 29: IiIIii11Ii - oOo0O00
      self . runStatus = 0
     else :
      if 30 - 30: I1I . ooo000
      self . runStatus = 1
   del i1I11ii
   if 43 - 43: ooOOO . I11iiIi11i1I + ooo000
   if 87 - 87: Iii1i + ooOOO . i1I / Ii + Oo
def DealUDPQueue4AHTTP ( ) :
 while True :
  if mMonitorInfo . UDPQueue4AHTTP . __len__ ( ) > 0 :
   i1I11ii = mMonitorInfo . UDPQueue4AHTTP . popleft ( )
   if mMonitorInfo . sendByHttp ( i1I11ii ) is None :
    mMonitorInfo . UDPQueue4AHTTP . clear ( )
    time . sleep ( 3 )
  else :
   time . sleep ( 0.001 )
   try :
    OOO00oO0oOo0O = mMonitorInfo . taskqueueUDPQueue4AHTTP . get (
 block = True )
    mMonitorInfo . taskqueueUDPQueue4AHTTP . task_done ( )
   except Exception as iIi1I1I :
    pass
    if 85 - 85: oOo0O00
    if 65 - 65: Ooo0Ooo * ooo000 + oOo0O00
def DealUDPQueue4BHTTP ( ) :
 while True :
  if mMonitorInfo . UDPQueue4BHTTP . __len__ ( ) > 0 :
   i1I11ii = mMonitorInfo . UDPQueue4BHTTP . popleft ( )
   if mMonitorInfo . sendByHttps ( i1I11ii ) is None :
    mMonitorInfo . UDPQueue4BHTTP . clear ( )
    time . sleep ( 3 )
  else :
   time . sleep ( 0.001 )
   try :
    OOO00oO0oOo0O = mMonitorInfo . taskqueueUDPQueue4BHTTP . get (
 block = True )
    mMonitorInfo . taskqueueUDPQueue4BHTTP . task_done ( )
   except Exception as iIi1I1I :
    pass
    if 71 - 71: Ooo0Ooo / ooo000
    if 87 - 87: IiI11Ii111 / oOo0O00 % oOO - oOo0O00 . I1I + Ooo0Ooo
class mMonitorInfo ( object ) :
 watchingController = dict ( )
 refreshTimeFrom1970 = time . time ( )
 if 75 - 75: i1iiIII111 * iI1iII1I1I1i - I1I - IIiIIiIi11I1 % I1Ii1I1
 ws = None
 mqttclient = None
 bSendByMQTT = False
 wgConRPC4MQTT = None
 wgroot_logger = None
 wgchs_logger = None
 if 85 - 85: oOo0O00
 wgConRPCCommonWebapi = None
 websocketHeartCycle = 30
 backupLogfile = 0
 memAllocMaxMB = 300
 OnlyVirtualCardOpenDoor = 0
 if 66 - 66: IiI11Ii111 * i1i1i1111I + oOo0O00 / I1I / Iii1i / Ii
 bSearchController = 0
 arrwgControllerCenter2023 = [ ]
 arrwgControllerCenter2023Port = [ ]
 if 32 - 32: i1i1i1111I % Ooo0Ooo - i1I * I1I
 if 92 - 92: IIiIIiIi11I1 - i1 - Iii1i / Ooo0Ooo . I1Ii1I1 / I11iiIi11i1I
 mqtt_timesMaxInOneSecond = 100
 mqtt_englishTopic = 0
 mqtt_cycle_seconds = 30
 allowErrWrite4mqtt_on_disconnect = 0
 if 60 - 60: oOO
 if 32 - 32: iI1iII1I1I1i
 wsudp = None
 bSendBywsudp = 0
 if 18 - 18: I11iiIi11i1I * IiI11Ii111 % iI1iII1I1I1i + IiI11Ii111
 if 93 - 93: oOO - I1Ii1I1 - IIiIIiIi11I1 * ooOOO - i1
 if 82 - 82: IIiIIiIi11I1 % i1 * ooOOO
 if 57 - 57: oOo0O00
 if 31 - 31: i1iiIII111 + i1i1i1111I % OooOoo
 if 20 - 20: OooOoo - I1I
 taskqueueUDPQueue4AHTTP = Queue ( )
 taskqueueUDPQueue4BHTTP = Queue ( )
 if 9 - 9: i1iiIII111 - iI1iII1I1I1i % Ii - I1I
 if 54 - 54: Iii1i % ooo000 % Iii1i - IiIIii11Ii
 wgFrmADCT3000 = None
 def mqttclientpublish ( topic , payload = None , qos = 0 , retain = False , properties = None ) :
  if 39 - 39: oOO - oOO * i1 % IIiIIiIi11I1
  if 29 - 29: IIiIIiIi11I1 - ooo000 . i1iiIII111
  if 86 - 86: I1Ii1I1 - OooOoo - oOO % ooo000 . i1I % Iii1i
  if 11 - 11: OooOoo - I1Ii1I1 - ooOOO . i1iiIII111 - iI1iII1I1I1i / i1iiIII111
  if 44 - 44: Ooo0Ooo + i1i1i1111I + Iii1i - oOO
  if 7 - 7: i1i1i1111I / Ii * Iii1i
  if 32 - 32: IiI11Ii111 . OooOoo
  if 31 - 31: Oo - i1I
  try :
   mMonitorInfo . mqttclient . publish ( topic , payload , qos )
   if 28 - 28: ooOOO * I1Ii1I1 + IiI11Ii111 % Oo
   if 100 - 100: Oo + i1I
   if 4 - 4: ooo000 % I1I - i1i1i1111I
   if 76 - 76: i1 * oOo0O00 . IiI11Ii111 * i1I . IiIIii11Ii . oOO
   if 55 - 55: i1i1i1111I + i1iiIII111 % Ooo0Ooo . Oo - IiIIii11Ii - iI1iII1I1I1i
   if 91 - 91: I1Ii1I1 - I11iiIi11i1I
  except Exception as iIi1I1I :
   print ( iIi1I1I )
   mMonitorInfo . wglog ( "mqttclientpublish--Error-1:" )
   mMonitorInfo . wglog ( iIi1I1I )
   mMonitorInfo . wglog ( topic )
   mMonitorInfo . wglog ( payload )
   if 84 - 84: oOO % iI1iII1I1I1i - Ooo0Ooo
   if 94 - 94: i1iiIII111 + i1i1i1111I / iI1iII1I1I1i + iI1iII1I1I1i / i1I
   if 79 - 79: i1iiIII111 - IIiIIiIi11I1 . I1Ii1I1 + I1I - ooOOO + i1iiIII111
 def detailOfDS ( ds ) :
  Oo0ooo0OO0 = ( {
 'SN' : ds . sn ,
  'Door1#' : 'Closed' if ds . ds1 == 0 else 'Open' ,
 'Door2#' : 'Closed' if ds . ds2 == 0 else 'Open' ,
 'Door3#' : 'Closed' if ds . ds3 == 0 else 'Open' ,
 'Door4#' : 'Closed' if ds . ds4 == 0 else 'Open' ,
 'RefreshTime' : time . strftime ( "%Y-%m-%d %H:%M:%S" , time . localtime ( ds . refreshTimeFrom1970 ) ) ,
 } )
  I1IIiiIiI1iI = ds . sn
  if ds . externboardExisted == 1 :
   if I1IIiiIiI1iI >= 300000000 :
    Oo0ooo0OO0 = ( {
 'SN' : ds . sn ,
    'Door1#' : 'Closed' if ds . ds1 == 0 else 'Open' ,
 'Door2#' : 'Closed' if ds . ds2 == 0 else 'Open' ,
 'Door3#' : 'Closed' if ds . ds3 == 0 else 'Open' ,
 'Door4#' : 'Closed' if ds . ds4 == 0 else 'Open' ,

    'ExternOutput1' : 'NormalClosed' if ( ds . externboardValue & 0x1 ) == 0 else 'NormalOpen' ,
 'ExternOutput2' : 'NormalClosed' if ( ds . externboardValue & 0x2 ) == 0 else 'NormalOpen' ,
 'ExternOutput3' : 'NormalClosed' if ( ds . externboardValue & 0x4 ) == 0 else 'NormalOpen' ,
 'ExternOutput4' : 'NormalClosed' if ( ds . externboardValue & 0x8 ) == 0 else 'NormalOpen' ,
 'ExternInput1' : 'Connected' if ( ds . externboardValue & 0x10 ) != 0 else 'Unconnected' ,
 'ExternInput2' : 'Connected' if ( ds . externboardValue & 0x20 ) != 0 else 'Unconnected' ,
 'ExternInput3' : 'Connected' if ( ds . externboardValue & 0x40 ) != 0 else 'Unconnected' ,
 'ExternInput4' : 'Connected' if ( ds . externboardValue & 0x80 ) == 0 else 'Unconnected' ,
 'Fire' : 'Deactive' if ds . fireWarn == 0 else 'Active' ,
 'RefreshTime' : time . strftime ( "%Y-%m-%d %H:%M:%S" , time . localtime ( ds . refreshTimeFrom1970 ) ) ,
 } )
   elif I1IIiiIiI1iI >= 200000000 :
    if 85 - 85: IIiIIiIi11I1 + I11iiIi11i1I % Ooo0Ooo + oOO * i1iiIII111
    Oo0ooo0OO0 = ( {
 'SN' : ds . sn ,
    'Door1#' : 'Closed' if ds . ds1 == 0 else 'Open' ,
 'Door2#' : 'Closed' if ds . ds2 == 0 else 'Open' ,

    'ExternOutput1' : 'NormalClosed' if ( ds . externboardValue & 0x1 ) == 0 else 'NormalOpen' ,
 'ExternOutput2' : 'NormalClosed' if ( ds . externboardValue & 0x2 ) == 0 else 'NormalOpen' ,
 'ExternOutput3' : 'NormalClosed' if ( ds . externboardValue & 0x4 ) == 0 else 'NormalOpen' ,
 'ExternOutput4' : 'NormalClosed' if ( ds . externboardValue & 0x8 ) == 0 else 'NormalOpen' ,
 'ExternInput1' : 'Connected' if ( ds . externboardValue & 0x10 ) != 0 else 'Unconnected' ,
 'ExternInput2' : 'Connected' if ( ds . externboardValue & 0x20 ) != 0 else 'Unconnected' ,
 'ExternInput3' : 'Connected' if ( ds . externboardValue & 0x40 ) != 0 else 'Unconnected' ,
 'ExternInput4' : 'Connected' if ( ds . externboardValue & 0x80 ) == 0 else 'Unconnected' ,
 'Fire' : 'Deactive' if ds . fireWarn == 0 else 'Active' ,
 'RefreshTime' : time . strftime ( "%Y-%m-%d %H:%M:%S" , time . localtime ( ds . refreshTimeFrom1970 ) ) ,
 } )
   elif I1IIiiIiI1iI >= 100000000 :
    if 46 - 46: ooOOO - ooOOO + Oo / I1I * Oo + oOO
    Oo0ooo0OO0 = ( {
 'SN' : ds . sn ,
    'Door1#' : 'Closed' if ds . ds1 == 0 else 'Open' ,

    'ExternOutput1' : 'NormalClosed' if ( ds . externboardValue & 0x1 ) == 0 else 'NormalOpen' ,
 'ExternOutput2' : 'NormalClosed' if ( ds . externboardValue & 0x2 ) == 0 else 'NormalOpen' ,
 'ExternOutput3' : 'NormalClosed' if ( ds . externboardValue & 0x4 ) == 0 else 'NormalOpen' ,
 'ExternOutput4' : 'NormalClosed' if ( ds . externboardValue & 0x8 ) == 0 else 'NormalOpen' ,
 'ExternInput1' : 'Connected' if ( ds . externboardValue & 0x10 ) != 0 else 'Unconnected' ,
 'ExternInput2' : 'Connected' if ( ds . externboardValue & 0x20 ) != 0 else 'Unconnected' ,
 'ExternInput3' : 'Connected' if ( ds . externboardValue & 0x40 ) != 0 else 'Unconnected' ,
 'ExternInput4' : 'Connected' if ( ds . externboardValue & 0x80 ) == 0 else 'Unconnected' ,
 'Fire' : 'Deactive' if ds . fireWarn == 0 else 'Active' ,
 'RefreshTime' : time . strftime ( "%Y-%m-%d %H:%M:%S" , time . localtime ( ds . refreshTimeFrom1970 ) ) ,
 } )
    if ( I1IIiiIiI1iI >= 170000000 ) and ( I1IIiiIiI1iI <= 179999999 ) :
     pass
  else :
   if I1IIiiIiI1iI >= 300000000 :
    pass
   elif I1IIiiIiI1iI >= 200000000 :
    if 98 - 98: I1I / IIiIIiIi11I1 / i1I + IiI11Ii111 % Oo + I1I
    Oo0ooo0OO0 = ( {
 'SN' : ds . sn ,
    'Door1#' : 'Closed' if ds . ds1 == 0 else 'Open' ,
 'Door2#' : 'Closed' if ds . ds2 == 0 else 'Open' ,
 'RefreshTime' : time . strftime ( "%Y-%m-%d %H:%M:%S" , time . localtime ( ds . refreshTimeFrom1970 ) ) ,
 } )
   elif I1IIiiIiI1iI >= 100000000 :
    if 38 - 38: I1Ii1I1 + oOo0O00
    Oo0ooo0OO0 = ( {
 'SN' : ds . sn ,
    'Door1#' : 'Closed' if ds . ds1 == 0 else 'Open' ,
 'RefreshTime' : time . strftime ( "%Y-%m-%d %H:%M:%S" , time . localtime ( ds . refreshTimeFrom1970 ) ) ,
 } )
    if ( I1IIiiIiI1iI >= 170000000 ) and ( I1IIiiIiI1iI <= 179999999 ) :
     pass
  return Oo0ooo0OO0
  if 2 - 2: OooOoo % Ii + oOO . OooOoo + IIiIIiIi11I1 * Oo
 def detailOfDSandWarn ( ds ) :
  Oo0ooo0OO0 = ( {
 'SN' : ds . sn ,
  'ds' : ( ds . ds1 , ds . ds2 , ds . ds3 , ds . ds4 ) ,
  'appError' : ds . appError ,
  'warndoor' : ds . warndoor ,
  'forceClosedWarn' : ds . forceClosedWarn ,
  'fireWarn' : ds . fireWarn ,
  'refreshtime' : time . strftime ( "%Y-%m-%d %H:%M:%S" , time . localtime ( ds . refreshTimeFrom1970 ) ) ,
 } )
  return Oo0ooo0OO0
  if 2 - 2: IIiIIiIi11I1 + iI1iII1I1I1i - I1Ii1I1 + ooOOO . IIiIIiIi11I1
 onesecondsent4MQTT = 0
 lastsendtick4MQTT = time . time ( )
 if 15 - 15: ooo000
 def sendMQTTHeartBeat ( doorstatus ) :
  if mMonitorInfo . bSendByMQTT :
   if mMonitorInfo . lastsendtick4MQTT + 1 > time . time ( ) :
    if mMonitorInfo . onesecondsent4MQTT > mMonitorInfo . mqtt_timesMaxInOneSecond :
     return
   else :
    mMonitorInfo . onesecondsent4MQTT = 0
    mMonitorInfo . lastsendtick4MQTT = time . time ( )
   mMonitorInfo . onesecondsent4MQTT += 1
   if 63 - 63: i1I
   i1Ii = doorstatus
   iI111i1III = "{0:d},{1:d}" . format ( i1Ii . sn , i1Ii . ds1 )
   if i1Ii . sn > 400000000 :
    iI111i1III = "{0:d},{1:d},{2:d},{3:d},{4:d}" . format ( i1Ii . sn , i1Ii . ds1 , i1Ii . ds2 , i1Ii . ds3 , i1Ii . ds4 )
   elif i1Ii . sn > 200000000 :
    iI111i1III = "{0:d},{1:d},{2:d}" . format ( i1Ii . sn , i1Ii . ds1 , i1Ii . ds2 , i1Ii )
   O00o00 = 'DoorStatus'
   iiI1iiii1iii = 'HeartBeat'
   if mMonitorInfo . mqtt_englishTopic > 0 :
    O00o00 = 'menzhuangtai'
    iiI1iiii1iii = 'xintiaobao'
    if 53 - 53: IiI11Ii111 * oOo0O00 - i1 . oOo0O00
    if 91 - 91: iI1iII1I1I1i * i1 . ooOOO
    if 81 - 81: I1I * Oo - i1 % OooOoo * ooOOO
    if 19 - 19: Ii
   mMonitorInfo . mqttclientpublish ( O00o00 , payload = iI111i1III ,
 qos = 0 )
   Oo0ooo0OO0 = mMonitorInfo . detailOfDS ( doorstatus )
   if 22 - 22: i1I % iI1iII1I1I1i + Oo
   if 60 - 60: ooo000 + I11iiIi11i1I + IIiIIiIi11I1 % i1i1i1111I - Ii % Ooo0Ooo
   if 95 - 95: ooOOO % i1i1i1111I . i1
   mMonitorInfo . mqttclientpublish ( iiI1iiii1iii , payload = ( json . dumps ( Oo0ooo0OO0 , sort_keys = False ) ) ,
 qos = 0 )
   i1Ii . refreshTimeFrom1970MQTT = time . time ( )
   if 87 - 87: Iii1i % ooOOO * Ii % IIiIIiIi11I1 / I11iiIi11i1I
   if 84 - 84: I1Ii1I1 + Ooo0Ooo % IIiIIiIi11I1 * i1i1i1111I
   if 61 - 61: i1iiIII111 - Oo + I1Ii1I1
   if 43 - 43: IIiIIiIi11I1 * ooo000 + Ii % iI1iII1I1I1i
   if 12 - 12: i1iiIII111 + ooo000 . I11iiIi11i1I
   if 1 - 1: iI1iII1I1I1i % Ii - I11iiIi11i1I / IiI11Ii111 + iI1iII1I1I1i - Ii
   if 27 - 27: OooOoo % iI1iII1I1I1i + IIiIIiIi11I1
   if 16 - 16: IiI11Ii111
   if 31 - 31: oOo0O00 / Iii1i % Ooo0Ooo % i1 . iI1iII1I1I1i . Oo
   if 83 - 83: oOo0O00 - I11iiIi11i1I
 def updateDSInfo ( sn , data ) :
  i1Ii = wgcontrollerDoorStatus ( )
  i1Ii . sn = sn
  i1Ii . ds1 = data [ 28 ]
  i1Ii . ds2 = data [ 29 ]
  i1Ii . ds3 = data [ 30 ]
  i1Ii . ds4 = data [ 31 ]
  i1Ii . refreshTimeFrom1970 = time . time ( )
  i1Ii . appError = data [ 36 ]
  i1Ii . warndoor = (
 ( ( data [ 49 ] >> 4 ) & 1 ) , ( ( data [ 49 ] >> 5 ) & 1 ) , ( ( data [ 49 ] >> 6 ) & 1 ) ,
 ( ( data [ 49 ] >> 7 ) & 1 ) )
  i1Ii . forceClosedWarn = ( ( data [ 50 ] >> 0 ) & 1 )
  i1Ii . fireWarn = ( ( data [ 50 ] >> 1 ) & 1 )
  i1Ii . externboardValue = data [ 54 ]
  i1Ii . externboardExisted = 1 if ( data [ 50 ] & 0x80 ) > 0 else 0
  if 91 - 91: IIiIIiIi11I1 - i1 - iI1iII1I1I1i
  I111i = mMonitorInfo . watchingController . get ( sn )
  mMonitorInfo . refreshTimeFrom1970 = time . time ( )
  if 9 - 9: i1iiIII111 - ooOOO % Iii1i
  if not ( I111i is None ) :
   if 37 - 37: i1I + IIiIIiIi11I1 % iI1iII1I1I1i / IIiIIiIi11I1 % i1iiIII111 + oOO
   if ( ( I111i . ds1 == i1Ii . ds1 ) and ( I111i . ds2 == i1Ii . ds2 ) and ( I111i . ds3 == i1Ii . ds3 ) and ( I111i . ds4 == i1Ii . ds4 )
 and ( I111i . appError == i1Ii . appError ) and ( I111i . warndoor == i1Ii . warndoor )
 and ( I111i . forceClosedWarn == i1Ii . forceClosedWarn ) and (
 I111i . fireWarn == i1Ii . fireWarn )
 and (
 i1Ii . externboardExisted == I111i . externboardExisted and I111i . externboardValue == i1Ii . externboardValue ) ) :
    I111i . refreshTimeFrom1970 = time . time ( )
    if 98 - 98: iI1iII1I1I1i - I1I + i1 * ooo000 % i1
    if I111i . refreshTimeFrom1970MQTT + mMonitorInfo . mqtt_cycle_seconds < time . time ( ) :
     mMonitorInfo . sendMQTTHeartBeat ( i1Ii )
    return None
  mMonitorInfo . watchingController [ sn ] = i1Ii
  if 100 - 100: i1iiIII111 . IIiIIiIi11I1 * ooo000 * ooo000
  if 85 - 85: IIiIIiIi11I1 / OooOoo . i1I % Oo + Oo - I11iiIi11i1I
  if 59 - 59: OooOoo
  if 53 - 53: i1i1i1111I / ooOOO - IiI11Ii111 + ooo000 * i1i1i1111I * i1iiIII111
  O0O0o0oo00Oo = False
  if not ( mMonitorInfo . ws is None ) :
   if mMonitorInfo . ws . count > 0 :
    O0O0o0oo00Oo = True
  if O0O0o0oo00Oo or mMonitorInfo . bSendByMQTT :
   if O0O0o0oo00Oo :
    Oo0ooo0OO0 = mMonitorInfo . detailOfDS ( i1Ii )
    mMonitorInfo . ws . broadcast (
 bytes ( json . dumps ( [ Oo0ooo0OO0 ] , sort_keys = False , indent = 4 ) , encoding = 'utf8' ) )
   mMonitorInfo . sendMQTTHeartBeat ( i1Ii )
   if 96 - 96: Ooo0Ooo
  return i1Ii
  if 13 - 13: Oo * I1Ii1I1 - oOo0O00 * Ii . Ii + oOo0O00
  if 46 - 46: OooOoo - I11iiIi11i1I / Ooo0Ooo
 def getAllControllerDSInfo ( notuse = None ) :
  ii1I = [ ]
  if 80 - 80: IIiIIiIi11I1 / OooOoo % iI1iII1I1I1i / ooOOO * ooOOO - Iii1i
  for O0ooOO0O0O0O in list ( mMonitorInfo . watchingController . keys ( ) ) :
   i1Ii = mMonitorInfo . watchingController [ O0ooOO0O0O0O ]
   Oo0ooo0OO0 = mMonitorInfo . detailOfDS ( i1Ii )
   ii1I . append ( Oo0ooo0OO0 )
  if len ( ii1I ) > 0 :
   return bytes ( json . dumps ( ii1I , sort_keys = False , indent = 4 ) , encoding = 'utf8' )
  return None
  if 59 - 59: ooo000 / Oo - i1
  if 49 - 49: i1I + oOo0O00 + ooo000 . Iii1i + i1I
  if 88 - 88: IiI11Ii111 . IIiIIiIi11I1 * i1 + IiIIii11Ii % I1I / IiI11Ii111
 def getAllControllerDSInfoBy20 ( sended ) :
  ii1I = [ ]
  if 33 - 33: OooOoo * Oo * Ii * iI1iII1I1I1i + i1I . IiIIii11Ii
  for O0ooOO0O0O0O in list ( mMonitorInfo . watchingController . keys ( ) ) :
   if O0ooOO0O0O0O in sended :
    continue
   sended . append ( O0ooOO0O0O0O )
   i1Ii = mMonitorInfo . watchingController [ O0ooOO0O0O0O ]
   Oo0ooo0OO0 = mMonitorInfo . detailOfDS ( i1Ii )
   ii1I . append ( Oo0ooo0OO0 )
  if len ( ii1I ) > 0 :
   return bytes ( json . dumps ( ii1I , sort_keys = False , indent = 4 ) , encoding = 'utf8' )
  return None
  if 94 - 94: oOo0O00 . i1iiIII111
  if 96 - 96: I1I / oOO / I11iiIi11i1I + I11iiIi11i1I
  if 35 - 35: IIiIIiIi11I1 + oOo0O00
 def sendSwipes ( wginfo , startIndex ) :
  if 96 - 96: iI1iII1I1I1i . OooOoo . i1
  if 87 - 87: ooo000 * IiIIii11Ii % ooo000 . ooOOO . Oo % iI1iII1I1I1i
  if 48 - 48: ooOOO * ooo000 % IiIIii11Ii * i1 . Iii1i - IiI11Ii111
  if 72 - 72: i1 % i1i1i1111I * iI1iII1I1I1i
  if 90 - 90: Ooo0Ooo * OooOoo . Ii
  if 5 - 5: Oo - i1 . oOO
  if 18 - 18: IiIIii11Ii - oOO * i1I - OooOoo
  if 54 - 54: IIiIIiIi11I1 . Ooo0Ooo % Ii + IiIIii11Ii * iI1iII1I1I1i / iI1iII1I1I1i
  O0O0o0oo00Oo = False
  if 31 - 31: IiIIii11Ii . IiIIii11Ii % Ii
  OoOo0 = False
  if ( mMonitorInfo . ASendRecordSwipe | mMonitorInfo . BSendRecordSwipe |
 mMonitorInfo . ASendRecordOther | mMonitorInfo . BSendRecordOther |
 mMonitorInfo . ASendRecordWarn | mMonitorInfo . BSendRecordWarn | mMonitorInfo . ASendRecordSwipeInvalid |
 mMonitorInfo . BSendRecordSwipeInvalid ) > 0 :
   OoOo0 = True
  if not ( mMonitorInfo . ws is None ) :
   if mMonitorInfo . ws . count > 0 :
    O0O0o0oo00Oo = True
    if 28 - 28: IiI11Ii111 * Ii . i1 + i1I / i1i1i1111I / oOO
  if O0O0o0oo00Oo or mMonitorInfo . bSendByMQTT or OoOo0 or mMonitorInfo . bSendBywsudp > 0 :
   iIi1i = [ ]
   if 36 - 36: oOO / ooOOO
   wginfo . getNewSwipeJSON ( startIndex , iIi1i )
   if len ( iIi1i ) > 0 :
    Oo0ooo0OO0 = iIi1i
    if O0O0o0oo00Oo :
     mMonitorInfo . ws . broadcast (
 bytes ( json . dumps ( Oo0ooo0OO0 , sort_keys = False , indent = 4 ) , encoding = 'utf8' ) )
    if mMonitorInfo . bSendByMQTT :
     if 23 - 23: Iii1i
     if 17 - 17: IiIIii11Ii
     if 31 - 31: Iii1i + ooOOO / OooOoo . Ooo0Ooo * I11iiIi11i1I
     if 15 - 15: IIiIIiIi11I1 . IiIIii11Ii - i1I % iI1iII1I1I1i . i1 % IiI11Ii111
     I1iiIII1i = 'Swipe'
     OoO = 'RemoteOpenRecord'
     iI11 = 'RemoteOpenRecord'
     O0OO00Oo0o0 = 'OtherRecord'
     if mMonitorInfo . mqtt_englishTopic > 0 :
      I1iiIII1i = 'shuaka'
      OoO = 'yuanchengkaimenjilu'
      iI11 = 'baojing'
      O0OO00Oo0o0 = 'qita'
     for IiIIIII1i in range ( 0 , len ( iIi1i ) ) :
      if iIi1i [ IiIIIII1i ] [ 'RecordType' ] == 1 :
       if 41 - 41: ooOOO + OooOoo + IIiIIiIi11I1 * i1i1i1111I
       if 12 - 12: i1i1i1111I
       if 56 - 56: IiIIii11Ii
       if 17 - 17: i1I . oOO % Oo + IiIIii11Ii - Ooo0Ooo
       if 93 - 93: oOo0O00
       mMonitorInfo . mqttclientpublish ( I1iiIII1i ,
 payload = ( json . dumps ( iIi1i [ IiIIIII1i ] , sort_keys = False ) ) ,
 qos = 0 )
      elif iIi1i [ IiIIIII1i ] [ 'RecordType' ] == 2 :
       if 77 - 77: Oo + I11iiIi11i1I % I1I
       if 20 - 20: i1 - IiIIii11Ii . IiIIii11Ii % ooOOO . i1 % Ooo0Ooo
       if 72 - 72: oOO % IiI11Ii111 . ooOOO * I1Ii1I1 . ooOOO
       if 90 - 90: IiIIii11Ii + I1Ii1I1 . OooOoo
       mMonitorInfo . mqttclientpublish ( O0OO00Oo0o0 , payload = ( json . dumps ( iIi1i [ IiIIIII1i ] , sort_keys = False ) ) ,
 qos = 0 )
       if iIi1i [ IiIIIII1i ] [ 'Description' ] == 'Remote Open Door' :
        if 73 - 73: i1i1i1111I - Iii1i / I11iiIi11i1I . ooo000 / iI1iII1I1I1i - i1iiIII111
        if 21 - 21: i1iiIII111 + IiI11Ii111 % i1i1i1111I
        iI111i1III = "{0:d},{1:d}" . format ( iIi1i [ IiIIIII1i ] [ 'SN' ] , iIi1i [ IiIIIII1i ] [ 'DoorNO' ] )
        if 7 - 7: IiI11Ii111 / Ii
        if 87 - 87: ooOOO
        if 57 - 57: IIiIIiIi11I1 - iI1iII1I1I1i % ooOOO - I11iiIi11i1I / IiIIii11Ii . Ooo0Ooo
        if 15 - 15: i1I * I11iiIi11i1I - oOo0O00
        mMonitorInfo . mqttclientpublish ( OoO , payload = iI111i1III ,
 qos = 0 )
        if 6 - 6: IiI11Ii111 - Ii
        if 1 - 1: I1I + OooOoo
      elif iIi1i [ IiIIIII1i ] [ 'RecordType' ] == 3 :
       if 98 - 98: i1iiIII111 + Iii1i . IIiIIiIi11I1
       if 96 - 96: OooOoo / oOO - i1 * I11iiIi11i1I
       if 72 - 72: i1i1i1111I + Ii - Iii1i - i1i1i1111I - i1I + Ooo0Ooo
       if 74 - 74: Ooo0Ooo * Oo + Iii1i - i1iiIII111
       if 22 - 22: IiIIii11Ii - Ooo0Ooo . i1 . i1I - ooo000
       mMonitorInfo . mqttclientpublish ( iI11 ,
 payload = ( json . dumps ( iIi1i [ IiIIIII1i ] , sort_keys = False ) ) ,
 qos = 0 )
    if OoOo0 :
     for IiIIIII1i in range ( 0 , len ( iIi1i ) ) :
      I1IiIi = (
 {
 "jsonrpc" : "2.0" ,
 "method" : "RealData" ,
 "params" : [
 iIi1i [ IiIIIII1i ]
 ] ,
 "id" : 1001
 } )
      i1iII11iii = False
      Ii1i1 = False
      if iIi1i [ IiIIIII1i ] [ 'RecordType' ] == 1 :
       i1iII11iii = mMonitorInfo . ASendRecordSwipe > 0
       Ii1i1 = mMonitorInfo . BSendRecordSwipe > 0
       if iIi1i [ IiIIIII1i ] [ 'Valid' ] != "Pass" :
        i1iII11iii = i1iII11iii or ( mMonitorInfo . ASendRecordSwipeInvalid > 0 )
        Ii1i1 = Ii1i1 or ( mMonitorInfo . BSendRecordSwipeInvalid > 0 )
      elif iIi1i [ IiIIIII1i ] [ 'RecordType' ] == 2 :
       i1iII11iii = mMonitorInfo . ASendRecordOther > 0
       Ii1i1 = mMonitorInfo . BSendRecordOther > 0
      elif iIi1i [ IiIIIII1i ] [ 'RecordType' ] == 3 :
       i1iII11iii = mMonitorInfo . ASendRecordWarn > 0
       Ii1i1 = mMonitorInfo . BSendRecordWarn > 0
       if 10 - 10: IIiIIiIi11I1 * iI1iII1I1I1i
       if 97 - 97: iI1iII1I1I1i % i1I * IiI11Ii111 * i1iiIII111 + OooOoo
       if 57 - 57: IIiIIiIi11I1
       if 57 - 57: ooOOO + Ii % I11iiIi11i1I + oOo0O00 . iI1iII1I1I1i - Ii
       if 8 - 8: i1i1i1111I + i1i1i1111I * IiI11Ii111
       if 77 - 77: iI1iII1I1I1i - oOO % Ii * i1I - I1I
       if 42 - 42: I11iiIi11i1I - Ii / Oo - i1i1i1111I + I11iiIi11i1I
       if 83 - 83: i1 . iI1iII1I1I1i
       if 57 - 57: IiI11Ii111 % IiIIii11Ii / oOo0O00 + Ooo0Ooo - i1iiIII111
      if i1iII11iii > 0 :
       mMonitorInfo . UDPQueue4AHTTP . append (
 bytes ( json . dumps ( I1IiIi , sort_keys = False , indent = 4 ) , encoding = 'utf8' ) )
       if mMonitorInfo . taskqueueUDPQueue4AHTTP . empty ( ) :
        mMonitorInfo . taskqueueUDPQueue4AHTTP . put ( "UDPQueue4AHTTP" )
      if Ii1i1 > 0 :
       mMonitorInfo . UDPQueue4BHTTP . append (
 bytes ( json . dumps ( I1IiIi , sort_keys = False , indent = 4 ) , encoding = 'utf8' ) )
       if mMonitorInfo . taskqueueUDPQueue4BHTTP . empty ( ) :
        mMonitorInfo . taskqueueUDPQueue4BHTTP . put ( "UDPQueue4BHTTP" )
    if mMonitorInfo . bSendBywsudp > 0 :
     for IiIIIII1i in range ( 0 , len ( iIi1i ) ) :
      I1IiIi = (
 {
 "jsonrpc" : "2.0" ,
 "method" : "RealData" ,
 "params" : [
 iIi1i [ IiIIIII1i ]
 ] ,
 "id" : 1001
 } )
      mMonitorInfo . wsudp . UDPQueue4DingyueWS . append ( bytes ( json . dumps ( I1IiIi , sort_keys = False , indent = 4 ) , encoding = 'utf8' ) )
     if mMonitorInfo . wsudp . taskqueueWGControllerCenterUDPWS . empty ( ) :
      mMonitorInfo . wsudp . taskqueueWGControllerCenterUDPWS . put ( 10010039 )
      if 87 - 87: i1iiIII111 . i1iiIII111 . oOO . ooo000 * oOo0O00
 def sendQRCode ( wgpkt ) :
  O0O0o0oo00Oo = False
  if 33 - 33: IiI11Ii111 * i1iiIII111 / i1I . OooOoo * oOo0O00 + ooo000
  if not ( mMonitorInfo . ws is None ) :
   if mMonitorInfo . ws . count > 0 :
    O0O0o0oo00Oo = True
  if O0O0o0oo00Oo or mMonitorInfo . bSendByMQTT :
   i1I1Ii = WGControllerinfo ( wgpkt . commandData , ( "0.0.0.0" , 0 ) )
   if i1I1Ii . recordIndex >= 1 :
    iIi1i = [ ]
    IIiIIiiIIi = str ( binascii . hexlify ( i1I1Ii . commandData [ 64 : 64 + i1I1Ii . recordIndex ] ) , encoding = 'UTF-8' )
    iiIi = ""
    try :
     iiIi = str ( i1I1Ii . commandData [ 64 : 64 + i1I1Ii . recordIndex ] , encoding = "utf-8" )
    except Exception as Ii1Iiii11i1 :
     pass
     pass
    oO00oO0O = ( {
 "SN" : i1I1Ii . controllerSN ,
 'PrimitHexData' : IIiIIiiIIi ,
 'ConvertedToString' : iiIi ,
 'Time' : i1I1Ii . timeOfCon . strftime ( "%Y-%m-%d %H:%M:%S" ) ,
 'DoorNO' : i1I1Ii . recordDoorNO ,

    # i1 - i1 % IIiIIiIi11I1 + IiIIii11Ii / i1I * iI1iII1I1I1i
    'InExit' : 'In' if i1I1Ii . commandData [ 15 ] == 1 else 'Exit' ,
    'SerialNumber' : i1I1Ii . sid
 } )
    iIi1i . append ( oO00oO0O )
    Oo0ooo0OO0 = iIi1i
    if 60 - 60: I11iiIi11i1I - Ooo0Ooo % I1Ii1I1
    if O0O0o0oo00Oo :
     mMonitorInfo . ws . broadcast (
 bytes ( json . dumps ( Oo0ooo0OO0 , sort_keys = False , indent = 4 ) , encoding = 'utf8' ) )
    if mMonitorInfo . bSendByMQTT :
     ii1II1 = 'QRCode'
     if mMonitorInfo . mqtt_englishTopic > 0 :
      ii1II1 = 'erweima'
      if 14 - 14: Oo % i1i1i1111I + ooOOO / I11iiIi11i1I - Ooo0Ooo / i1i1i1111I
      if 29 - 29: Iii1i + Ii - I11iiIi11i1I - IiIIii11Ii
      if 31 - 31: IiIIii11Ii . Iii1i / Oo + i1iiIII111
      if 19 - 19: oOo0O00 . IIiIIiIi11I1
      if 90 - 90: IIiIIiIi11I1 * iI1iII1I1I1i
     mMonitorInfo . mqttclientpublish ( ii1II1 , payload = ( json . dumps ( Oo0ooo0OO0 , sort_keys = False ) ) ,
 qos = 0 )
     if 79 - 79: i1i1i1111I
     if 3 - 3: OooOoo / IiI11Ii111 % I11iiIi11i1I
  if mMonitorInfo . ASendQR > 0 or mMonitorInfo . BSendQR > 0 :
   i1I1Ii = WGControllerinfo ( wgpkt . commandData , ( "0.0.0.0" , 0 ) )
   if i1I1Ii . recordIndex >= 1 :
    iiIi = ""
    try :
     iiIi = str ( i1I1Ii . commandData [ 64 : 64 + i1I1Ii . recordIndex ] , encoding = "utf-8" )
    except Exception as Ii1Iiii11i1 :
     pass
     pass
     return
    oO00oO0O = ( {
 "jsonrpc" : "2.0" ,
 "method" : "RealData" ,
 "params" : [
 {
 "SN" : i1I1Ii . controllerSN ,
 "QRCodeInformation" : iiIi ,
 'Time' : i1I1Ii . timeOfCon . strftime ( "%Y-%m-%d %H:%M:%S" ) ,
 'DoorNO' : i1I1Ii . recordDoorNO ,
 'InExit' : 'In' if i1I1Ii . commandData [ 15 ] == 1 else 'Exit' ,
    'SerialNumber' : i1I1Ii . sid
 }
 ] ,
 "id" : 1001
 } )
    if mMonitorInfo . ASendQR > 0 :
     mMonitorInfo . UDPQueue4AHTTP . append (
 bytes ( json . dumps ( oO00oO0O , sort_keys = False , indent = 4 ) , encoding = 'utf8' ) )
     if 55 - 55: oOo0O00
     if 31 - 31: Ii . Ooo0Ooo / IiI11Ii111
     if 59 - 59: Oo
     if mMonitorInfo . taskqueueUDPQueue4AHTTP . empty ( ) :
      mMonitorInfo . taskqueueUDPQueue4AHTTP . put ( "UDPQueue4AHTTP" )
    if mMonitorInfo . BSendQR > 0 :
     mMonitorInfo . UDPQueue4BHTTP . append (
 bytes ( json . dumps ( oO00oO0O , sort_keys = False , indent = 4 ) , encoding = 'utf8' ) )
     if 64 - 64: Iii1i % I11iiIi11i1I * i1 % OooOoo * oOo0O00
     if 55 - 55: IiI11Ii111
     if 46 - 46: Ooo0Ooo % I1Ii1I1
     if mMonitorInfo . taskqueueUDPQueue4BHTTP . empty ( ) :
      mMonitorInfo . taskqueueUDPQueue4BHTTP . put ( "UDPQueue4BHTTP" )
      if 86 - 86: I11iiIi11i1I . i1i1i1111I + oOO % I11iiIi11i1I % Iii1i % ooo000
 def mqtt_on_connect ( client , userdata , flags , rc ) :
  if 61 - 61: ooo000
  pass
  if 48 - 48: Iii1i * i1i1i1111I + IiIIii11Ii
  if 31 - 31: Oo * i1iiIII111 % Ii / oOO + I1Ii1I1 + iI1iII1I1I1i
 def mqtt_on_disconnect ( client , userdata , rc ) :
  if rc != 0 :
   if mMonitorInfo . allowErrWrite4mqtt_on_disconnect < 5 :
    mMonitorInfo . allowErrWrite4mqtt_on_disconnect += 1
    print ( "mqtt 101 Unexpected disconnection." )
    if 90 - 90: I1Ii1I1 * i1i1i1111I / iI1iII1I1I1i * Ii
    mMonitorInfo . wglog ( "mqtt Unexpected disconnection.  Reconnect" )
   try :
    mMonitorInfo . mqttclient . reconnect ( )
    if 38 - 38: I1I . Ii
    mMonitorInfo . mqttclient . subscribe ( 'OpenDoorCommand' , qos = 0 )
    mMonitorInfo . mqttclient . subscribe ( 'kaimenzhiling' , qos = 0 )
   except Exception as iIi1I1I :
    print ( iIi1I1I )
    mMonitorInfo . wglog ( iIi1I1I )
    if 41 - 41: ooo000 % IIiIIiIi11I1 % ooOOO
    if 5 - 5: oOo0O00 / Ii + i1iiIII111 * Oo + Ooo0Ooo + ooo000
    if 96 - 96: i1iiIII111 - IIiIIiIi11I1 / IIiIIiIi11I1 * IiIIii11Ii
 def mqtt_on_message ( client , userdata , msg ) :
  if 67 - 67: Ooo0Ooo . Ooo0Ooo . IiI11Ii111
  try :
   IiiI1II = str ( msg . payload . decode ( ) )
   if 58 - 58: Ooo0Ooo * iI1iII1I1I1i / iI1iII1I1I1i + IiIIii11Ii . IiI11Ii111
   if 56 - 56: Ii * ooo000 . IiIIii11Ii
   if 66 - 66: I1Ii1I1 * OooOoo . iI1iII1I1I1i % OooOoo . i1 . IiIIii11Ii
   if len ( IiiI1II ) < 9 :
    return
   Oo0o0OOOOo0 = IiiI1II . split ( "," )
   if len ( Oo0o0OOOOo0 ) >= 2 :
    II1Iiii1 = int ( Oo0o0OOOOo0 [ 0 ] )
    II1iII1Ii1 = int ( Oo0o0OOOOo0 [ 1 ] )
    OoooO = 1
    I1Io0OOo0000o = 0
    if len ( Oo0o0OOOOo0 ) >= 3 :
     I1Io0OOo0000o = int ( Oo0o0OOOOo0 [ 2 ] )
    ooo = mMonitorInfo . wgConRPC4MQTT . getNewXid ( )
    II = WGCommand . cmdremoteOpenDoorByCloudServer ( II1Iiii1 , II1iII1Ii1 , OoooO , I1Io0OOo0000o , ooo )
    if 71 - 71: iI1iII1I1I1i + OooOoo % i1i1i1111I % oOo0O00 . ooo000
    if 92 - 92: I11iiIi11i1I - Ooo0Ooo - i1i1i1111I % i1iiIII111 / i1i1i1111I * iI1iII1I1I1i
    if wgGlobal . dataserverIP == "0.0.0.0" :
     mMonitorInfo . wgConRPC4MQTT . run ( "127.0.0.1" , wgGlobal . dataserverPort ,
 bytes ( II ) )
    else :
     mMonitorInfo . wgConRPC4MQTT . run ( wgGlobal . dataserverIP , wgGlobal . dataserverPort ,
 bytes ( II ) )
     if 60 - 60: IiIIii11Ii % oOO / i1I * OooOoo / I11iiIi11i1I - Ii
     if 16 - 16: oOo0O00 / I1Ii1I1 / i1 + I11iiIi11i1I + oOo0O00
  except Exception as Ii1Iiii11i1 :
   pass
   if 11 - 11: oOO / OooOoo + oOo0O00
   mMonitorInfo . wglog ( "1503" )
   mMonitorInfo . wglog ( Ii1Iiii11i1 )
   if 79 - 79: I11iiIi11i1I . I1Ii1I1 * i1I % I1Ii1I1 / IiI11Ii111
   if 93 - 93: i1I + Iii1i . Ii . i1I * ooOOO
 @ staticmethod
 def wglog ( msg ) :
  if 84 - 84: Ooo0Ooo % IiI11Ii111
  if 82 - 82: IIiIIiIi11I1
  try :
   if wgGlobal . AllowMonitorInfowgroot_logger :
    if mMonitorInfo . wgroot_logger is None :
     if 81 - 81: oOo0O00 + i1 - ooo000 * iI1iII1I1I1i + i1i1i1111I
     iIIIiI1iI = logging . getLogger ( "wg_log" )
     iIIIiI1iI . setLevel ( logging . INFO )
     from logging . handlers import RotatingFileHandler
     if 92 - 92: IiIIii11Ii * OooOoo - IiIIii11Ii
     IIiII = RotatingFileHandler ( wgGlobal . wgcloudpath1001wg_logName , maxBytes = wgGlobal . wglogmaxBytes , backupCount = 3 , mode = 'a' , encoding = 'utf-8' )
     if 32 - 32: Ii . oOo0O00
     OoO00 = logging . Formatter ( '%(asctime)s:%(message)s' )
     IIiII . setFormatter ( OoO00 )
     iIIIiI1iI . addHandler ( IIiII )
     mMonitorInfo . wgroot_logger = iIIIiI1iI
     if 41 - 41: IIiIIiIi11I1 / I11iiIi11i1I
     if 60 - 60: IIiIIiIi11I1 + i1i1i1111I . I11iiIi11i1I - iI1iII1I1I1i
     if 31 - 31: IiIIii11Ii % Ii
     if 7 - 7: IiI11Ii111 - IIiIIiIi11I1 * oOo0O00
     if 69 - 69: Oo
     if 56 - 56: IiIIii11Ii + ooo000
     if 47 - 47: ooo000
     if 7 - 7: I1I % oOO + i1i1i1111I + I11iiIi11i1I - iI1iII1I1I1i
    if msg is not None :
     mMonitorInfo . wgroot_logger . info (
 msg )
     if 98 - 98: IiI11Ii111 + IiI11Ii111 * OooOoo . ooo000 . IiIIii11Ii
     if 44 - 44: OooOoo + IiI11Ii111 / ooo000 % Ii % Ii
     if 5 - 5: i1iiIII111 * IIiIIiIi11I1
  except Exception as Ii1Iiii11i1 :
   pass
   if 67 - 67: IiI11Ii111 / OooOoo % IiI11Ii111 + i1iiIII111
  finally :
   pass
   if 21 - 21: oOo0O00 % i1iiIII111 % I11iiIi11i1I % oOO
   if 63 - 63: oOo0O00 % Iii1i - i1iiIII111 + Oo * i1I - oOo0O00
   if 93 - 93: Iii1i * IIiIIiIi11I1 % i1I + i1 % Ii * i1I
 def wglog20220618 ( info ) :
  if wgGlobal . testModeDebugPrint > 0 :
   mMonitorInfo . printCHS ( "{} UDP.{}\r" . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) , info ) )
   mMonitorInfo . wglog ( "1504" )
   mMonitorInfo . wglog (
 "{} UDP.{}\r" . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) , info ) )
   if 62 - 62: IiI11Ii111 % ooo000
 AHTTP_host = "webapi.wiegand.com.cn"
 AHTTP_port = 61080
 AHTTP_uri = "/doorcontrol"
 if 19 - 19: Ii / Oo % Iii1i / i1iiIII111 - OooOoo - Ooo0Ooo
 if 89 - 89: I11iiIi11i1I - IiI11Ii111
 ASendQR = 0
 if 61 - 61: Ii * OooOoo * I1I % i1iiIII111 % IIiIIiIi11I1 * I11iiIi11i1I
 ASendRecordSwipeInvalid = 0
 if 49 - 49: iI1iII1I1I1i / i1iiIII111 % oOO
 ASendRecordSwipe = 0
 if 46 - 46: ooOOO * IIiIIiIi11I1 % i1 / oOO + i1 + oOo0O00
 ASendRecordWarn = 0
 if 99 - 99: I1I * IIiIIiIi11I1 * i1iiIII111
 ASendRecordOther = 0
 if 62 - 62: ooOOO % Oo + i1I
 if 87 - 87: ooo000 - OooOoo + Ii + i1i1i1111I + IiIIii11Ii
 if 57 - 57: IIiIIiIi11I1 + I1I / ooOOO % ooOOO % Oo / IiI11Ii111
 BHTTPS_host = "app.wiegand.com.cn"
 BHTTPS_port = 80
 BHTTPS_uri = "/doorcontrol"
 if 95 - 95: i1 / I11iiIi11i1I . i1 / Oo . Ooo0Ooo
 BSendRecordSwipeInvalid = 0
 if 43 - 43: Oo - OooOoo * oOO . Ooo0Ooo / IIiIIiIi11I1 * IIiIIiIi11I1
 BSendQR = 0
 if 84 - 84: i1iiIII111 + oOo0O00
 BSendRecordSwipe = 0
 if 83 - 83: i1i1i1111I
 BSendRecordWarn = 0
 if 84 - 84: oOO / Ii * Ooo0Ooo / Ii / ooo000
 BSendRecordOther = 0
 if 64 - 64: oOo0O00 * Ii
 UDPQueue4AHTTP = deque ( )
 UDPQueue4BHTTP = deque ( )
 if 2 - 2: IiI11Ii111 % i1iiIII111 . oOo0O00
 def loadhttpconifg ( val ) :
  if 59 - 59: I11iiIi11i1I % OooOoo - iI1iII1I1I1i % I1I + i1iiIII111 . I1Ii1I1
  if 94 - 94: ooOOO * I1Ii1I1 * i1iiIII111 . oOo0O00
  mMonitorInfo . AHTTP_host = mMonitorInfo . getConfigString ( "127.0.0.1" ,
 "AHTTP_host" )
  if 73 - 73: I1Ii1I1 / ooo000 % I11iiIi11i1I - i1i1i1111I + Oo - I1Ii1I1
  if 18 - 18: i1 + ooOOO . i1 - iI1iII1I1I1i
  if 97 - 97: oOo0O00 + i1I % Iii1i
  if 34 - 34: i1 + Oo . oOo0O00 - ooo000 / I11iiIi11i1I * oOo0O00
  oO00oO0O = ( {
 "jsonrpc" : "2.0" ,
 "method" : "RealData" ,
 "params" : [
 {
 "SN" : 0 ,
 "QRCodeInformation" : "1001 start HTTP Push Service" ,
  'Time' : time . strftime ( '%Y-%m-%d %H:%M:%S' ) ,
  'DoorNO' : 1 ,
 'InExit' : 'In' ,
 'SerialNumber' : 1001
 }
 ] ,
 "id" : 1001
 } )
  if ( mMonitorInfo . AHTTP_host is not None ) and ( mMonitorInfo . AHTTP_host != 0 ) :
   mMonitorInfo . AHTTP_port = mMonitorInfo . getConfigInt ( None , "AHTTP_port" )
   mMonitorInfo . AHTTP_uri = mMonitorInfo . getConfigString ( "/" , "AHTTP_uri" )
   if 89 - 89: oOo0O00
   if 48 - 48: i1 / IIiIIiIi11I1 / iI1iII1I1I1i / IiI11Ii111 * IiIIii11Ii
   mMonitorInfo . ASendQR = mMonitorInfo . getConfigInt ( 1 , "ASendQR" )
   if 54 - 54: IIiIIiIi11I1 % I1I % IiI11Ii111 / I11iiIi11i1I . I11iiIi11i1I - IiIIii11Ii
   mMonitorInfo . ASendRecordSwipeInvalid = mMonitorInfo . getConfigInt ( 0 , "ASendRecordSwipeInvalid" )
   if 10 - 10: Ii . I11iiIi11i1I % i1I / OooOoo % I1Ii1I1
   mMonitorInfo . ASendRecordSwipe = mMonitorInfo . getConfigInt ( 0 , "ASendRecordSwipe" )
   if 42 - 42: Oo - I1I * i1I * i1i1i1111I - I11iiIi11i1I
   mMonitorInfo . ASendRecordWarn = mMonitorInfo . getConfigInt ( 0 , "ASendRecordWarn" )
   if 58 - 58: iI1iII1I1I1i
   mMonitorInfo . ASendRecordOther = mMonitorInfo . getConfigInt ( 0 , "ASendRecordOther" )
   I1i1I1I1i = mMonitorInfo . sendByHttp ( bytes ( json . dumps ( oO00oO0O , sort_keys = False , indent = 4 ) , encoding = 'utf8' ) )
   if ( I1i1I1I1i is not None ) and ( "Operation" in I1i1I1I1i ) :
    if mMonitorInfo . AHTTP_port is None :
     if 51 - 51: I1I . i1i1i1111I % Ii
     mMonitorInfo . printCHS (
 "2022-06-18 Push to http Server: [{0:s}:80]" . format ( mMonitorInfo . AHTTP_host ) )
    else :
     mMonitorInfo . printCHS (
 "2022-06-18 Push to http Server: [{0:s}:{1:d}]" . format ( mMonitorInfo . AHTTP_host ,
 mMonitorInfo . AHTTP_port ) )
     if 55 - 55: i1i1i1111I * Ii % i1i1i1111I
     if 61 - 61: oOo0O00
    o000 = threading . Thread ( target = DealUDPQueue4AHTTP )
    o000 . start ( )
    mMonitorInfo . wglog ( "2022-06-18 Push to http Server: {0:s}" . format ( mMonitorInfo . AHTTP_host ) )
   else :
    if mMonitorInfo . AHTTP_host != "127.0.0.1" :
     if 54 - 54: iI1iII1I1I1i - ooo000 - i1i1i1111I
     if 88 - 88: OooOoo % IiIIii11Ii * I1Ii1I1 . ooo000 % OooOoo % i1
     if 1 - 1: oOo0O00
     if 60 - 60: oOO * oOO - i1 - iI1iII1I1I1i / OooOoo + ooOOO
     if 25 - 25: Ii . Ooo0Ooo * Iii1i % I1I / Oo . IiI11Ii111
     if 5 - 5: Ii % Ii / iI1iII1I1I1i - i1
     o000 = threading . Thread ( target = DealUDPQueue4AHTTP )
     o000 . start ( )
     mMonitorInfo . wglog (
 "2024-08-21 引入支持 发布信息到http服务器: {0:s}[开启]" . format ( mMonitorInfo . AHTTP_host ) )
     if 70 - 70: OooOoo . I11iiIi11i1I
  else :
   if 38 - 38: i1I * i1iiIII111
   mMonitorInfo . ASendQR = 0
   mMonitorInfo . ASendRecordSwipeInvalid = 0
   if 74 - 74: i1iiIII111 * oOo0O00 / I11iiIi11i1I / Ooo0Ooo / oOo0O00
   mMonitorInfo . ASendRecordSwipe = 0
   if 36 - 36: oOO
   mMonitorInfo . ASendRecordWarn = 0
   if 76 - 76: Ooo0Ooo / IIiIIiIi11I1 % IiIIii11Ii . ooo000 * i1iiIII111 % Ooo0Ooo
   mMonitorInfo . ASendRecordOther = 0
   if 53 - 53: ooo000 + I1Ii1I1
   if 97 - 97: i1 - oOo0O00 / OooOoo * Ii - oOO
   if 53 - 53: I11iiIi11i1I % ooo000 / ooOOO / I1I
   if 43 - 43: iI1iII1I1I1i . i1i1i1111I + I1I % ooOOO . IiI11Ii111 - IiI11Ii111
   if 6 - 6: I1I
   if 98 - 98: oOO * IIiIIiIi11I1 / i1iiIII111 / Iii1i + I1I
  mMonitorInfo . BHTTPS_host = mMonitorInfo . getConfigString ( None , "BHTTPS_host" )
  if mMonitorInfo . BHTTPS_host is not None :
   mMonitorInfo . BHTTPS_port = mMonitorInfo . getConfigInt ( None , "BHTTPS_port" )
   mMonitorInfo . BHTTPS_uri = mMonitorInfo . getConfigString ( "/" , "BHTTPS_uri" )
   if 25 - 25: IIiIIiIi11I1 . IiI11Ii111 / I1I * i1 - i1iiIII111 % oOo0O00
   mMonitorInfo . BSendQR = mMonitorInfo . getConfigInt ( 1 , "BSendQR" )
   if 49 - 49: IiIIii11Ii % ooOOO + I11iiIi11i1I + IIiIIiIi11I1
   mMonitorInfo . BSendRecordSwipeInvalid = mMonitorInfo . getConfigInt ( 0 , "BSendRecordSwipeInvalid" )
   if 60 - 60: IIiIIiIi11I1
   mMonitorInfo . BSendRecordSwipe = mMonitorInfo . getConfigInt ( 0 , "BSendRecordSwipe" )
   if 98 - 98: IiIIii11Ii / Ooo0Ooo + Ii
   mMonitorInfo . BSendRecordWarn = mMonitorInfo . getConfigInt ( 0 , "BSendRecordWarn" )
   if 73 - 73: OooOoo * Iii1i
   mMonitorInfo . BSendRecordOther = mMonitorInfo . getConfigInt ( 0 , "BSendRecordOther" )
   if 34 - 34: i1I % Ooo0Ooo * OooOoo + i1iiIII111 / i1
   if 49 - 49: IIiIIiIi11I1 / i1iiIII111 % IIiIIiIi11I1 + IIiIIiIi11I1 * iI1iII1I1I1i
   I1i1I1I1i = mMonitorInfo . sendByHttps ( bytes ( json . dumps ( oO00oO0O , sort_keys = False , indent = 4 ) , encoding = 'utf8' ) )
   if I1i1I1I1i is not None :
    mMonitorInfo . printCHS (
 "2022-06-18 Push to https Server: {0:s}" . format ( mMonitorInfo . BHTTPS_host ) )
    if 22 - 22: I1Ii1I1 + oOO / I1Ii1I1 - Ii % Ii % i1i1i1111I
    o000 = threading . Thread ( target = DealUDPQueue4BHTTP )
    o000 . start ( )
    mMonitorInfo . wglog ( "2022-06-18 Push to https Server: {0:s}" . format ( mMonitorInfo . BHTTPS_host ) )
   else :
    print (
 " https Server not support: {0:s}" . format (
 mMonitorInfo . BHTTPS_host ) )
    mMonitorInfo . wglog (
 " https Server not support: {0:s}" . format (
 mMonitorInfo . BHTTPS_host ) )
    if 86 - 86: Iii1i
  else :
   if 53 - 53: i1 * i1i1i1111I
   mMonitorInfo . BSendQR = 0
   mMonitorInfo . BSendRecordSwipeInvalid = 0
   if 91 - 91: I1I . I11iiIi11i1I
   mMonitorInfo . BSendRecordSwipe = 0
   if 59 - 59: IiI11Ii111 . IiI11Ii111 * IIiIIiIi11I1
   mMonitorInfo . BSendRecordWarn = 0
   if 85 - 85: Iii1i . oOO % Iii1i - Iii1i
   mMonitorInfo . BSendRecordOther = 0
   if 68 - 68: oOO + Iii1i + Ooo0Ooo % Oo / I11iiIi11i1I . OooOoo
   if 31 - 31: I11iiIi11i1I % ooOOO
 def sendByHttp ( arrinfo ) :
  I1i1I1I1i = None
  try :
   if mMonitorInfo . AHTTP_port is None :
    OoOOO0o0 = http . client . HTTPConnection ( host = mMonitorInfo . AHTTP_host , timeout = 3 )
   else :
    OoOOO0o0 = http . client . HTTPConnection ( host = mMonitorInfo . AHTTP_host , port = mMonitorInfo . AHTTP_port , timeout = 3 )
   Oo0o0OOOOo0 = arrinfo
   Ii11iiIII1Ii = json . loads ( arrinfo . decode ( "utf-8" ) )
   iII = Ii11iiIII1Ii [ "params" ] [ 0 ] [ "SN" ]
   if 83 - 83: Oo % Ii % i1
   if 28 - 28: IIiIIiIi11I1 % Ii + ooOOO . i1I % Ii * I1Ii1I1
   mMonitorInfo . wglog20220618 (
 "Server Send =>To HTTP Server {}:{}: {}" . format ( mMonitorInfo . AHTTP_host , mMonitorInfo . AHTTP_port ,
 Ii11iiIII1Ii ) )
   o0o0O = { "Content-type" : "application/json" , "Accept" : "application/json" }
   OoOOO0o0 . timeout = 3
   OoOOO0o0 . request ( "POST" , mMonitorInfo . AHTTP_uri , Oo0o0OOOOo0 , o0o0O )
   I1i1 = OoOOO0o0 . getresponse ( )
   I1i1I1I1i = I1i1 . read ( ) . decode ( 'utf-8' )
   if 50 - 50: i1iiIII111 % OooOoo - i1i1i1111I * IiIIii11Ii % Oo . Ooo0Ooo
   if 30 - 30: i1iiIII111
   OoOOO0o0 . close ( )
   try :
    O0 = json . loads ( I1i1I1I1i )
   except Exception as OoO0OOo00 :
    pass
    if 85 - 85: IiI11Ii111 . i1 + i1i1i1111I * i1i1i1111I
    mMonitorInfo . wglog ( "1505" )
    mMonitorInfo . wglog ( I1i1I1I1i )
    I1i1I1I1i = None
    return I1i1I1I1i
    if 35 - 35: OooOoo - ooo000
   mMonitorInfo . wglog20220618 (
 "Server Receive <=From HTTP Server: {}" . format ( O0 ) )
   if 41 - 41: i1i1i1111I . oOo0O00 . iI1iII1I1I1i
   if 47 - 47: OooOoo . I1Ii1I1 . Ooo0Ooo
   if 58 - 58: I11iiIi11i1I % Oo - i1i1i1111I . oOO + i1i1i1111I
   if 77 - 77: ooo000 + oOo0O00 . ooo000 - oOO . i1
   if 74 - 74: ooo000 / OooOoo / oOo0O00 + IIiIIiIi11I1 + OooOoo
   if 9 - 9: ooOOO - Ooo0Ooo
   if 39 - 39: IiIIii11Ii . i1 + IIiIIiIi11I1 * IiI11Ii111
   if 79 - 79: Oo - OooOoo
   if 39 - 39: ooo000
   if 43 - 43: i1iiIII111 - i1iiIII111 - IiI11Ii111 - oOo0O00 / i1iiIII111
   if 78 - 78: IIiIIiIi11I1 / I1Ii1I1 + i1iiIII111 - IIiIIiIi11I1 + i1 % i1iiIII111
   if 49 - 49: IiIIii11Ii - i1I . I1I
   if 76 - 76: oOO / iI1iII1I1I1i . I1I * oOo0O00 - i1i1i1111I
   if 53 - 53: OooOoo - oOo0O00 * ooOOO / OooOoo * Ooo0Ooo * ooo000
   if 10 - 10: IIiIIiIi11I1 % ooo000 % I11iiIi11i1I % Ooo0Ooo
   if 70 - 70: IiIIii11Ii
   if 90 - 90: i1i1i1111I % i1 . IiIIii11Ii * IiI11Ii111 / Ii
   if 73 - 73: ooo000 * Ooo0Ooo + Iii1i . ooOOO . I11iiIi11i1I / I11iiIi11i1I
   if 72 - 72: i1I * iI1iII1I1I1i / ooo000 + i1I - I11iiIi11i1I
   if 20 - 20: IIiIIiIi11I1 . oOo0O00 . Ooo0Ooo
   if 11 - 11: OooOoo
   if 45 - 45: iI1iII1I1I1i + I11iiIi11i1I / IIiIIiIi11I1
   if 45 - 45: iI1iII1I1I1i . iI1iII1I1I1i * i1i1i1111I + oOo0O00
   iI = None
   if ( "result" in O0 ) and ( "Operation" in O0 [ "result" ] ) :
    iI = O0 [ "result" ]
   elif ( "result" in O0 ) and ( "Operation" in O0 [ "result" ] [ 0 ] ) :
    iI = O0 [ "result" ] [ 0 ]
   if iI is not None :
    if iI [ "Operation" ] == "RemoteOpenDoor" :
     II1Iiii1 = iI [ "ControllerSN" ]
     if II1Iiii1 == iII :
      OoooO = 1
      I1Io0OOo0000o = 0
      II1iII1Ii1 = iI [ "DoorNO" ]
      if 83 - 83: I1Ii1I1
      if 95 - 95: I1Ii1I1 % oOO
      if 21 - 21: Ooo0Ooo % i1 - ooo000
      ooo = mMonitorInfo . wgConRPC4MQTT . getNewXid ( )
      II = WGCommand . cmdremoteOpenDoorByCloudServer ( II1Iiii1 , II1iII1Ii1 , OoooO , I1Io0OOo0000o , ooo )
      if 81 - 81: Ooo0Ooo / ooo000
      if 4 - 4: I1I % i1I - ooo000 - I1I . ooOOO / i1i1i1111I
      if wgGlobal . dataserverIP == "0.0.0.0" :
       mMonitorInfo . wgConRPC4MQTT . run ( "127.0.0.1" , wgGlobal . dataserverPort ,
 bytes (
 II ) )
      else :
       mMonitorInfo . wgConRPC4MQTT . run ( wgGlobal . dataserverIP , wgGlobal . dataserverPort ,
 bytes (
 II ) )
       if 74 - 74: oOO
   return I1i1I1I1i
  except Exception as Ii1Iiii11i1 :
   pass
   if mMonitorInfo . AHTTP_port is not None :
    mMonitorInfo . wglog ( "1506" )
    mMonitorInfo . wglog ( Ii1Iiii11i1 )
    if 24 - 24: I1I + Oo - ooOOO
    if 86 - 86: i1iiIII111 % ooo000 % ooo000 % i1I
    if 15 - 15: iI1iII1I1I1i + I1Ii1I1 % oOo0O00
  return None
  if 79 - 79: OooOoo . Oo + oOo0O00 / I1Ii1I1 . IiIIii11Ii
 def sendByHttps ( arrinfo ) :
  if 89 - 89: ooo000 % Ooo0Ooo
  I1i1I1I1i = None
  try :
   if 77 - 77: ooo000 % Ooo0Ooo
   import ssl
   if 24 - 24: oOO * I1Ii1I1 * I1Ii1I1 % IIiIIiIi11I1
   if 37 - 37: i1iiIII111 / iI1iII1I1I1i
   if 80 - 80: IiIIii11Ii
   if 2 - 2: I1I / oOO - IIiIIiIi11I1 % Ooo0Ooo
   if 88 - 88: iI1iII1I1I1i - I1Ii1I1 - i1I . Iii1i
   if 98 - 98: Ii + ooOOO
   if 29 - 29: I1Ii1I1 + i1I - IIiIIiIi11I1 * I11iiIi11i1I % Oo
   II1i1I1iIi = ssl . SSLContext ( ssl . PROTOCOL_SSLv23 )
   if 95 - 95: oOo0O00 / iI1iII1I1I1i . IiIIii11Ii + iI1iII1I1I1i . i1 . I1I
   if 95 - 95: IiIIii11Ii * IiI11Ii111 * Ooo0Ooo * IiI11Ii111 / OooOoo
   if 27 - 27: i1I . IiIIii11Ii
   if 69 - 69: oOO % i1iiIII111 / oOo0O00
   if 38 - 38: I11iiIi11i1I + Oo * Ooo0Ooo / ooOOO . OooOoo
   if 90 - 90: OooOoo / i1iiIII111
   if 32 - 32: IIiIIiIi11I1 - i1I / ooOOO * Ooo0Ooo * iI1iII1I1I1i - i1i1i1111I
   OoOOO0o0 = http . client . HTTPSConnection ( host = mMonitorInfo . BHTTPS_host , context = II1i1I1iIi ,
 port = mMonitorInfo . BHTTPS_port , timeout = 3 )
   Oo0o0OOOOo0 = arrinfo
   Ii11iiIII1Ii = json . loads ( arrinfo . decode ( "utf-8" ) )
   iII = Ii11iiIII1Ii [ "params" ] [ 0 ] [ "SN" ]
   if 82 - 82: ooo000
   if 66 - 66: IiIIii11Ii + IIiIIiIi11I1 - i1I + i1i1i1111I . iI1iII1I1I1i * IiIIii11Ii
   mMonitorInfo . wglog20220618 (
 "Server Send =>To HTTPS Server {}:{}: {}" . format ( mMonitorInfo . BHTTPS_host , mMonitorInfo . BHTTPS_port ,
 Ii11iiIII1Ii ) )
   if 9 - 9: I1I - I1I - ooOOO - oOo0O00 + i1iiIII111
   o0o0O = { "Content-type" : "application/json" , "Accept" : "application/json" }
   OoOOO0o0 . timeout = 3
   OoOOO0o0 . request ( "POST" , mMonitorInfo . BHTTPS_uri , Oo0o0OOOOo0 , o0o0O )
   I1i1 = OoOOO0o0 . getresponse ( )
   I1i1I1I1i = I1i1 . read ( ) . decode ( 'utf-8' )
   if 71 - 71: i1I / i1iiIII111 - Ii * Oo . iI1iII1I1I1i
   if 3 - 3: I1Ii1I1
   if 57 - 57: Ooo0Ooo . OooOoo / oOo0O00 * I1Ii1I1
   if 36 - 36: IiIIii11Ii
   OoOOO0o0 . close ( )
   try :
    O0 = json . loads ( I1i1I1I1i )
   except Exception as OoO0OOo00 :
    pass
    if 33 - 33: IiIIii11Ii
    mMonitorInfo . wglog ( "1507" )
    mMonitorInfo . wglog ( I1i1I1I1i )
    I1i1I1I1i = None
    return I1i1I1I1i
    if 86 - 86: Ii / oOo0O00 - i1 * i1i1i1111I - Oo * Iii1i
   mMonitorInfo . wglog20220618 ( "Server Receive <=From HTTPS Server" . format ( O0 ) )
   if 28 - 28: OooOoo . i1 % iI1iII1I1I1i % Iii1i
   if 2 - 2: Oo + OooOoo - i1i1i1111I - ooo000 / Oo . Oo
   if 41 - 41: OooOoo + OooOoo - OooOoo
   if 9 - 9: Iii1i % I1Ii1I1 % IiIIii11Ii - I1I * OooOoo
   if 53 - 53: iI1iII1I1I1i * i1i1i1111I / OooOoo . i1I . ooo000
   if 45 - 45: OooOoo + ooOOO / i1i1i1111I * i1
   if 71 - 71: IiI11Ii111 % Iii1i + oOo0O00 * I11iiIi11i1I / IiI11Ii111
   if 66 - 66: ooo000 * oOo0O00
   if 83 - 83: i1
   if 64 - 64: i1 . IiI11Ii111 - I11iiIi11i1I . Iii1i
   if 47 - 47: ooo000 / Ooo0Ooo % IiIIii11Ii
   if 70 - 70: IIiIIiIi11I1 / Iii1i . i1i1i1111I % ooOOO . Ii / Ii
   if 51 - 51: I11iiIi11i1I + Ooo0Ooo - ooo000 * oOO . oOO
   if 79 - 79: i1i1i1111I + oOo0O00
   if 11 - 11: OooOoo / i1iiIII111 % i1I - i1i1i1111I * oOo0O00
   if 90 - 90: i1 * i1 . Ooo0Ooo . Oo
   if 59 - 59: Ii % I1Ii1I1 + Iii1i . OooOoo * Iii1i
   if 21 - 21: I11iiIi11i1I + ooOOO % IiIIii11Ii / OooOoo
   if 96 - 96: Oo * i1iiIII111 . Ooo0Ooo
   if 35 - 35: ooOOO . i1I * i1i1i1111I * iI1iII1I1I1i - I11iiIi11i1I
   if 47 - 47: IIiIIiIi11I1
   if 73 - 73: I1Ii1I1 + ooOOO
   if 99 - 99: i1I
   if 87 - 87: i1 . I11iiIi11i1I * Ii . i1 . IIiIIiIi11I1 . IiIIii11Ii
   if 50 - 50: Ii / oOO
   if 92 - 92: Ooo0Ooo * i1iiIII111 / Ooo0Ooo / i1iiIII111 * i1i1i1111I + i1I
   if 48 - 48: I11iiIi11i1I
   if 87 - 87: I1Ii1I1
   if 29 - 29: ooo000 . iI1iII1I1I1i . oOo0O00 + i1i1i1111I + oOO
   if 59 - 59: IiIIii11Ii
   if 26 - 26: oOo0O00 % IiI11Ii111 * i1
   if 60 - 60: IIiIIiIi11I1 % oOO / i1
   iI = None
   if ( "result" in O0 ) and ( "Operation" in O0 [ "result" ] ) :
    iI = O0 [ "result" ]
   elif ( "result" in O0 ) and ( "Operation" in O0 [ "result" ] [ 0 ] ) :
    iI = O0 [ "result" ] [ 0 ]
   if iI is not None :
    if iI [ "Operation" ] == "RemoteOpenDoor" :
     II1Iiii1 = iI [ "ControllerSN" ]
     if II1Iiii1 == iII :
      if 20 - 20: Ooo0Ooo
      II1iII1Ii1 = iI [ "DoorNO" ]
      OoooO = 1
      I1Io0OOo0000o = 0
      if 4 - 4: IiIIii11Ii % Iii1i
      if 43 - 43: ooo000
      ooo = mMonitorInfo . wgConRPC4MQTT . getNewXid ( )
      II = WGCommand . cmdremoteOpenDoorByCloudServer ( II1Iiii1 , II1iII1Ii1 , OoooO , I1Io0OOo0000o , ooo )
      if 95 - 95: Oo + I11iiIi11i1I / Ooo0Ooo / Ii - ooOOO / i1i1i1111I
      if 6 - 6: Ooo0Ooo % IiIIii11Ii
      if wgGlobal . dataserverIP == "0.0.0.0" :
       mMonitorInfo . wgConRPC4MQTT . run ( "127.0.0.1" , wgGlobal . dataserverPort ,
 bytes (
 II ) )
      else :
       mMonitorInfo . wgConRPC4MQTT . run ( wgGlobal . dataserverIP , wgGlobal . dataserverPort ,
 bytes (
 II ) )
       if 59 - 59: i1I . I11iiIi11i1I . ooo000 / i1I . Ii % Ooo0Ooo
       if 85 - 85: oOo0O00 / ooOOO
       if 41 - 41: i1iiIII111 * iI1iII1I1I1i + i1 + i1i1i1111I
   return I1i1I1I1i
  except Exception as Ii1Iiii11i1 :
   pass
   mMonitorInfo . wglog ( "1508" )
   mMonitorInfo . wglog ( Ii1Iiii11i1 )
   if 26 - 26: Oo % OooOoo
   if 14 - 14: iI1iII1I1I1i - i1iiIII111
   if 53 - 53: oOO
  return None
  if 46 - 46: oOo0O00 - iI1iII1I1I1i
  if 34 - 34: i1i1i1111I
  if 21 - 21: IiI11Ii111 + I1I . OooOoo + i1 . ooo000 + I11iiIi11i1I
  if 7 - 7: ooOOO + Iii1i / iI1iII1I1I1i - oOO % Oo / iI1iII1I1I1i
 def getConfigString ( paramval , paramName ) :
  iii = configparser . ConfigParser ( allow_no_value = True )
  iii . read ( wgGlobal . wgcloudpath1001configfileName , encoding = "utf-8-sig" )
  if iii . has_option ( 'wgconf' , paramName ) :
   paramval = iii [ 'wgconf' ] [ paramName ]
  return paramval
  if 100 - 100: I1I / ooo000
 def getConfigInt ( paramval , paramName ) :
  iii = configparser . ConfigParser ( allow_no_value = True )
  iii . read ( wgGlobal . wgcloudpath1001configfileName , encoding = "utf-8-sig" )
  if iii . has_option ( 'wgconf' , paramName ) :
   paramval = int ( iii [ 'wgconf' ] [ paramName ] )
  return paramval
  if 48 - 48: i1i1i1111I * i1I % i1i1i1111I + i1i1i1111I . iI1iII1I1I1i / OooOoo
 def printCHS ( * args ) :
  if wgGlobal . printSupportChinese :
   try :
    print ( * args )
   except Exception as Ii1Iiii11i1 :
    pass
    if 12 - 12: Ii . Ii - I1Ii1I1
   finally :
    pass
  else :
   if 74 - 74: ooo000 * Iii1i - Ooo0Ooo - I1Ii1I1
   try :
    if mMonitorInfo . wgchs_logger is None :
     if 46 - 46: ooOOO / ooOOO
     if 58 - 58: IiI11Ii111 . IiI11Ii111
     if 79 - 79: oOo0O00 * IIiIIiIi11I1
     if 53 - 53: Ii - ooOOO . OooOoo - I1I - I11iiIi11i1I
     if 32 - 32: Iii1i % IiIIii11Ii - oOO - IiIIii11Ii - I11iiIi11i1I % i1iiIII111
     if 50 - 50: Iii1i / IiI11Ii111 + i1
     if 4 - 4: IIiIIiIi11I1 . IiIIii11Ii % i1I
     if 30 - 30: i1 . i1
     if 35 - 35: Ii * i1I / IiIIii11Ii - I1Ii1I1 / i1
     if 76 - 76: IiIIii11Ii * Iii1i % IiIIii11Ii
     iIIIiI1iI = logging . getLogger ( "wgchs_log" )
     iIIIiI1iI . setLevel ( logging . INFO )
     from logging . handlers import RotatingFileHandler
     if 73 - 73: i1I / IIiIIiIi11I1 / oOo0O00 % IIiIIiIi11I1 / Ii
     IIiII = RotatingFileHandler ( wgGlobal . wgcloudpath1001wgchs_logName , maxBytes = wgGlobal . wglogmaxBytes , backupCount = 3 , mode = 'a' , encoding = 'utf-8' )
     if 12 - 12: i1
     OoO00 = logging . Formatter ( '%(asctime)s:%(message)s' )
     IIiII . setFormatter ( OoO00 )
     iIIIiI1iI . addHandler ( IIiII )
     mMonitorInfo . wgchs_logger = iIIIiI1iI
    if args is not None :
     mMonitorInfo . wgchs_logger . info (
 * args )
   except Exception as Ii1Iiii11i1 :
    pass
    if 78 - 78: I11iiIi11i1I . IIiIIiIi11I1
   finally :
    pass
  mMonitorInfo . wglog ( * args )
  if 1 - 1: I1I % i1iiIII111 / I1Ii1I1
 abccnt = 0
 if 42 - 42: Iii1i
 if 19 - 19: OooOoo * I11iiIi11i1I . i1i1i1111I + ooo000 + i1I
 if 13 - 13: i1iiIII111 + I1Ii1I1 / Ooo0Ooo
 if 82 - 82: i1iiIII111 * oOO / IiI11Ii111 * IiIIii11Ii
 if 29 - 29: I1Ii1I1 % oOo0O00 - oOo0O00 * I1Ii1I1 / Iii1i * i1I
 if 51 - 51: I1Ii1I1 . i1iiIII111 % i1 % i1I * Oo
 if 64 - 64: i1i1i1111I + i1
 if 45 - 45: i1i1i1111I / i1iiIII111 * iI1iII1I1I1i
 if 2 - 2: i1 / i1i1i1111I * IiIIii11Ii
 if 33 - 33: Iii1i
 if 7 - 7: Ooo0Ooo - Ooo0Ooo / ooo000 - IiIIii11Ii
 if 70 - 70: IIiIIiIi11I1 . i1 % iI1iII1I1I1i / i1i1i1111I
 if 5 - 5: i1iiIII111 . Oo + i1i1i1111I
 if 44 - 44: I1Ii1I1 - i1i1i1111I
 if 71 - 71: i1iiIII111
 if 77 - 77: Iii1i - I1Ii1I1 - Ooo0Ooo % Ii / Oo
 if 43 - 43: Ooo0Ooo / oOO
 if 93 - 93: ooOOO % oOo0O00 * i1 + Ii . i1I - oOO
 if 63 - 63: IiIIii11Ii . Iii1i
 if 55 - 55: oOo0O00
 if 85 - 85: IIiIIiIi11I1 % Oo / I1I . oOo0O00 / IIiIIiIi11I1 . Oo
 if 40 - 40: IIiIIiIi11I1 - ooOOO * oOO . ooo000
 if 24 - 24: IiIIii11Ii - iI1iII1I1I1i / Ii
 if 34 - 34: ooOOO - ooOOO / Ii % OooOoo
 if 97 - 97: Oo * IiIIii11Ii . Ooo0Ooo % i1 % Ii % ooo000
 if 67 - 67: IIiIIiIi11I1 % i1 % oOo0O00 - i1i1i1111I
 if 51 - 51: I11iiIi11i1I . I11iiIi11i1I % IiI11Ii111 % Oo / I1Ii1I1 - I1Ii1I1
 if 28 - 28: Ii / Ooo0Ooo
 if 11 - 11: I1I - OooOoo * ooOOO % i1i1i1111I + ooo000 . oOO
 if 51 - 51: ooOOO + iI1iII1I1I1i % IiI11Ii111 . I11iiIi11i1I % Ooo0Ooo
 if 15 - 15: OooOoo / i1I % Oo % Oo
 if 73 - 73: oOo0O00
 if 69 - 69: ooOOO - IIiIIiIi11I1 - i1I
 if 78 - 78: I1Ii1I1 . ooo000 + IiI11Ii111 / IiI11Ii111
 if 88 - 88: Ii - i1iiIII111 - i1 * IIiIIiIi11I1 . IiIIii11Ii + Iii1i
 if 44 - 44: ooOOO + Oo - i1
 if 18 - 18: iI1iII1I1I1i * ooOOO + Ooo0Ooo
 if 78 - 78: I1I . I1I - IIiIIiIi11I1 - IiIIii11Ii % I11iiIi11i1I . I1Ii1I1
 if 9 - 9: I11iiIi11i1I * OooOoo - I11iiIi11i1I
 if 73 - 73: I1Ii1I1
 if 25 - 25: i1 . Ii
 if 59 - 59: IiIIii11Ii
 if 91 - 91: IiIIii11Ii + iI1iII1I1I1i
 if 65 - 65: Oo * Iii1i * IiIIii11Ii / IIiIIiIi11I1
 if 77 - 77: IIiIIiIi11I1 / oOO % IiIIii11Ii + I1Ii1I1
 memcurrentmaxval = 0
 if 34 - 34: i1i1i1111I * Iii1i + Ii - i1I / i1 / i1
 logWGAddrChangeCount = 0
 if 87 - 87: Ooo0Ooo + I11iiIi11i1I
 @ staticmethod
 def getmem ( ) :
  ii1i1iiI1 = 0
  try :
   import platform
   if platform . processor ( ) == 'aarch64' :
    return ii1i1iiI1
   import psutil
   ii1i1iiI1 = int ( psutil . Process ( os . getpid ( ) ) . memory_info ( ) . rss / 1024 / 1024 )
  except Exception as Ii1Iiii11i1 :
   pass
   if 40 - 40: ooOOO * ooo000 - iI1iII1I1I1i + I1I + oOo0O00 - I11iiIi11i1I
  finally :
   pass
  return ii1i1iiI1
  if 80 - 80: Oo % I11iiIi11i1I . IiIIii11Ii * oOO
 @ staticmethod
 def checkoverrun ( ) :
  if 83 - 83: oOo0O00 % Oo + i1i1i1111I - ooOOO + i1iiIII111
  ii1i1iiI1 = mMonitorInfo . getmem ( )
  if 36 - 36: oOo0O00 * OooOoo / I11iiIi11i1I
  if 98 - 98: IiI11Ii111 . ooo000
  if 85 - 85: OooOoo * Iii1i * IIiIIiIi11I1
  if ii1i1iiI1 > mMonitorInfo . memAllocMaxMB :
   print ( "Restart..." )
   mMonitorInfo . wglog ( "{} occupied memmory {} MB..." . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) , ii1i1iiI1 ) )
   mMonitorInfo . wglog ( "{} Restart..." . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) ) )
   OOO0o000 = sys . executable
   os . execl ( OOO0o000 , OOO0o000 , * sys . argv )
   sys . exit ( )
  if ii1i1iiI1 > mMonitorInfo . memcurrentmaxval :
   mMonitorInfo . memcurrentmaxval = ii1i1iiI1
   mMonitorInfo . wglog ( "{} occupied memmory {} MB..." . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) , ii1i1iiI1 ) )
  if wgGlobal . testModeDebugPrint == 0 :
   if ii1i1iiI1 > mMonitorInfo . memAllocMaxMB / 2 :
    print ( "{} occupied memmory {} MB..." . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) ,
 " too much memmory " ) )
    wgGlobal . testModeDebugPrint = 1
    if 25 - 25: i1 * oOO * IIiIIiIi11I1
    if 86 - 86: oOo0O00 % oOO / I1Ii1I1
 lastTimecheckAllControllersNotConnected = 0
 @ staticmethod
 def checkAllControllersNotConnected ( ) :
  if len ( mMonitorInfo . watchingController ) <= 0 :
   return
   if 38 - 38: IIiIIiIi11I1
  I1i1I1iiIi1II = time . time ( )
  if abs ( I1i1I1iiIi1II - mMonitorInfo . lastTimecheckAllControllersNotConnected ) > 2 * 60 :
   if 43 - 43: i1I + iI1iII1I1I1i + Oo
   mMonitorInfo . lastTimecheckAllControllersNotConnected = I1i1I1iiIi1II
   for O0ooOO0O0O0O in mMonitorInfo . watchingController :
    mMonitorInfo . watchingController [ O0ooOO0O0O0O ] . refreshTimeFrom1970 = I1i1I1iiIi1II
    break
   return
  else :
   mMonitorInfo . lastTimecheckAllControllersNotConnected = I1i1I1iiIi1II
  for O0ooOO0O0O0O in mMonitorInfo . watchingController :
   i1Ii = mMonitorInfo . watchingController [ O0ooOO0O0O0O ]
   if abs ( I1i1I1iiIi1II - i1Ii . refreshTimeFrom1970 ) < 5 * 60 :
    if 61 - 61: i1I
    if 75 - 75: IIiIIiIi11I1 . I11iiIi11i1I / ooo000 . oOo0O00 % Ooo0Ooo
    return
    if 7 - 7: I1I / i1iiIII111
  print ( "Restart..." )
  print ( "{} All Controllers Not Connected..." . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) ) )
  if 53 - 53: OooOoo - I1Ii1I1 + IIiIIiIi11I1 . I1Ii1I1 + i1iiIII111
  if 82 - 82: Iii1i
  mMonitorInfo . wglog ( "{} All Controllers Not Connected..." . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) ) )
  ii1I = [ ]
  if 58 - 58: I1Ii1I1 / I1Ii1I1 % IIiIIiIi11I1
  for O0ooOO0O0O0O in list ( mMonitorInfo . watchingController . keys ( ) ) :
   i1Ii = mMonitorInfo . watchingController [ O0ooOO0O0O0O ]
   Oo0ooo0OO0 = mMonitorInfo . detailOfDS ( i1Ii )
   ii1I . append ( Oo0ooo0OO0 )
  print ( ii1I )
  mMonitorInfo . wglog ( ii1I )
  mMonitorInfo . wglog ( "{} Restart..." . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) ) )
  if 98 - 98: OooOoo
  OOO0o000 = sys . executable
  os . execl ( OOO0o000 , OOO0o000 , * sys . argv )
  sys . exit ( )
  if 79 - 79: Ooo0Ooo * Ooo0Ooo - ooo000 - Iii1i
  if 5 - 5: IiIIii11Ii / i1iiIII111 . I1I % Iii1i . i1
  if 29 - 29: oOo0O00 + Oo / I11iiIi11i1I - oOo0O00 % i1i1i1111I / Ii
 @ staticmethod
 def restartsoft ( ) :
  if 39 - 39: I11iiIi11i1I - I11iiIi11i1I % i1iiIII111
  ii1i1iiI1 = mMonitorInfo . getmem ( )
  if 56 - 56: i1iiIII111 / IiIIii11Ii - I1Ii1I1 / Iii1i - i1 / OooOoo
  print ( "restartsoft ..." )
  mMonitorInfo . wglog ( "{} occupied memmory {} MB..." . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) , ii1i1iiI1 ) )
  mMonitorInfo . wglog ( "{}restartsoft ..." . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) ) )
  from twisted . internet import reactor
  if 28 - 28: i1I . I1Ii1I1 % IiIIii11Ii . Ii * ooOOO - oOO
  reactor . stop ( )
  OOO0o000 = sys . executable
  if 80 - 80: IiI11Ii111
  time . sleep ( 1 )
  import subprocess
  subprocess . run ( OOO0o000 )
  sys . exit ( )
  if 7 - 7: Iii1i . Oo . iI1iII1I1I1i - Oo - ooOOO % IIiIIiIi11I1
 @ staticmethod
 def exitsoft ( ) :
  if 90 - 90: Iii1i / oOo0O00
  ii1i1iiI1 = mMonitorInfo . getmem ( )
  print ( os . getpid ( ) )
  print ( "exitsoft ..." )
  mMonitorInfo . wglog ( "{} occupied memmory {} MB..." . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) , ii1i1iiI1 ) )
  mMonitorInfo . wglog ( "{} exitsoft ..." . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) ) )
  from twisted . internet import reactor
  if 54 - 54: I11iiIi11i1I . IiI11Ii111 + OooOoo % Oo - IiI11Ii111 % Oo
  reactor . stop ( )
  sys . exit ( )
  if 37 - 37: Oo
 @ staticmethod
 def printMemInfo ( ) :
  if 64 - 64: I1I % ooOOO
  ii1i1iiI1 = mMonitorInfo . getmem ( )
  mMonitorInfo . wglog ( "{} occupied memmory {} MB..." . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) , ii1i1iiI1 ) )
# dd678faae9ac167bc83abf78e5cb2f3f0688d3a3
