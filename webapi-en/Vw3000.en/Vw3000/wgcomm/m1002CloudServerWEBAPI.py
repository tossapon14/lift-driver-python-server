# cython:language_level=3
# python 3.7.9
# from m1001CloudServerUDP import *
# from mwgHtmlFile import *#
# 2022-05-31 18:27:32 不能优化...
from __future__ import print_function
import os
import sys
import socket
import binascii
import time
import datetime
import struct
import configparser
from twisted . internet . threads import deferToThread
from collections import deque
from twisted . internet . protocol import DatagramProtocol
from twisted . internet import reactor
if 16 - 16: i1i1i1111I / i1iiIII111
if 3 - 3: i1 % i1 % i1i1i1111I . Ii * i1
from . m1005rsacls import WGRsa
from . wgpacket import WGPacket , WGControllerinfo , WGSwipeRecord , WGTools , WGCommand
from . sm4 import CryptSM4 , SM4_ENCRYPT , SM4_DECRYPT
import subprocess
if 9 - 9: i1iiIII111
if 10 - 10: ooOOO / IIiIIiIi11I1 * oOO / i1I / i1I
from twisted . web . server import Site , NOT_DONE_YET
from twisted . web . resource import Resource
from twisted . internet import endpoints
if 61 - 61: Ooo0Ooo - I1I
from twisted . internet . task import deferLater
from twisted . internet import task
if 13 - 13: Ooo0Ooo
import json
from operator import itemgetter
if 46 - 46: iI1iII1I1I1i - Ii * Oo * Ii
from . wgpacket import WGPacket , WGControllerinfo , WGSwipeRecord , WGTools , WGCommand , WGSwipeRecord24Byte , wgGlobal
from . mMonitorInfo import wgcontrollerDoorStatus , mMonitorInfo
from . wgpacket import WGSwipeRecord16PrimByte
from . wgAppConfig import wgAppConfig
from tinydb import TinyDB , Query
from . m1006OptimizePrivilege import wgOptimizePrivilege
import re
import copy
class xid4webapi ( object ) :
 def __init__ ( self , oldxid , sender ) :
  self . xid = oldxid
  self . sender = sender
  self . currentTime = time . time ( )
  
class wgConRPCCommon ( DatagramProtocol ) :
 if 93 - 93: oOO - I1Ii1I1 - IIiIIiIi11I1 * ooOOO - i1
 _Global_xid = 0
 _xid = 0
 def __init__ ( self ) :
  self . dictXid = dict ( )
  if 39 - 39: oOO - oOO * i1 % IIiIIiIi11I1
 def getNewXid ( self ) :
  wgConRPCCommon . _Global_xid = wgConRPCCommon . _Global_xid + 1
  if ( wgConRPCCommon . _Global_xid >= 0x4fffffff ) or ( wgConRPCCommon . _Global_xid < 0x40000001 ) :
   wgConRPCCommon . _Global_xid = 0x40000001
  self . _xid = wgConRPCCommon . _Global_xid
  return self . _xid
 def startProtocol ( self ) :
  pass
 def run ( self , commandbytes , sender ) :
  if self . transport is None :
   return
  IIii = WGTools . getLongByByte ( commandbytes , 40 , 4 )
  OoOOOOO = self . getNewXid ( )
  OOo = OoOOOOO
  I1i1i = list ( commandbytes )
  for ii1ii in ( 40 , 41 , 42 , 43 ) :
   I1i1i [ ii1ii ] = OoOOOOO & 0xff
   OoOOOOO = OoOOOOO >> 8
  Ii1iI1IIi111 = xid4webapi ( IIii , sender )
  self . dictXid [ OOo ] = Ii1iI1IIi111
  
  if wgGlobal . allowprint :
   iI11i1iI1I1Ii = [ '%02X' % i for i in I1i1i ]
   wgAppConfig . logdebug ( "83 --HTTP Send 61005  DataLen=%d HexData: %s" % ( len ( I1i1i ) , " " . join ( iI11i1iI1I1Ii ) ) )
  #  print("83 --HTTP data send byte",commandbytes)
  if wgGlobal . dataserverIP == "0.0.0.0" :
   self . transport . write ( bytes ( I1i1i ) , ( "127.0.0.1" , wgGlobal . dataserverPort ) )
  else :
   self . transport . write ( bytes ( I1i1i ) , ( wgGlobal . dataserverIP , wgGlobal . dataserverPort ) )
  if self . dictXid . __len__ ( ) > 100 :
   IiI111IIi = self . dictXid . keys ( )
   OOoO = time . time ( )
   for ii1ii in list ( IiI111IIi ) :
    Ii1iI1IIi111 = self . dictXid . get ( ii1ii )
    if OOoO > Ii1iI1IIi111 . currentTime + 3 :
     self . dictXid . pop ( ii1ii , None )
     
 cmdWithResponseLocbyte8 = [ 0x40 ,
 0x50 ,
 0x52 ,
 0x54 ,
 0x56 ,
 0xB2 ,
 0x8a , 0x88 ,
 0xcc ,
 0x8e ,
 0x24 ,
 0
 ]
 def datagramReceived ( self , data , addr ) :
  if len ( data ) % 64 == 0 :
   i1II1 = WGPacket ( data , addr,"WebApi" )
   if wgGlobal . allowprint :
    iI11i1iI1I1Ii = [ '%02X' % i for i in data ]
    #print("116 web ",("**HTTP Receive 61005  DataLen=%d HexData: %s" % ( len ( data ) , " " . join ( iI11i1iI1I1Ii ) ) ))
    wgAppConfig . logdebug ( "116 web **HTTP Receive 61005  DataLen=%d HexData: %s" % ( len ( data ) , " " . join ( iI11i1iI1I1Ii ) ) )
   Ii1iI1IIi111 = self . dictXid . get ( i1II1 . sid )
   if Ii1iI1IIi111 is not None :
    OoOOOOO = Ii1iI1IIi111 . xid
    oOoOo = Ii1iI1IIi111 . sender
    oOoOo . runticks = time . time ( )
    if i1II1 . controllerSN == 0 :
     if 39 - 39: oOO
     oOoOo . runStatus = 2
    elif OoOOOOO == oOoOo . xid :
     if 17 - 17: Ii . oOo0O00 % OooOoo
     o0 = 0
     if i1II1 . cmdtype == 0 :
      if 37 - 37: iI1iII1I1I1i - I1Ii1I1 + ooOOO . IIiIIiIi11I1
      pass
     elif i1II1 . functionID in self . cmdWithResponseLocbyte8 :
      if data [ 8 ] == 1 :
       o0 = 0
      else :
       o0 = 1
     self . dictXid . pop ( i1II1 . sid , None )
     oOoOo . recv = data
     oOoOo . runStatus = o0
   del i1II1
   if 15 - 15: ooo000
   if 63 - 63: i1I
   if 81 - 81: OooOoo . i1I / i1i1i1111I + Oo / Ooo0Ooo % IiI11Ii111
class wgConRPC ( object ) :
 runStatus = - 1
 _Global_xid = 0
 _xid = 0
 recv = None
 if 77 - 77: I11iiIi11i1I / iI1iII1I1I1i - oOo0O00 - Ooo0Ooo % oOo0O00
 if 73 - 73: IiI11Ii111 . Oo * I1I / i1i1i1111I + I1Ii1I1
 if 31 - 31: i1i1i1111I % I1Ii1I1
 if 1 - 1: IiI11Ii111 - oOo0O00 - i1 . oOo0O00
 if 91 - 91: iI1iII1I1I1i * i1 . ooOOO
 def __init__ ( self ) :
  self . xid = None
  self . runticks = time . time ( )
  self . closed = False
  if 81 - 81: I1I * Oo - i1 % OooOoo * ooOOO
 def getNewXid ( self ) :
  wgConRPC . _Global_xid = wgConRPC . _Global_xid + 1
  if ( wgConRPC . _Global_xid >= 0x4fffffff ) or ( wgConRPC . _Global_xid < 0x40000001 ) :
   wgConRPC . _Global_xid = 0x40000001
  self . _xid = wgConRPC . _Global_xid
  self . xid = self . _xid
  return self . _xid
  if 19 - 19: Ii
  if 22 - 22: i1I % iI1iII1I1I1i + Oo
 def run ( self , command ) :
  self . runStatus = - 1
  oOoOo = self
  mMonitorInfo . wgConRPCCommonWebapi . run ( command , oOoOo )
  if 60 - 60: ooo000 + I11iiIi11i1I + IIiIIiIi11I1 % i1i1i1111I - Ii % Ooo0Ooo
  if 95 - 95: ooOOO % i1i1i1111I . i1
class wgCommStatus ( object ) :
 if 87 - 87: Iii1i % ooOOO * Ii % IIiIIiIi11I1 / I11iiIi11i1I
 tryMaxTimesCount = wgGlobal . commTimeout10ms
 tryResendCount = 0
 lastCommandByte = None
 privilegesAll = None
 privilegesSentIndex = 0
 errMessage = None
 cardbyte8 = False
 totalPrivilege = 0
 totalPrivilege2024err512 = 0
 sentPrivilegeIndex = 0
 getAllSwipeStep = 0
 recordIndexGot4GetSwipe = - 1
 recordlastSwipeIndex = - 1
 recordfirstSwipeIndex = - 1
 recordCount = 0
 recordList = [ ]
 responseStop = False
 loginOK = False
 if 84 - 84: I1Ii1I1 + Ooo0Ooo % IIiIIiIi11I1 * i1i1i1111I
 comm = None
 port1 = None
 createTime = time . time ( )
 deactivateTime = time . time ( ) + 5 * 60
 wgpacketList4Monitor = [ ]
 wgpacketList4MonitorQR = [ ]
 if 61 - 61: i1iiIII111 - Oo + I1Ii1I1
 if 43 - 43: IIiIIiIi11I1 * ooo000 + Ii % iI1iII1I1I1i
 paramsIndex = 0
 paramsCmd = None
 if 12 - 12: i1iiIII111 + ooo000 . I11iiIi11i1I
 paramsResultOK = [ ]
 paramsResultFailed = [ ]
 paramsResultNotConnected = [ ]
 paramsResultDetail = [ ]
 if 1 - 1: iI1iII1I1I1i % Ii - I11iiIi11i1I / IiI11Ii111 + iI1iII1I1I1i - Ii
 indexOfPrivilege = 0
 receviedSwipeIndex = - 1
 command63string = None
 receviedPrivilegesValidIndex = 0
 PrivilegeNum = 0
 if 27 - 27: OooOoo % iI1iII1I1I1i + IIiIIiIi11I1
 def reset ( self ) :
  self . paramsIndex = 0
  self . paramsCmd = None
  self . paramsResultOK = [ ]
  self . paramsResultFailed = [ ]
  self . paramsResultNotConnected = [ ]
  self . paramsResultDetail = [ ]
  if 16 - 16: IiI11Ii111
  if 31 - 31: oOo0O00 / Iii1i % Ooo0Ooo % i1 . iI1iII1I1I1i . Oo
  if 83 - 83: oOo0O00 - I11iiIi11i1I
  if 91 - 91: IIiIIiIi11I1 - i1 - iI1iII1I1I1i
  if 71 - 71: I1I - IiI11Ii111
  if 66 - 66: i1i1i1111I / Ooo0Ooo + I11iiIi11i1I + Iii1i + oOo0O00 + i1I
  if 75 - 75: OooOoo - oOO - IiIIii11Ii - oOO + ooo000 % iI1iII1I1I1i
  if 42 - 42: i1 * i1I
def getcontrolsegCommand ( wgCommStatusVal ) :
 if wgCommStatusVal . comm is None :
  wgCommStatusVal . comm = wgConRPC ( )
 OoOOOOO = wgCommStatusVal . comm . getNewXid ( )
 ooO0O0OO = None
 if ( wgCommStatusVal . method == 'UploadAllTimeProfiles' ) :
  if wgCommStatusVal . indexOfcontrolseg == - 1 :
   if 85 - 85: IIiIIiIi11I1 / OooOoo . i1I % Oo + Oo - I11iiIi11i1I
   ooO0O0OO = WGCommand . cmdclearAllcontrolseg64ByCloudServer ( wgCommStatusVal . conSN , OoOOOOO )
   wgCommStatusVal . indexOfcontrolseg = 0
   pass
  else :
   if 59 - 59: OooOoo
   if 53 - 53: i1i1i1111I / ooOOO - IiI11Ii111 + ooo000 * i1i1i1111I * i1iiIII111
   if 87 - 87: i1iiIII111 - IIiIIiIi11I1 * Ii % i1i1i1111I % i1
   if 81 - 81: i1 + i1i1i1111I * Oo - Oo * I1Ii1I1 - oOo0O00
   if 4 - 4: i1iiIII111
   if 8 - 8: IiIIii11Ii + OooOoo - i1
   if 68 - 68: I1Ii1I1 % I1Ii1I1 / IiI11Ii111 . ooo000
   if 80 - 80: IIiIIiIi11I1 / OooOoo % iI1iII1I1I1i / ooOOO * ooOOO - Iii1i
   if ( wgCommStatusVal . indexOfcontrolseg >= wgCommStatusVal . controlsegCount ) :
    if 60 - 60: oOO * i1i1i1111I / iI1iII1I1I1i
    return None
   ooO0O0OO = WGCommand . cmduploadAllcontrolseg64ByCloudServer ( wgCommStatusVal . conSN ,
 wgCommStatusVal . controlsegAll [
 wgCommStatusVal . indexOfcontrolseg + 0 ] ,
 OoOOOOO + 0 )
   wgCommStatusVal . indexOfcontrolseg = wgCommStatusVal . indexOfcontrolseg + 1
   if 45 - 45: Ooo0Ooo + ooOOO * oOo0O00 - ooo000 / IIiIIiIi11I1
 if wgCommStatusVal . method == 'ClearTimeProfiles' :
  ooO0O0OO = WGCommand . cmdclearAllcontrolseg64ByCloudServer ( wgCommStatusVal . conSN , OoOOOOO )
  wgCommStatusVal . indexOfcontrolseg = 0
 return ooO0O0OO
 if 14 - 14: i1I - IiIIii11Ii
 if 74 - 74: oOo0O00 * ooo000 . ooOOO
class wgDoorControllerWEBApi ( Resource ) :
 isLeaf = True
 dictControllersRecordIndex4Moinitor = dict ( )
 arrUsers = dict ( )
 if 2 - 2: Ii * IIiIIiIi11I1 % i1 + IiIIii11Ii % i1
 if 82 - 82: ooOOO % OooOoo
 if 81 - 81: Ii
 if 40 - 40: i1I . OooOoo + oOo0O00 . i1iiIII111
 if 96 - 96: I1I / oOO / I11iiIi11i1I + I11iiIi11i1I
 if 35 - 35: IIiIIiIi11I1 + oOo0O00
 if 96 - 96: iI1iII1I1I1i . OooOoo . i1
 if 87 - 87: ooo000 * IiIIii11Ii % ooo000 . ooOOO . Oo % iI1iII1I1I1i
 if 48 - 48: ooOOO * ooo000 % IiIIii11Ii * i1 . Iii1i - IiI11Ii111
 if 72 - 72: i1 % i1i1i1111I * iI1iII1I1I1i
 if 90 - 90: Ooo0Ooo * OooOoo . Ii
 if 5 - 5: Oo - i1 . oOO
 if 18 - 18: IiIIii11Ii - oOO * i1I - OooOoo
 if 54 - 54: IIiIIiIi11I1 . Ooo0Ooo % Ii + IiIIii11Ii * iI1iII1I1I1i / iI1iII1I1I1i
 if 31 - 31: IiIIii11Ii . IiIIii11Ii % Ii
 if 51 - 51: Oo / i1i1i1111I - I1I
 if 83 - 83: Iii1i % i1iiIII111 . OooOoo / I1I % oOO . I1I
 if 76 - 76: i1iiIII111 / OooOoo
 def __init__ ( self ) :
  super ( wgDoorControllerWEBApi , self ) . __init__ ( )
  self . taskMain = task . LoopingCall ( self . checkRunning )
  self . taskMain . start ( 30 , True )
  if 77 - 77: ooOOO
 def checkRunning ( self ) :
  try :
   mMonitorInfo . checkoverrun ( )
   mMonitorInfo . checkAllControllersNotConnected ( )
   if not ( self . arrUsers is None ) :
    if len ( self . arrUsers ) > 0 :
     iIii1iiiIi = time . time ( )
     if 76 - 76: I1Ii1I1 . Ii + OooOoo
     if 95 - 95: Oo % i1i1i1111I * iI1iII1I1I1i - IiIIii11Ii
     if 66 - 66: iI1iII1I1I1i . i1 % Ii % I11iiIi11i1I * oOo0O00
     if 59 - 59: Ii . ooo000 - Oo - iI1iII1I1I1i - i1i1i1111I . i1iiIII111
     for ii1ii in list ( self . arrUsers . keys ( ) ) :
      if iIii1iiiIi > self . arrUsers [ ii1ii ] . deactivateTime :
       self . arrUsers . pop ( ii1ii )
   wgOptimizePrivilege . work ( )
  except Exception as iI11 :
   if 75 - 75: i1iiIII111 * IiI11Ii111 - oOo0O00 % I11iiIi11i1I - IiI11Ii111
   print ( iI11 )
   if 56 - 56: Oo
   if 84 - 84: I1I % iI1iII1I1I1i - Ooo0Ooo / iI1iII1I1I1i + Ooo0Ooo - Oo
 def checkCompressSend ( self , wgCommStatusVal ) :
  O0OOo0O = wgCommStatusVal . privilegesAll [ wgCommStatusVal . privilegesSentIndex ]
  iiI = 240
  if wgCommStatusVal . cardbyte8 :
   iiI = 120
  if iiI > wgCommStatusVal . totalPrivilege - wgCommStatusVal . privilegesSentIndex :
   iiI = wgCommStatusVal . totalPrivilege - wgCommStatusVal . privilegesSentIndex
  if iiI > wgCommStatusVal . cardCount :
   iiI = wgCommStatusVal . cardCount
  I1i1 = datetime . datetime . now ( )
  oO0O0oO0 = len ( O0OOo0O )
  if 40 - 40: i1I . I1I % OooOoo
  for ii1ii in range ( 1 , iiI ) :
   oO0 = wgCommStatusVal . privilegesAll [ ii1ii ]
   if 48 - 48: ooOOO
   if 74 - 74: oOO - IiI11Ii111
   if 79 - 79: oOO * IiI11Ii111 . ooOOO * I1Ii1I1 . oOo0O00 + i1iiIII111
   if 45 - 45: I1Ii1I1
   if 19 - 19: ooo000 * OooOoo . Iii1i * I11iiIi11i1I . I1I
   if 49 - 49: i1iiIII111 - IiIIii11Ii / i1iiIII111 + i1I
   if 77 - 77: Ii
   if 20 - 20: Ii % i1i1i1111I
   if ( ( ( O0OOo0O [ 1 ] == oO0 [ 1 ] )
   or ( ( I1i1 >= O0OOo0O [ 1 ] ) and ( I1i1 >= oO0 [ 1 ] ) ) )
   # Ooo0Ooo - IiI11Ii111 - iI1iII1I1I1i
   and ( O0OOo0O [ 2 : oO0O0oO0 ] == oO0 [ 2 : oO0O0oO0 ] ) ) :
    if 54 - 54: I11iiIi11i1I / IiIIii11Ii . Ooo0Ooo
    pass
   else :
    return False
  return True
  if 15 - 15: i1I * I11iiIi11i1I - oOo0O00
  if 6 - 6: IiI11Ii111 - Ii
 def getPrivilegeCommand ( self , wgCommStatusVal ) :
  if wgCommStatusVal . comm is None :
   wgCommStatusVal . comm = wgConRPC ( )
  OoOOOOO = wgCommStatusVal . comm . getNewXid ( )
  ooO0O0OO = None
  if wgCommStatusVal . method == 'UploadAllPrivilegesByZip' :
   if wgCommStatusVal . cardbyte8 :
    ooO0O0OO = WGCommand . cmduploadAllPriviege1024_Card8PostByCloudServer ( wgCommStatusVal . conSN ,
 wgCommStatusVal . privilegesAll ,
 wgCommStatusVal . cardCount ,
 wgCommStatusVal . indexOfPrivilege ,
 OoOOOOO ,
 wgCommStatusVal . totalPrivilege ,
 wgCommStatusVal . sentPrivilegeIndex )
    wgCommStatusVal . indexOfPrivilege = wgCommStatusVal . indexOfPrivilege + 120
   else :
    ooO0O0OO = WGCommand . cmduploadAllPriviege1024_Card4PostByCloudServer ( wgCommStatusVal . conSN ,
 wgCommStatusVal . privilegesAll ,
 wgCommStatusVal . cardCount ,
 wgCommStatusVal . indexOfPrivilege ,
 OoOOOOO ,
 wgCommStatusVal . totalPrivilege ,
 wgCommStatusVal . sentPrivilegeIndex )
    wgCommStatusVal . indexOfPrivilege = wgCommStatusVal . indexOfPrivilege + 240
  if wgCommStatusVal . method == 'UploadAllPrivileges' :
   if self . checkCompressSend ( wgCommStatusVal ) :
    if wgCommStatusVal . cardbyte8 :
     ooO0O0OO = WGCommand . cmduploadAllPriviege1024_Card8PostByCloudServer ( wgCommStatusVal . conSN ,
 wgCommStatusVal . privilegesAll ,
 wgCommStatusVal . cardCount ,
 wgCommStatusVal . indexOfPrivilege ,
 OoOOOOO ,
 wgCommStatusVal . totalPrivilege ,
 wgCommStatusVal . sentPrivilegeIndex )
     wgCommStatusVal . indexOfPrivilege = wgCommStatusVal . indexOfPrivilege + 120
    else :
     ooO0O0OO = WGCommand . cmduploadAllPriviege1024_Card4PostByCloudServer ( wgCommStatusVal . conSN ,
 wgCommStatusVal . privilegesAll ,
 wgCommStatusVal . cardCount ,
 wgCommStatusVal . indexOfPrivilege ,
 OoOOOOO ,
 wgCommStatusVal . totalPrivilege ,
 wgCommStatusVal . sentPrivilegeIndex )
     wgCommStatusVal . indexOfPrivilege = wgCommStatusVal . indexOfPrivilege + 240
   else :
    ooO0O0OO = WGCommand . cmduploadAllPriviege1024PostByCloudServer ( wgCommStatusVal . conSN ,
 wgCommStatusVal . privilegesAll ,
 wgCommStatusVal . cardCount ,
 wgCommStatusVal . indexOfPrivilege , OoOOOOO ,
 wgCommStatusVal . totalPrivilege ,
 wgCommStatusVal . sentPrivilegeIndex )
    wgCommStatusVal . indexOfPrivilege = wgCommStatusVal . indexOfPrivilege + 16
    if 1 - 1: I1I + OooOoo
  if wgCommStatusVal . method == 'AddEditPrivilege' :
   ooO0O0OO = WGCommand . cmduploadPrivieges0x50ByCloudServer ( wgCommStatusVal . conSN ,
 wgCommStatusVal . privilegesAll ,
 wgCommStatusVal . cardCount ,
 wgCommStatusVal . indexOfPrivilege , OoOOOOO )
   wgCommStatusVal . indexOfPrivilege = wgCommStatusVal . indexOfPrivilege + 16
  if wgCommStatusVal . method == 'DeletePrivilege' :
   ooO0O0OO = WGCommand . cmdDeletePriviegeByCloudServer ( wgCommStatusVal . conSN , wgCommStatusVal . privilegesAll ,
 wgCommStatusVal . cardCount ,
 wgCommStatusVal . indexOfPrivilege , OoOOOOO )
   wgCommStatusVal . indexOfPrivilege = wgCommStatusVal . indexOfPrivilege + 16
  return ooO0O0OO
  if 98 - 98: i1iiIII111 + Iii1i . IIiIIiIi11I1
 def getHolidayConfigCommand ( self , wgCommStatusVal ) :
  if wgCommStatusVal . comm is None :
   wgCommStatusVal . comm = wgConRPC ( )
  OoOOOOO = wgCommStatusVal . comm . getNewXid ( )
  ooO0O0OO = None
  if wgCommStatusVal . method == 'UploadHolidayControl' :
   if wgCommStatusVal . indexOfcontrolseg == - 1 :
    if 96 - 96: OooOoo / oOO - i1 * I11iiIi11i1I
    o0oOoOoO = b'17CC0000FFFFFFFFA5'
    ooO0O0OO = WGCommand . cmdgetComm64X37 ( wgCommStatusVal . conSN , o0oOoOoO , OoOOOOO )
    wgCommStatusVal . indexOfcontrolseg = 0
    pass
   else :
    if wgCommStatusVal . indexOfcontrolseg >= wgCommStatusVal . controlsegCount :
     if 74 - 74: ooo000 % Ooo0Ooo * Oo + ooo000
     return None
    ooO0O0OO = WGCommand . cmduploadAllHolidayConfig64ByCloudServer ( wgCommStatusVal . conSN ,
 wgCommStatusVal . controlsegAll [
 wgCommStatusVal . indexOfcontrolseg + 0 ] ,
 OoOOOOO + 0 )
    wgCommStatusVal . indexOfcontrolseg = wgCommStatusVal . indexOfcontrolseg + 1
    if 3 - 3: IiI11Ii111 / IiIIii11Ii - i1i1i1111I
    if 56 - 56: i1
    if 56 - 56: I11iiIi11i1I - ooo000 . i1iiIII111 + i1iiIII111 / I1Ii1I1
    if 10 - 10: Oo * I11iiIi11i1I % IiIIii11Ii / OooOoo + i1
    if 14 - 14: I1I + I1Ii1I1
    if 78 - 78: i1i1i1111I * I1Ii1I1
    if 99 - 99: iI1iII1I1I1i - i1I % i1I - IiI11Ii111 * i1iiIII111 + OooOoo
   if wgCommStatusVal . holidaysNO > 0 :
    ooO0O0OO [ 21 ] = wgCommStatusVal . holidaysNO
    if 57 - 57: IIiIIiIi11I1
  return ooO0O0OO
  if 57 - 57: ooOOO + Ii % I11iiIi11i1I + oOo0O00 . iI1iII1I1I1i - Ii
  if 8 - 8: i1i1i1111I + i1i1i1111I * IiI11Ii111
 def dealGettingSwipe ( self , wgCommStatusVal ) :
  O00oO00oO0O = wgCommStatusVal . comm . recv
  wgCommStatusVal . recordIndexGot4GetSwipe = WGTools . getLongByByte ( O00oO00oO0O , 8 , 4 )
  iiI1i11ii = False
  ooO0O0OO = None
  if ( len ( O00oO00oO0O ) == 64 ) or ( len ( O00oO00oO0O ) == 1024 ) :
   for ii1ii in range ( 0 , 1 ) :
    I111iIIII = O00oO00oO0O [ 64 * ii1ii + 12 ]
    if I111iIIII == 0 :
     if 53 - 53: IiI11Ii111 * i1iiIII111 . i1i1i1111I
     if 43 - 43: oOO
     if 87 - 87: ooOOO + IiI11Ii111 * i1iiIII111 / i1i1i1111I
     if ( wgCommStatusVal . recordIndexGot4GetSwipe >= wgCommStatusVal . recordlastSwipeIndex ) or (
 wgCommStatusVal . recordIndexGot4GetSwipe == 0 ) :
      iiI1i11ii = True
      return ooO0O0OO
     else :
      wgCommStatusVal . recordIndexGot4GetSwipe = WGTools . getLongByByte ( O00oO00oO0O , 64 * ii1ii + 8 ,
 4 )
      if 75 - 75: IiIIii11Ii / ooo000 + IiI11Ii111 / i1i1i1111I * oOO + ooo000
     break
    if I111iIIII == 0xff :
     if wgCommStatusVal . recordIndexGot4GetSwipe > wgCommStatusVal . recordlastSwipeIndex or wgCommStatusVal . recordfirstSwipeIndex > wgCommStatusVal . recordIndexGot4GetSwipe :
      o0000o00O0Oo = 0
      wgCommStatusVal . processStep = 1
      wgCommStatusVal . getAllSwipeStep = 1
      if 47 - 47: I1I / IIiIIiIi11I1 + I1I
      OoOOOOO = wgCommStatusVal . comm . getNewXid ( )
      ooO0O0OO = WGCommand . cmdgetrecord64ByCloudServer ( wgCommStatusVal . conSN , 0 ,
 OoOOOOO )
      if 29 - 29: i1i1i1111I / oOo0O00
      return ooO0O0OO
     break
    wgCommStatusVal . recordCount = wgCommStatusVal . recordCount + 1
    wgCommStatusVal . recordList . append ( WGSwipeRecord ( O00oO00oO0O [ 64 * ii1ii : 64 * ii1ii + 63 ] ) . getDescriptionJSON ( ) )
    wgCommStatusVal . recordIndexGot4GetSwipe = WGTools . getLongByByte ( O00oO00oO0O , 64 * ii1ii + 8 , 4 )
    if len ( O00oO00oO0O ) == 64 :
     break
   if ( ( wgCommStatusVal . getSwipeMaxlen > 0 ) and (
 wgCommStatusVal . recordCount >= wgCommStatusVal . getSwipeMaxlen ) ) :
    iiI1i11ii = True
    if 13 - 13: I11iiIi11i1I % i1iiIII111 . OooOoo % ooo000 % OooOoo
   elif len ( O00oO00oO0O ) == 1024 :
    if wgGlobal . supportNXP4G :
     for ii1ii in range ( 0 , 60 - 1 ) :
      if 21 - 21: IiI11Ii111 * I1Ii1I1
      oO00oO0O = WGSwipeRecord16PrimByte ( O00oO00oO0O , 64 + 4 + 16 * ii1ii , ii1ii )
      I111iIIII = oO00oO0O . recordType
      if I111iIIII == 0 :
       if 97 - 97: i1 - i1 % IIiIIiIi11I1 + IiIIii11Ii / i1I * iI1iII1I1I1i
       if 60 - 60: I11iiIi11i1I - Ooo0Ooo % I1Ii1I1
       if 26 - 26: ooOOO / IIiIIiIi11I1 . oOO + I11iiIi11i1I . Oo
       if wgCommStatusVal . recordIndexGot4GetSwipe >= wgCommStatusVal . recordlastSwipeIndex :
        iiI1i11ii = True
        if 37 - 37: I1Ii1I1
        break
       else :
        wgCommStatusVal . recordIndexGot4GetSwipe = wgCommStatusVal . recordIndexGot4GetSwipe + 1
        if 35 - 35: OooOoo % i1i1i1111I - iI1iII1I1I1i / IiIIii11Ii
        continue
        if 4 - 4: ooo000 . IiIIii11Ii % ooo000 / i1i1i1111I
      if I111iIIII == 0xff :
       if wgCommStatusVal . recordIndexGot4GetSwipe > wgCommStatusVal . recordlastSwipeIndex or wgCommStatusVal . recordfirstSwipeIndex > wgCommStatusVal . recordIndexGot4GetSwipe :
        iiI1i11ii = True
        if 48 - 48: i1iiIII111 . Oo
        if 92 - 92: OooOoo + Ii / IIiIIiIi11I1 + OooOoo * IIiIIiIi11I1 * iI1iII1I1I1i
        break
       else :
        wgCommStatusVal . recordIndexGot4GetSwipe = wgCommStatusVal . recordIndexGot4GetSwipe + 1
        if 79 - 79: i1i1i1111I
        continue
      wgCommStatusVal . recordCount = wgCommStatusVal . recordCount + 1
      wgCommStatusVal . recordList . append ( oO00oO0O . getDescriptionJSON ( ) )
      wgCommStatusVal . recordIndexGot4GetSwipe = wgCommStatusVal . recordIndexGot4GetSwipe + 1
      if ( ( wgCommStatusVal . getSwipeMaxlen > 0 ) and (
 wgCommStatusVal . recordCount >= wgCommStatusVal . getSwipeMaxlen ) ) :
       iiI1i11ii = True
       if 3 - 3: OooOoo / IiI11Ii111 % I11iiIi11i1I
       break
    else :
     if 55 - 55: oOo0O00
     for ii1ii in range ( 0 , 40 - 1 ) :
      I111iIIII = O00oO00oO0O [
 64 + 4 + 24 * ii1ii + 4 ]
      if I111iIIII == 0 :
       if 31 - 31: Ii . Ooo0Ooo / IiI11Ii111
       if 59 - 59: Oo
       if 64 - 64: Iii1i % I11iiIi11i1I * i1 % OooOoo * oOo0O00
       if wgCommStatusVal . recordIndexGot4GetSwipe >= wgCommStatusVal . recordlastSwipeIndex :
        iiI1i11ii = True
        if 55 - 55: IiI11Ii111
        break
       else :
        wgCommStatusVal . recordIndexGot4GetSwipe = wgCommStatusVal . recordIndexGot4GetSwipe + 1
        if 46 - 46: Ooo0Ooo % I1Ii1I1
        continue
        if 86 - 86: I11iiIi11i1I . i1i1i1111I + oOO % I11iiIi11i1I % Iii1i % ooo000
      if I111iIIII == 0xff :
       if wgCommStatusVal . recordIndexGot4GetSwipe > wgCommStatusVal . recordlastSwipeIndex or wgCommStatusVal . recordfirstSwipeIndex > wgCommStatusVal . recordIndexGot4GetSwipe :
        iiI1i11ii = True
        if 61 - 61: ooo000
        if 48 - 48: Iii1i * i1i1i1111I + IiIIii11Ii
        break
       else :
        wgCommStatusVal . recordIndexGot4GetSwipe = wgCommStatusVal . recordIndexGot4GetSwipe + 1
        if 31 - 31: Oo * i1iiIII111 % Ii / oOO + I1Ii1I1 + iI1iII1I1I1i
        continue
      wgCommStatusVal . recordCount = wgCommStatusVal . recordCount + 1
      wgCommStatusVal . recordList . append (
 WGSwipeRecord24Byte ( O00oO00oO0O , 64 + 4 + 24 * ii1ii , ii1ii ) . getDescriptionJSON ( ) )
      wgCommStatusVal . recordIndexGot4GetSwipe = wgCommStatusVal . recordIndexGot4GetSwipe + 1
      if ( ( wgCommStatusVal . getSwipeMaxlen > 0 ) and (
 wgCommStatusVal . recordCount >= wgCommStatusVal . getSwipeMaxlen ) ) :
       iiI1i11ii = True
       if 90 - 90: I1Ii1I1 * i1i1i1111I / iI1iII1I1I1i * Ii
       break
  if iiI1i11ii :
   if 38 - 38: I1I . Ii
   pass
  else :
   wgCommStatusVal . recordIndexGot4GetSwipe = wgCommStatusVal . recordIndexGot4GetSwipe + 1
   if 41 - 41: ooo000 % IIiIIiIi11I1 % ooOOO
   OoOOOOO = wgCommStatusVal . comm . getNewXid ( )
   ooO0O0OO = WGCommand . cmdgetrecord1024_Card8ByCloudServer ( wgCommStatusVal . conSN ,
 wgCommStatusVal . recordIndexGot4GetSwipe ,
 OoOOOOO )
  return ooO0O0OO
  if 5 - 5: oOo0O00 / Ii + i1iiIII111 * Oo + Ooo0Ooo + ooo000
 def dealGettingSwipeWithTimeControl ( self ,
 wgCommStatusVal ) :
  O00oO00oO0O = wgCommStatusVal . comm . recv
  if wgCommStatusVal . getAllSwipeStep == 1 :
   if wgCommStatusVal . getRecordTimeControl > 0 :
    if wgCommStatusVal . getRecordGotLastIndex > 1 :
     wgCommStatusVal . getAllSwipeStep = 4
     OoOOOOO = wgCommStatusVal . comm . getNewXid ( )
     ooO0O0OO = WGCommand . cmdgetrecord1024_Card8ByCloudServer ( wgCommStatusVal . conSN ,
 wgCommStatusVal . recordIndexGot4GetSwipe ,
 OoOOOOO )
     if 96 - 96: i1iiIII111 - IIiIIiIi11I1 / IIiIIiIi11I1 * IiIIii11Ii
     if 67 - 67: Ooo0Ooo . Ooo0Ooo . IiI11Ii111
     if 24 - 24: i1iiIII111 + i1i1i1111I . oOo0O00 + iI1iII1I1I1i + IiI11Ii111
     if 92 - 92: iI1iII1I1I1i / iI1iII1I1I1i + IiIIii11Ii . IiI11Ii111
     if 56 - 56: Ii * ooo000 . IiIIii11Ii
     return ooO0O0OO
     if 66 - 66: I1Ii1I1 * OooOoo . iI1iII1I1I1i % OooOoo . i1 . IiIIii11Ii
    Oo0o0OOOOo0 = WGTools . getLongByByte ( O00oO00oO0O , 64 + 8 , 4 )
    II1Iiii1 = WGTools . getLongByByte ( O00oO00oO0O , 64 + 64 + 8 , 4 )
    II1iII1Ii1 = WGTools . getLongByByte ( O00oO00oO0O , 64 + 64 + 64 + 8 , 4 )
    if II1Iiii1 < 1000 :
     if 37 - 37: I1I - OooOoo . iI1iII1I1I1i . iI1iII1I1I1i / i1iiIII111 . IiIIii11Ii
     wgCommStatusVal . recordIndexGot4GetSwipe = Oo0o0OOOOo0
     pass
    else :
     Ii1111 = WGSwipeRecord ( O00oO00oO0O [ 64 : 64 + 63 ] ) . getDescriptionJSON ( )
     wgAppConfig . wglog ( Ii1111 )
     IiiiiiIiI1 = WGSwipeRecord ( O00oO00oO0O [ 64 * 2 : 64 * 2 + 63 ] ) . getDescriptionJSON ( )
     wgAppConfig . wglog ( IiiiiiIiI1 )
     wgCommStatusVal . getAllSwipeStep = 3
     if Oo0o0OOOOo0 > 0 and datetime . datetime . strptime ( Ii1111 [ "Time" ] ,
 "%Y-%m-%d %H:%M:%S" ) > wgCommStatusVal . dtpDeactivate :
      wgCommStatusVal . recordIndexGot4GetSwipe = II1Iiii1
      if 74 - 74: oOO - IiI11Ii111 / i1i1i1111I
     elif II1Iiii1 > 0 and datetime . datetime . strptime ( IiiiiiIiI1 [ "Time" ] ,
 "%Y-%m-%d %H:%M:%S" ) < wgCommStatusVal . dtpActivate :
      wgCommStatusVal . recordIndexGot4GetSwipe = II1Iiii1
      if 9 - 9: IIiIIiIi11I1 - Ooo0Ooo % Ooo0Ooo
     else :
      wgCommStatusVal . getAllSwipeStep = 3
      OoOOOOO = wgCommStatusVal . comm . getNewXid ( )
      ooO0O0OO = WGCommand . cmdgetrecord1024_64byteByCloudServer ( wgCommStatusVal . conSN ,
 Oo0o0OOOOo0 , II1Iiii1 ,
 OoOOOOO )
      return ooO0O0OO
    wgCommStatusVal . getAllSwipeStep = 4
    if wgCommStatusVal . recordIndexGot4GetSwipe <= 0 :
     wgCommStatusVal . recordIndexGot4GetSwipe = Oo0o0OOOOo0
    OoOOOOO = wgCommStatusVal . comm . getNewXid ( )
    ooO0O0OO = WGCommand . cmdgetrecord1024_Card8ByCloudServer ( wgCommStatusVal . conSN ,
 wgCommStatusVal . recordIndexGot4GetSwipe ,
 OoOOOOO )
    if 74 - 74: OooOoo
    if 41 - 41: iI1iII1I1I1i . I11iiIi11i1I - OooOoo + i1I % OooOoo / Ooo0Ooo
    if 65 - 65: Oo
    if 67 - 67: I1Ii1I1 + I1Ii1I1
    return ooO0O0OO
  if wgCommStatusVal . getAllSwipeStep == 3 :
   if len ( O00oO00oO0O ) == 1024 :
    if 42 - 42: IiIIii11Ii / oOo0O00 % ooOOO . oOO / OooOoo + oOo0O00
    i1ii1111I1i = 0
    i1oO00oO00O0O = 0
    for oOOOo0ooOOOO in range ( 16 ) :
     IiI1I1IIiI1 = WGSwipeRecord ( O00oO00oO0O [ 64 * oOOOo0ooOOOO : 64 * oOOOo0ooOOOO + 63 ] ) . getDescriptionJSON ( )
     if 'Time' not in IiI1I1IIiI1 :
      break
      if 72 - 72: i1iiIII111
     if datetime . datetime . strptime ( IiI1I1IIiI1 [ "Time" ] ,
 "%Y-%m-%d %H:%M:%S" ) <= wgCommStatusVal . dtpActivate :
      i1ii1111I1i = IiI1I1IIiI1 [ "RecordIndex" ]
     else :
      i1oO00oO00O0O = IiI1I1IIiI1 [ "RecordIndex" ]
      break
    if i1ii1111I1i > 0 and i1oO00oO00O0O - i1ii1111I1i > 1000 :
     wgCommStatusVal . getAllSwipeStep = 3
     OoOOOOO = wgCommStatusVal . comm . getNewXid ( )
     ooO0O0OO = WGCommand . cmdgetrecord1024_64byteByCloudServer ( wgCommStatusVal . conSN ,
 i1ii1111I1i , i1oO00oO00O0O ,
 OoOOOOO )
    else :
     wgCommStatusVal . recordIndexGot4GetSwipe = i1ii1111I1i
     if 31 - 31: ooOOO . i1 - Oo / Ii
     if 38 - 38: Ooo0Ooo % I1Ii1I1 / i1I + i1iiIII111
     wgCommStatusVal . getAllSwipeStep = 4
     OoOOOOO = wgCommStatusVal . comm . getNewXid ( )
     ooO0O0OO = WGCommand . cmdgetrecord1024_Card8ByCloudServer ( wgCommStatusVal . conSN ,
 wgCommStatusVal . recordIndexGot4GetSwipe ,
 OoOOOOO )
    return ooO0O0OO
  if not wgCommStatusVal . getAllSwipeStep == 4 :
   return None
   if 25 - 25: I11iiIi11i1I - iI1iII1I1I1i
  wgCommStatusVal . recordIndexGot4GetSwipe = WGTools . getLongByByte ( O00oO00oO0O , 8 , 4 )
  iiI1i11ii = False
  ooO0O0OO = None
  if ( len ( O00oO00oO0O ) == 64 ) or ( len ( O00oO00oO0O ) == 1024 ) :
   for ii1ii in range ( 0 , 1 ) :
    I111iIIII = O00oO00oO0O [ 64 * ii1ii + 12 ]
    if I111iIIII == 0 :
     if 64 - 64: Iii1i - ooo000 . I11iiIi11i1I
     if 59 - 59: i1I / IiIIii11Ii
     if ( wgCommStatusVal . recordIndexGot4GetSwipe >= wgCommStatusVal . recordlastSwipeIndex ) or (
 wgCommStatusVal . recordIndexGot4GetSwipe == 0 ) :
      iiI1i11ii = True
      return ooO0O0OO
     else :
      wgCommStatusVal . recordIndexGot4GetSwipe = WGTools . getLongByByte ( O00oO00oO0O , 64 * ii1ii + 8 ,
 4 )
      if 7 - 7: oOo0O00
     break
    if I111iIIII == 0xff :
     if 64 - 64: IIiIIiIi11I1 * oOO + Oo . OooOoo - ooOOO
     if 94 - 94: IiIIii11Ii - ooo000 . Ii
     if 73 - 73: IiIIii11Ii / oOo0O00 % ooo000 . iI1iII1I1I1i % oOO
     if 36 - 36: IiI11Ii111 * OooOoo . ooo000 . i1iiIII111 + oOO
     if 47 - 47: IiI11Ii111 / I11iiIi11i1I
     if 52 - 52: Ii . OooOoo . i1iiIII111 * I11iiIi11i1I - iI1iII1I1I1i
     if 20 - 20: OooOoo % IiI11Ii111 + I1Ii1I1 + IiI11Ii111 - oOo0O00
     if 76 - 76: I11iiIi11i1I % IIiIIiIi11I1 % i1I
     if 39 - 39: IiIIii11Ii . Oo + i1I - oOo0O00
     if wgCommStatusVal . recordIndexGot4GetSwipe > wgCommStatusVal . recordlastSwipeIndex or wgCommStatusVal . recordfirstSwipeIndex > wgCommStatusVal . recordIndexGot4GetSwipe :
      o0000o00O0Oo = 0
      wgCommStatusVal . processStep = 1
      wgCommStatusVal . getAllSwipeStep = 1
      if 93 - 93: Iii1i * IIiIIiIi11I1 % i1I + i1 % Ii * i1I
      OoOOOOO = wgCommStatusVal . comm . getNewXid ( )
      ooO0O0OO = WGCommand . cmdgetrecord64ByCloudServer ( wgCommStatusVal . conSN , 0 ,
 OoOOOOO )
      if 62 - 62: IiI11Ii111 % ooo000
      return ooO0O0OO
     break
    IiI1I1IIiI1 = WGSwipeRecord ( O00oO00oO0O [ 64 * ii1ii : 64 * ii1ii + 63 ] ) . getDescriptionJSON ( )
    if datetime . datetime . strptime ( IiI1I1IIiI1 [ "Time" ] ,
 "%Y-%m-%d %H:%M:%S" ) > wgCommStatusVal . dtpDeactivate :
     iiI1i11ii = True
     break
    elif datetime . datetime . strptime ( IiI1I1IIiI1 [ "Time" ] ,
 "%Y-%m-%d %H:%M:%S" ) < wgCommStatusVal . dtpActivate :
     pass
    else :
     wgCommStatusVal . recordCount = wgCommStatusVal . recordCount + 1
     wgCommStatusVal . recordList . append ( IiI1I1IIiI1 )
    wgCommStatusVal . recordIndexGot4GetSwipe = WGTools . getLongByByte ( O00oO00oO0O , 64 * ii1ii + 8 , 4 )
    if len ( O00oO00oO0O ) == 64 :
     break
   if ( ( wgCommStatusVal . getSwipeMaxlen > 0 ) and (
 wgCommStatusVal . recordCount >= wgCommStatusVal . getSwipeMaxlen ) ) :
    iiI1i11ii = True
    if 19 - 19: Ii / Oo % Iii1i / i1iiIII111 - OooOoo - Ooo0Ooo
   elif len ( O00oO00oO0O ) == 1024 :
    if wgGlobal . supportNXP4G > 0 :
     for ii1ii in range ( 0 , 60 - 1 ) :
      if 89 - 89: I11iiIi11i1I - IiI11Ii111
      oO00oO0O = WGSwipeRecord16PrimByte ( O00oO00oO0O , 64 + 4 + 16 * ii1ii , ii1ii )
      I111iIIII = oO00oO0O . recordType
      if I111iIIII == 0 :
       if 61 - 61: Ii * OooOoo * I1I % i1iiIII111 % IIiIIiIi11I1 * I11iiIi11i1I
       if 49 - 49: iI1iII1I1I1i / i1iiIII111 % oOO
       if 46 - 46: ooOOO * IIiIIiIi11I1 % i1 / oOO + i1 + oOo0O00
       if wgCommStatusVal . recordIndexGot4GetSwipe >= wgCommStatusVal . recordlastSwipeIndex :
        iiI1i11ii = True
        if 99 - 99: I1I * IIiIIiIi11I1 * i1iiIII111
        break
       else :
        wgCommStatusVal . recordIndexGot4GetSwipe = wgCommStatusVal . recordIndexGot4GetSwipe + 1
        if 62 - 62: ooOOO % Oo + i1I
        continue
        if 87 - 87: ooo000 - OooOoo + Ii + i1i1i1111I + IiIIii11Ii
      if I111iIIII == 0xff :
       if wgCommStatusVal . recordIndexGot4GetSwipe > wgCommStatusVal . recordlastSwipeIndex or wgCommStatusVal . recordfirstSwipeIndex > wgCommStatusVal . recordIndexGot4GetSwipe :
        iiI1i11ii = True
        if 57 - 57: IIiIIiIi11I1 + I1I / ooOOO % ooOOO % Oo / IiI11Ii111
        if 95 - 95: i1 / I11iiIi11i1I . i1 / Oo . Ooo0Ooo
        break
       else :
        wgCommStatusVal . recordIndexGot4GetSwipe = wgCommStatusVal . recordIndexGot4GetSwipe + 1
        if 43 - 43: Oo - OooOoo * oOO . Ooo0Ooo / IIiIIiIi11I1 * IIiIIiIi11I1
        continue
        if 84 - 84: i1iiIII111 + oOo0O00
      IiI1I1IIiI1 = oO00oO0O . getDescriptionJSON ( )
      if "Time" in IiI1I1IIiI1 :
       if datetime . datetime . strptime ( IiI1I1IIiI1 [ "Time" ] ,
 "%Y-%m-%d %H:%M:%S" ) > wgCommStatusVal . dtpDeactivate :
        iiI1i11ii = True
        break
       elif datetime . datetime . strptime ( IiI1I1IIiI1 [ "Time" ] ,
 "%Y-%m-%d %H:%M:%S" ) < wgCommStatusVal . dtpActivate :
        pass
       else :
        wgCommStatusVal . recordCount = wgCommStatusVal . recordCount + 1
        wgCommStatusVal . recordList . append ( IiI1I1IIiI1 )
        if 83 - 83: i1i1i1111I
        if 84 - 84: oOO / Ii * Ooo0Ooo / Ii / ooo000
        if 64 - 64: oOo0O00 * Ii
      wgCommStatusVal . recordIndexGot4GetSwipe = wgCommStatusVal . recordIndexGot4GetSwipe + 1
      if ( ( wgCommStatusVal . getSwipeMaxlen > 0 ) and (
 wgCommStatusVal . recordCount >= wgCommStatusVal . getSwipeMaxlen ) ) :
       iiI1i11ii = True
       break
    else :
     for ii1ii in range ( 0 , 40 - 1 ) :
      I111iIIII = O00oO00oO0O [ 64 + 4 + 24 * ii1ii + 4 ]
      if I111iIIII == 0 :
       if 2 - 2: IiI11Ii111 % i1iiIII111 . oOo0O00
       if 59 - 59: I11iiIi11i1I % OooOoo - iI1iII1I1I1i % I1I + i1iiIII111 . I1Ii1I1
       if wgCommStatusVal . recordIndexGot4GetSwipe >= wgCommStatusVal . recordlastSwipeIndex :
        iiI1i11ii = True
        if 94 - 94: ooOOO * I1Ii1I1 * i1iiIII111 . oOo0O00
        break
       else :
        wgCommStatusVal . recordIndexGot4GetSwipe = wgCommStatusVal . recordIndexGot4GetSwipe + 1
        if 73 - 73: I1Ii1I1 / ooo000 % I11iiIi11i1I - i1i1i1111I + Oo - I1Ii1I1
        continue
        if 18 - 18: i1 + ooOOO . i1 - iI1iII1I1I1i
      if I111iIIII == 0xff :
       if 97 - 97: oOo0O00 + i1I % Iii1i
       if 34 - 34: i1 + Oo . oOo0O00 - ooo000 / I11iiIi11i1I * oOo0O00
       if wgCommStatusVal . recordIndexGot4GetSwipe > wgCommStatusVal . recordlastSwipeIndex or wgCommStatusVal . recordfirstSwipeIndex > wgCommStatusVal . recordIndexGot4GetSwipe :
        iiI1i11ii = True
        if 89 - 89: oOo0O00
        if 48 - 48: i1 / IIiIIiIi11I1 / iI1iII1I1I1i / IiI11Ii111 * IiIIii11Ii
        break
       else :
        wgCommStatusVal . recordIndexGot4GetSwipe = wgCommStatusVal . recordIndexGot4GetSwipe + 1
        if 54 - 54: IIiIIiIi11I1 % I1I % IiI11Ii111 / I11iiIi11i1I . I11iiIi11i1I - IiIIii11Ii
        continue
      IiI1I1IIiI1 = WGSwipeRecord24Byte ( O00oO00oO0O , 64 + 4 + 24 * ii1ii , ii1ii ) . getDescriptionJSON ( )
      if datetime . datetime . strptime ( IiI1I1IIiI1 [ "Time" ] ,
 "%Y-%m-%d %H:%M:%S" ) > wgCommStatusVal . dtpDeactivate :
       iiI1i11ii = True
       break
      elif datetime . datetime . strptime ( IiI1I1IIiI1 [ "Time" ] ,
 "%Y-%m-%d %H:%M:%S" ) < wgCommStatusVal . dtpActivate :
       pass
      else :
       wgCommStatusVal . recordCount = wgCommStatusVal . recordCount + 1
       wgCommStatusVal . recordList . append ( IiI1I1IIiI1 )
       if 10 - 10: Ii . I11iiIi11i1I % i1I / OooOoo % I1Ii1I1
       if 42 - 42: Oo - I1I * i1I * i1i1i1111I - I11iiIi11i1I
       if 58 - 58: iI1iII1I1I1i
      wgCommStatusVal . recordIndexGot4GetSwipe = wgCommStatusVal . recordIndexGot4GetSwipe + 1
      if ( ( wgCommStatusVal . getSwipeMaxlen > 0 ) and (
 wgCommStatusVal . recordCount >= wgCommStatusVal . getSwipeMaxlen ) ) :
       iiI1i11ii = True
       break
  if iiI1i11ii :
   if 17 - 17: iI1iII1I1I1i - Ii % iI1iII1I1I1i % oOo0O00 * Iii1i
   pass
  else :
   wgCommStatusVal . recordIndexGot4GetSwipe = wgCommStatusVal . recordIndexGot4GetSwipe + 1
   OoOOOOO = wgCommStatusVal . comm . getNewXid ( )
   ooO0O0OO = WGCommand . cmdgetrecord1024_Card8ByCloudServer ( wgCommStatusVal . conSN ,
 wgCommStatusVal . recordIndexGot4GetSwipe ,
 OoOOOOO )
  return ooO0O0OO
  if 51 - 51: I1I . i1i1i1111I % Ii
  if 55 - 55: i1i1i1111I * Ii % i1i1i1111I
 def dealGettingPrivileges ( self , wgCommStatusVal ) :
  oOoo00 = wgCommStatusVal . comm . recv
  iiI1i11ii = False
  ooO0O0OO = None
  if len ( oOoo00 ) == 1024 :
   for oOOOo0ooOOOO in range ( 16 ) :
    O00oO00oO0O = oOoo00 [ oOOOo0ooOOOO * 64 : ( oOOOo0ooOOOO + 1 ) * 64 ]
    OOOOo000 = struct . unpack_from ( "I" , O00oO00oO0O , 8 ) [ 0 ]
    Ii1 = struct . unpack_from ( "I" , O00oO00oO0O , 44 ) [ 0 ]
    OOOOo000 = OOOOo000 + ( Ii1 << 32 )
    if OOOOo000 >= 0x8000000000000000 :
     OOOOo000 = OOOOo000 - 0x10000000000000000
     if 51 - 51: i1 / Iii1i . iI1iII1I1I1i + oOO * Ooo0Ooo
    if OOOOo000 == 0 :
     if 69 - 69: i1 / IiIIii11Ii - ooOOO / I1I
     if 93 - 93: Ii
     wgCommStatusVal . recordIndexGot4GetSwipe = wgCommStatusVal . recordIndexGot4GetSwipe + oOOOo0ooOOOO - 1
     iiI1i11ii = True
     break
    elif OOOOo000 == 0xffffffff :
     continue
    oooo0 = "{0:0>2X}{1:0>2X}-{2:0>2X}-{3:0>2X}" . format ( O00oO00oO0O [ 12 ] , O00oO00oO0O [ 13 ] , O00oO00oO0O [ 14 ] , O00oO00oO0O [ 15 ] )
    if wgCommStatusVal . conSN < 300000000 and ( not O00oO00oO0O [ 48 ] == 3 ) :
     if O00oO00oO0O [ 50 ] != 0 or O00oO00oO0O [ 51 ] != 0 or O00oO00oO0O [ 52 ] != 0 :
      oooo0 = "{0:0>2X}{1:0>2X}-{2:0>2X}-{3:0>2X} {4:0>2X}:{5:0>2X}:{6:0>2X}" . format ( O00oO00oO0O [ 12 ] , O00oO00oO0O [ 13 ] ,
 O00oO00oO0O [ 14 ] , O00oO00oO0O [ 15 ] ,
 O00oO00oO0O [ 50 ] , O00oO00oO0O [ 51 ] ,
 O00oO00oO0O [ 52 ] )
    try :
     I11ii1iIIi1 = oooo0
    except Exception as i1Ii :
     pass
     I11ii1iIIi1 = datetime . datetime . strptime ( "2020-01-01 00:00:00" , "%Y-%m-%d %H:%M:%S" )
     if 94 - 94: i1I + i1iiIII111 % oOo0O00 / I11iiIi11i1I / i1
    oooo0 = "{0:0>2X}{1:0>2X}-{2:0>2X}-{3:0>2X}" . format ( O00oO00oO0O [ 16 ] , O00oO00oO0O [ 17 ] , O00oO00oO0O [ 18 ] , O00oO00oO0O [ 19 ] )
    if O00oO00oO0O [ 38 ] != 0 or O00oO00oO0O [ 39 ] != 0 :
     oooo0 = "{0:0>2X}{1:0>2X}-{2:0>2X}-{3:0>2X} {4:0>2X}:{5:0>2X}" . format ( O00oO00oO0O [ 16 ] , O00oO00oO0O [ 17 ] , O00oO00oO0O [ 18 ] ,
 O00oO00oO0O [ 19 ] , O00oO00oO0O [ 38 ] , O00oO00oO0O [ 39 ] )
     if 53 - 53: Ii + i1I % I1Ii1I1
    if wgCommStatusVal . conSN < 300000000 and ( not O00oO00oO0O [ 48 ] == 3 ) :
     if O00oO00oO0O [ 38 ] != 0 or O00oO00oO0O [ 39 ] != 0 or O00oO00oO0O [ 49 ] != 0 :
      oooo0 = "{0:0>2X}{1:0>2X}-{2:0>2X}-{3:0>2X} {4:0>2X}:{5:0>2X}:{6:0>2X}" . format ( O00oO00oO0O [ 16 ] , O00oO00oO0O [ 17 ] ,
 O00oO00oO0O [ 18 ] , O00oO00oO0O [ 19 ] ,
 O00oO00oO0O [ 38 ] , O00oO00oO0O [ 39 ] ,
 O00oO00oO0O [ 49 ] )
      if 81 - 81: oOO - Ii - ooo000 + i1iiIII111 % Ooo0Ooo * Ooo0Ooo
    try :
     Ii1IiiI1 = oooo0
    except Exception as i1Ii :
     pass
     Ii1IiiI1 = datetime . datetime . strptime ( "2099-12-31 23:59:59" , "%Y-%m-%d %H:%M:%S" )
     if 19 - 19: oOO . Ooo0Ooo - I11iiIi11i1I % OooOoo
    ooO0oO = O00oO00oO0O [ 20 ]
    o0ooOO000o = O00oO00oO0O [ 21 ]
    i111iIiIIii = O00oO00oO0O [ 22 ]
    iIi111iIi1III = O00oO00oO0O [ 23 ]
    OOO0OO = struct . unpack_from ( "I" , O00oO00oO0O , 24 ) [ 0 ]
    OOO0OO = OOO0OO & 0xffffff
    wgCommStatusVal . receviedPrivilegesValidIndex = wgCommStatusVal . receviedPrivilegesValidIndex + 1
    if O00oO00oO0O [ 48 ] == 0x3 :
     if 13 - 13: i1iiIII111 - IiIIii11Ii / Ooo0Ooo + i1I . OooOoo / Iii1i
     if 34 - 34: i1I % Ooo0Ooo * OooOoo + i1iiIII111 / i1
     if 49 - 49: IIiIIiIi11I1 / i1iiIII111 % IIiIIiIi11I1 + IIiIIiIi11I1 * iI1iII1I1I1i
     if 22 - 22: I1Ii1I1 + oOO / I1Ii1I1 - Ii % Ii % i1i1i1111I
     if 86 - 86: Iii1i
     ooo0ooo0OOo0 = WGTools . getLongByByte ( O00oO00oO0O , 20 , 4 )
     Ooo0 = [ ]
     for O0 in range ( 32 ) :
      if ooo0ooo0OOo0 & ( 1 << O0 ) :
       Ooo0 . append ( O0 + 2 )
     oo0 = [ ]
     for O0 in range ( 24 ) :
      if OOO0OO & ( 1 << O0 ) :
       oo0 . append ( O0 + 2 )
     i11II = (
 { "ID" : wgCommStatusVal . recordIndexGot4GetSwipe + oOOOo0ooOOOO , "CardNO" : OOOOo000 ,
 "BeginDateTime" : I11ii1iIIi1 ,
 "EndDateTime" : Ii1IiiI1 ,
 "UnifiedControlTimeProfileArray" : Ooo0 ,
 "HolidayControlArray" : oo0 } )
    else :
     i11II = (
 { "ID" : wgCommStatusVal . recordIndexGot4GetSwipe + oOOOo0ooOOOO , "CardNO" : OOOOo000 ,
 "BeginDateTime" : I11ii1iIIi1 ,
 "EndDateTime" : Ii1IiiI1 , "Door1TimeProfileID" : ooO0oO ,
 "Door2TimeProfileID" : o0ooOO000o , "Door3TimeProfileID" : i111iIiIIii ,
 "Door4TimeProfileID" : iIi111iIi1III , "UserPassword" : OOO0OO } )
     if O00oO00oO0O [ 48 ] == 0x2 :
      i11II = ( { "ID" : wgCommStatusVal . recordIndexGot4GetSwipe + oOOOo0ooOOOO , "CardNO" : OOOOo000 ,
 "BeginDateTime" : I11ii1iIIi1 ,
 "EndDateTime" : Ii1IiiI1 , "Door1TimeProfileID" : ooO0oO ,
 "Door2TimeProfileID" : o0ooOO000o , "Door3TimeProfileID" : i111iIiIIii ,
 "Door4TimeProfileID" : iIi111iIi1III , "UserPassword" : OOO0OO ,
 "OnlyOnce" : "Enabled" } )
     if 180000000 > wgCommStatusVal . conSN > 170000000 :
      OOO = ( O00oO00oO0O [ 21 ] , O00oO00oO0O [ 22 ] , O00oO00oO0O [ 23 ] , O00oO00oO0O [ 29 ] , O00oO00oO0O [ 30 ] )
      ooO0o00ooOOO0 = [ ]
      oo0ooOO0O0o0 = 0
      for i11IIiI111iiIii1i in OOO :
       for O0 in range ( 8 ) :
        oo0ooOO0O0o0 += 1
        if i11IIiI111iiIii1i & ( 1 << O0 ) :
         ooO0o00ooOOO0 . append ( oo0ooOO0O0o0 )
      o0ooOO000o = 0
      i111iIiIIii = 0
      iIi111iIi1III = 0
      i11II = ( { "ID" : wgCommStatusVal . recordIndexGot4GetSwipe + oOOOo0ooOOOO , "CardNO" : OOOOo000 ,
 "BeginDateTime" : I11ii1iIIi1 ,
 "EndDateTime" : Ii1IiiI1 , "Door1TimeProfileID" : ooO0oO ,
 "Door2TimeProfileID" : o0ooOO000o , "Door3TimeProfileID" : i111iIiIIii ,
 "Door4TimeProfileID" : iIi111iIi1III ,
 "AllowFloorsNO" : ooO0o00ooOOO0 ,
 "UserPassword" : OOO0OO } )
      if O00oO00oO0O [ 48 ] == 0x2 :
       i11II = ( { "ID" : wgCommStatusVal . recordIndexGot4GetSwipe + oOOOo0ooOOOO , "CardNO" : OOOOo000 ,
 "BeginDateTime" : I11ii1iIIi1 ,
 "EndDateTime" : Ii1IiiI1 , "Door1TimeProfileID" : ooO0oO ,
 "Door2TimeProfileID" : o0ooOO000o , "Door3TimeProfileID" : i111iIiIIii ,
 "Door4TimeProfileID" : iIi111iIi1III ,
 "AllowFloorsNO" : ooO0o00ooOOO0 ,
 "UserPassword" : OOO0OO ,
 "OnlyOnce" : "Enabled" } )
       if 97 - 97: i1i1i1111I - I1Ii1I1 + i1 % ooo000 % oOO * i1iiIII111
    wgCommStatusVal . recordCount = wgCommStatusVal . recordCount + 1
    wgCommStatusVal . recordList . append ( i11II )
   if not iiI1i11ii :
    wgCommStatusVal . recordIndexGot4GetSwipe = wgCommStatusVal . recordIndexGot4GetSwipe + 16
    if 50 - 50: i1i1i1111I / IiIIii11Ii % Oo . i1 - i1iiIII111 . IiI11Ii111
   if wgCommStatusVal . receviedPrivilegesValidIndex >= wgCommStatusVal . PrivilegeNum :
    iiI1i11ii = True
    if 99 - 99: ooo000 % Iii1i + ooOOO * IIiIIiIi11I1 - i1
  if ( iiI1i11ii ) :
   if 46 - 46: Ooo0Ooo - i1I / ooo000 * IiI11Ii111 . oOo0O00
   pass
  else :
   if 32 - 32: i1i1i1111I . OooOoo + OooOoo - ooo000 * IiIIii11Ii + Oo
   if 12 - 12: oOo0O00
   OoOOOOO = wgCommStatusVal . comm . getNewXid ( )
   ooO0O0OO = WGCommand . cmdgetPriviegeInfoByIndex1024ByCloudServer ( wgCommStatusVal . conSN ,
 wgCommStatusVal . recordIndexGot4GetSwipe ,
 OoOOOOO )
  return ooO0O0OO
  if 57 - 57: Oo + i1i1i1111I / I1Ii1I1
 def dealGettingControlSegments ( self , wgCommStatusVal ) :
  oOoo00 = wgCommStatusVal . comm . recv
  iiI1i11ii = False
  ooO0O0OO = None
  if ( len ( oOoo00 ) == 1024 ) :
   for oOOOo0ooOOOO in range ( 16 ) :
    O00oO00oO0O = oOoo00 [ oOOOo0ooOOOO * 64 : ( oOOOo0ooOOOO + 1 ) * 64 ]
    O00OoooO0o = O00oO00oO0O [ 8 ]
    if O00OoooO0o < 2 :
     if 77 - 77: ooo000 + oOo0O00 . ooo000 - oOO . i1
     continue
     if 74 - 74: ooo000 / OooOoo / oOo0O00 + IIiIIiIi11I1 + OooOoo
    oooo0 = "{0:0>2X}{1:0>2X}-{2:0>2X}-{3:0>2X}" . format ( O00oO00oO0O [ 9 ] , O00oO00oO0O [ 10 ] , O00oO00oO0O [ 11 ] , O00oO00oO0O [ 12 ] )
    try :
     I11ii1iIIi1 = oooo0
    except Exception as i1Ii :
     pass
     I11ii1iIIi1 = datetime . datetime . strptime ( "2020-01-01" , "%Y-%m-%d" )
     if 9 - 9: ooOOO - Ooo0Ooo
    oooo0 = "{0:0>2X}{1:0>2X}-{2:0>2X}-{3:0>2X}" . format ( O00oO00oO0O [ 13 ] , O00oO00oO0O [ 14 ] , O00oO00oO0O [ 15 ] , O00oO00oO0O [ 16 ] )
    try :
     Ii1IiiI1 = oooo0
    except Exception as i1Ii :
     pass
     Ii1IiiI1 = datetime . datetime . strptime ( "2099-12-31" , "%Y-%m-%d" )
     if 39 - 39: IiIIii11Ii . i1 + IIiIIiIi11I1 * IiI11Ii111
    ooO0oO = "{0:0>2X}:{1:0>2X}" . format ( O00oO00oO0O [ 24 ] , O00oO00oO0O [ 25 ] )
    o0ooOO000o = "{0:0>2X}:{1:0>2X}" . format ( O00oO00oO0O [ 26 ] , O00oO00oO0O [ 27 ] )
    i111iIiIIii = "{0:0>2X}:{1:0>2X}" . format ( O00oO00oO0O [ 28 ] , O00oO00oO0O [ 29 ] )
    iIi111iIi1III = "{0:0>2X}:{1:0>2X}" . format ( O00oO00oO0O [ 30 ] , O00oO00oO0O [ 31 ] )
    IiI = "{0:0>2X}:{1:0>2X}" . format ( O00oO00oO0O [ 32 ] , O00oO00oO0O [ 33 ] )
    I1IIIII = "{0:0>2X}:{1:0>2X}" . format ( O00oO00oO0O [ 34 ] , O00oO00oO0O [ 35 ] )
    if 84 - 84: oOo0O00 / IiI11Ii111 + I1I * i1iiIII111 - I1Ii1I1
    OOO0OO = struct . unpack_from ( "I" , O00oO00oO0O , 24 ) [ 0 ]
    OOO0OO = OOO0OO & 0xffffff
    wgCommStatusVal . receviedPrivilegesValidIndex = wgCommStatusVal . receviedPrivilegesValidIndex + 1
    i11II = ( { "TimeProfileID" : O00OoooO0o , "BeginDate" : I11ii1iIIi1 , "EndDate" : Ii1IiiI1 ,
 "Mon" : O00oO00oO0O [ 17 ] , "Tue" : O00oO00oO0O [ 18 ] , "Wed" : O00oO00oO0O [ 19 ] ,
 "Thu" : O00oO00oO0O [ 20 ] , "Fri" : O00oO00oO0O [ 21 ] , "Sat" : O00oO00oO0O [ 22 ] , "Sun" : O00oO00oO0O [ 23 ] ,
 "TimeZone1BeginTime" : ooO0oO , "TimeZone1EndTime" : o0ooOO000o ,
 "TimeZone2BeginTime" : i111iIiIIii , "TimeZone2EndTime" : iIi111iIi1III ,
 "TimeZone3BeginTime" : IiI , "TimeZone3EndTime" : I1IIIII ,
 "NextLinkedTimeProfileID" : O00oO00oO0O [ 36 ] ,
 "HolidayControl" : O00oO00oO0O [ 47 ]
    } )
    wgCommStatusVal . recordCount = wgCommStatusVal . recordCount + 1
    wgCommStatusVal . recordList . append ( i11II )
   if not iiI1i11ii :
    wgCommStatusVal . recordIndexGot4GetSwipe = wgCommStatusVal . recordIndexGot4GetSwipe + 16
    if 51 - 51: IIiIIiIi11I1 + i1 % i1iiIII111
   if wgCommStatusVal . receviedPrivilegesValidIndex >= 255 :
    iiI1i11ii = True
    if 49 - 49: IiIIii11Ii - i1I . I1I
  if ( iiI1i11ii ) :
   if 76 - 76: oOO / iI1iII1I1I1i . I1I * oOo0O00 - i1i1i1111I
   pass
  else :
   if 53 - 53: OooOoo - oOo0O00 * ooOOO / OooOoo * Ooo0Ooo * ooo000
   if 10 - 10: IIiIIiIi11I1 % ooo000 % I11iiIi11i1I % Ooo0Ooo
   OoOOOOO = wgCommStatusVal . comm . getNewXid ( )
   ooO0O0OO = WGCommand . cmdgetControlSegmentInfoByIndex1024ByCloudServer ( wgCommStatusVal . conSN ,
 wgCommStatusVal . recordIndexGot4GetSwipe ,
 OoOOOOO )
  return ooO0O0OO
  if 70 - 70: IiIIii11Ii
  if 90 - 90: i1i1i1111I % i1 . IiIIii11Ii * IiI11Ii111 / Ii
 def getSwipeBuffer ( self , wgCommStatusVal ) :
  O00oO00oO0O = wgCommStatusVal . comm . recv
  wgCommStatusVal . recordIndexGot4GetSwipe = WGTools . getLongByByte ( O00oO00oO0O , 8 , 4 )
  iiI1i11ii = False
  ooO0O0OO = None
  if 73 - 73: ooo000 * Ooo0Ooo + Iii1i . ooOOO . I11iiIi11i1I / I11iiIi11i1I
  wgCommStatusVal . wgpacketList4Monitor . append ( wgCommStatusVal . comm . recv )
  if 72 - 72: i1I * iI1iII1I1I1i / ooo000 + i1I - I11iiIi11i1I
  if ( 20 > len ( wgCommStatusVal . wgpacketList4Monitor ) ) :
   o0oOoOoO = b'172000009DC99A3B'
   OoOOOOO = wgCommStatusVal . comm . getNewXid ( )
   wgCommStatusVal . conSN = 999999901
   ooO0O0OO = WGCommand . cmdgetComm64X37 ( wgCommStatusVal . conSN , o0oOoOoO , OoOOOOO )
  return ooO0O0OO
  if 20 - 20: IIiIIiIi11I1 . oOo0O00 . Ooo0Ooo
  if 11 - 11: OooOoo
 def getNewSwipes ( self , wgCommStatusVal ) :
  OOo0OOO = [ ]
  for ii1ii in wgCommStatusVal . wgpacketList4Monitor :
   I1IIiIi1iiI1i = WGControllerinfo ( ii1ii , ( "0.0.0.0" , 0 ) )
   if I1IIiIi1iiI1i . recordIndex >= 1 :
    if I1IIiIi1iiI1i . controllerSN not in self . dictControllersRecordIndex4Moinitor :
     if 87 - 87: i1 * I11iiIi11i1I
     self . dictControllersRecordIndex4Moinitor [
 I1IIiIi1iiI1i . controllerSN ] = 0 if I1IIiIi1iiI1i . recordIndex <= 1 else I1IIiIi1iiI1i . recordIndex - 1
    I1IIiIi1iiI1i . getNewSwipeJSON ( self . dictControllersRecordIndex4Moinitor [ I1IIiIi1iiI1i . controllerSN ] ,
 OOo0OOO )
    self . dictControllersRecordIndex4Moinitor [ I1IIiIi1iiI1i . controllerSN ] = I1IIiIi1iiI1i . recordIndex
  return OOo0OOO
  if 23 - 23: i1iiIII111 / Ooo0Ooo % i1 - I1Ii1I1 - I1Ii1I1
  if 82 - 82: ooo000 - IiI11Ii111 . iI1iII1I1I1i / Ooo0Ooo % Iii1i - I1I
 def getPrivilegInfo ( self , wgCommStatusVal ) :
  OOo0OOO = [ ]
  if 27 - 27: i1i1i1111I * Oo % oOO
  O00oO00oO0O = wgCommStatusVal . comm . recv
  OOOOo000 = struct . unpack_from ( "I" , O00oO00oO0O , 8 ) [ 0 ]
  Ii1 = struct . unpack_from ( "I" , O00oO00oO0O , 44 ) [ 0 ]
  OOOOo000 = OOOOo000 + ( Ii1 << 32 )
  if OOOOo000 >= 0x8000000000000000 :
   OOOOo000 = OOOOo000 - 0x10000000000000000
   if 24 - 24: I1I + Oo - ooOOO
  oooo0 = "{0:0>2X}{1:0>2X}-{2:0>2X}-{3:0>2X}" . format ( O00oO00oO0O [ 12 ] , O00oO00oO0O [ 13 ] , O00oO00oO0O [ 14 ] , O00oO00oO0O [ 15 ] )
  try :
   I11ii1iIIi1 = oooo0
  except Exception as i1Ii :
   pass
   I11ii1iIIi1 = datetime . datetime . strptime ( "2020-01-01 00:00:00" , "%Y-%m-%d %H:%M:%S" )
   if 86 - 86: i1iiIII111 % ooo000 % ooo000 % i1I
  oooo0 = "{0:0>2X}{1:0>2X}-{2:0>2X}-{3:0>2X}" . format ( O00oO00oO0O [ 16 ] , O00oO00oO0O [ 17 ] , O00oO00oO0O [ 18 ] , O00oO00oO0O [ 19 ] )
  if O00oO00oO0O [ 38 ] != 0 or O00oO00oO0O [ 39 ] != 0 :
   oooo0 = "{0:0>2X}{1:0>2X}-{2:0>2X}-{3:0>2X} {4:0>2X}:{5:0>2X}" . format ( O00oO00oO0O [ 16 ] , O00oO00oO0O [ 17 ] , O00oO00oO0O [ 18 ] ,
 O00oO00oO0O [ 19 ] , O00oO00oO0O [ 38 ] , O00oO00oO0O [ 39 ] )
   if 15 - 15: iI1iII1I1I1i + I1Ii1I1 % oOo0O00
  if wgCommStatusVal . conSN < 300000000 and ( not O00oO00oO0O [ 48 ] == 3 ) :
   if O00oO00oO0O [ 38 ] != 0 or O00oO00oO0O [ 39 ] != 0 or O00oO00oO0O [ 49 ] != 0 :
    oooo0 = "{0:0>2X}{1:0>2X}-{2:0>2X}-{3:0>2X} {4:0>2X}:{5:0>2X}:{6:0>2X}" . format ( O00oO00oO0O [ 16 ] , O00oO00oO0O [ 17 ] ,
 O00oO00oO0O [ 18 ] , O00oO00oO0O [ 19 ] ,
 O00oO00oO0O [ 38 ] , O00oO00oO0O [ 39 ] ,
 O00oO00oO0O [ 49 ] )
  try :
   Ii1IiiI1 = oooo0
  except Exception as i1Ii :
   pass
   Ii1IiiI1 = datetime . datetime . strptime ( "2099-12-31 23:59:59" , "%Y-%m-%d %H:%M:%S" )
   if 79 - 79: OooOoo . Oo + oOo0O00 / I1Ii1I1 . IiIIii11Ii
  ooO0oO = O00oO00oO0O [ 20 ]
  o0ooOO000o = O00oO00oO0O [ 21 ]
  i111iIiIIii = O00oO00oO0O [ 22 ]
  iIi111iIi1III = O00oO00oO0O [ 23 ]
  OOO0OO = struct . unpack_from ( "I" , O00oO00oO0O , 24 ) [ 0 ]
  OOO0OO = OOO0OO & 0xffffff
  if O00oO00oO0O [ 48 ] == 0x3 :
   ooo0ooo0OOo0 = WGTools . getLongByByte ( O00oO00oO0O , 20 , 4 )
   Ooo0 = [ ]
   for O0 in range ( 32 ) :
    if ooo0ooo0OOo0 & ( 1 << O0 ) :
     Ooo0 . append ( O0 + 2 )
   oo0 = [ ]
   for O0 in range ( 24 ) :
    if OOO0OO & ( 1 << O0 ) :
     oo0 . append ( O0 + 2 )
   i11II = ( { "CardNO" : OOOOo000 , "BeginDateTime" : I11ii1iIIi1 ,
 "EndDateTime" : Ii1IiiI1 ,
 "UnifiedControlTimeProfileArray" : Ooo0 ,
 "HolidayControlArray" : oo0 } )
  else :
   i11II = ( { "CardNO" : OOOOo000 , "BeginDateTime" : I11ii1iIIi1 ,
 "EndDateTime" : Ii1IiiI1 , "Door1TimeProfileID" : ooO0oO ,
 "Door2TimeProfileID" : o0ooOO000o , "Door3TimeProfileID" : i111iIiIIii ,
 "Door4TimeProfileID" : iIi111iIi1III , "UserPassword" : OOO0OO } )
   if 180000000 > wgCommStatusVal . conSN > 170000000 :
    OOO = ( O00oO00oO0O [ 21 ] , O00oO00oO0O [ 22 ] , O00oO00oO0O [ 23 ] , O00oO00oO0O [ 29 ] , O00oO00oO0O [ 30 ] )
    ooO0o00ooOOO0 = [ ]
    oo0ooOO0O0o0 = 0
    for i11IIiI111iiIii1i in OOO :
     for O0 in range ( 8 ) :
      oo0ooOO0O0o0 += 1
      if i11IIiI111iiIii1i & ( 1 << O0 ) :
       ooO0o00ooOOO0 . append ( oo0ooOO0O0o0 )
    o0ooOO000o = 0
    i111iIiIIii = 0
    iIi111iIi1III = 0
    i11II = ( { "CardNO" : OOOOo000 ,
 "BeginDateTime" : I11ii1iIIi1 ,
 "EndDateTime" : Ii1IiiI1 , "Door1TimeProfileID" : ooO0oO ,
 "Door2TimeProfileID" : o0ooOO000o , "Door3TimeProfileID" : i111iIiIIii ,
 "Door4TimeProfileID" : iIi111iIi1III ,
 "AllowFloorsNO" : ooO0o00ooOOO0 ,
 "UserPassword" : OOO0OO } )
    if 89 - 89: ooo000 % Ooo0Ooo
    if 77 - 77: ooo000 % Ooo0Ooo
    if 24 - 24: oOO * I1Ii1I1 * I1Ii1I1 % IIiIIiIi11I1
  OOo0OOO . append ( i11II )
  return OOo0OOO
  if 37 - 37: i1iiIII111 / iI1iII1I1I1i
 def nxp4GDelay ( self ) :
  if wgGlobal . supportNXP4G > 0 :
   if 80 - 80: IiIIii11Ii
   pass
   if 2 - 2: I1I / oOO - IIiIIiIi11I1 % Ooo0Ooo
   if 88 - 88: iI1iII1I1I1i - I1Ii1I1 - i1I . Iii1i
 def _delayedRender ( self , request ) :
  if 98 - 98: Ii + ooOOO
  if 29 - 29: I1Ii1I1 + i1I - IIiIIiIi11I1 * I11iiIi11i1I % Oo
  if 74 - 74: ooOOO
  if 100 - 100: oOO + iI1iII1I1I1i . I1I % Oo - i1
  if 39 - 39: iI1iII1I1I1i
  if 34 - 34: iI1iII1I1I1i . i1 . I1I
  if 95 - 95: IiIIii11Ii * IiI11Ii111 * Ooo0Ooo * IiI11Ii111 / OooOoo
  if 27 - 27: i1I . IiIIii11Ii
  if 69 - 69: oOO % i1iiIII111 / oOo0O00
  if request in self . arrUsers :
   O0ooOoO0o0 = self . arrUsers [ request ]
   if O0ooOoO0o0 . responseStop :
    return
  else :
   return
   if 17 - 17: i1iiIII111 / i1
  ooO0O0OO = None
  if wgGlobal . debugWEBAPI :
   mMonitorInfo . printCHS ( " _delayedRender wgCommStatusVal.tryMaxTimesCount {0} 接收 {1} " . format (
 time . strftime ( '%Y-%m-%d %H:%M:%S' ) , O0ooOoO0o0 . tryMaxTimesCount ) )
   mMonitorInfo . wglog ( " _delayedRender wgCommStatusVal.tryMaxTimesCount {0} 接收 {1} " . format (
 time . strftime ( '%Y-%m-%d %H:%M:%S' ) , O0ooOoO0o0 . tryMaxTimesCount ) )
   if 98 - 98: IIiIIiIi11I1 - i1I / ooOOO * Ooo0Ooo * iI1iII1I1I1i - i1i1i1111I
  if O0ooOoO0o0 . comm . runStatus == - 1 :
   O0ooOoO0o0 . tryMaxTimesCount = O0ooOoO0o0 . tryMaxTimesCount - 1
   if O0ooOoO0o0 . tryMaxTimesCount > 0 :
    O0ooOoO0o0 . tryResendCount = O0ooOoO0o0 . tryResendCount + 1
    if 82 - 82: ooo000
    if 66 - 66: IiIIii11Ii + IIiIIiIi11I1 - i1I + i1i1i1111I . iI1iII1I1I1i * IiIIii11Ii
    if 9 - 9: I1I - I1I - ooOOO - oOo0O00 + i1iiIII111
    if 71 - 71: i1I / i1iiIII111 - Ii * Oo . iI1iII1I1I1i
    if 3 - 3: I1Ii1I1
    if O0ooOoO0o0 . method in [ 'UploadAllPrivileges' ,
 'UploadAllPrivilegesByZip' ] :
     pass
     if 57 - 57: Ooo0Ooo . OooOoo / oOo0O00 * I1Ii1I1
     if 36 - 36: IiIIii11Ii
     if 33 - 33: IiIIii11Ii
     if 86 - 86: Ii / oOo0O00 - i1 * i1i1i1111I - Oo * Iii1i
    elif wgGlobal . supportNXP4G > 0 :
     if O0ooOoO0o0 . tryResendCount > 60 :
      O0ooOoO0o0 . tryResendCount = 0
      O0ooOoO0o0 . comm . run ( O0ooOoO0o0 . lastCommandByte )
    elif O0ooOoO0o0 . tryResendCount > 30 :
     O0ooOoO0o0 . tryResendCount = 0
     O0ooOoO0o0 . comm . run ( O0ooOoO0o0 . lastCommandByte )
     if 28 - 28: OooOoo . i1 % iI1iII1I1I1i % Iii1i
    II1 = deferLater ( reactor , 0.01 , lambda : request )
    II1 . addCallback ( self . _delayedRender )
    return
    if 17 - 17: i1 . i1i1i1111I - Oo * Oo
  O0ooOoO0o0 . tryResendCount = 0
  if 41 - 41: OooOoo + OooOoo - OooOoo
  if 9 - 9: Iii1i % I1Ii1I1 % IiIIii11Ii - I1I * OooOoo
  if O0ooOoO0o0 . comm . runStatus == 0 :
   if 53 - 53: iI1iII1I1I1i * i1i1i1111I / OooOoo . i1I . ooo000
   ooO0O0OO = None
   if O0ooOoO0o0 . method == 'GetRecordBuffer' :
    ooO0O0OO = self . getSwipeBuffer ( O0ooOoO0o0 )
    pass
   elif O0ooOoO0o0 . method == 'GetQRCode' :
    O0ooOoO0o0 . wgpacketList4MonitorQR . append ( O0ooOoO0o0 . comm . recv )
    if 10 > len ( O0ooOoO0o0 . wgpacketList4MonitorQR ) :
     OoOOOOO = O0ooOoO0o0 . comm . getNewXid ( )
     o0oOoOoO = b'172000009DC99A3B'
     O0ooOoO0o0 . conSN = 999999902
     ooO0O0OO = WGCommand . cmdgetComm64X37 ( O0ooOoO0o0 . conSN , o0oOoOoO , OoOOOOO )
   elif O0ooOoO0o0 . method in [ 'UploadAllPrivileges' , 'UploadAllPrivilegesByZip' , 'AddEditPrivilege' ,
 'DeletePrivilege' ] :
    if O0ooOoO0o0 . indexOfPrivilege < O0ooOoO0o0 . cardCount :
     ooO0O0OO = self . getPrivilegeCommand ( O0ooOoO0o0 )
    else :
     if O0ooOoO0o0 . totalPrivilege2024err512 > 0 and (
 O0ooOoO0o0 . totalPrivilege2024err512 - 1 ) == O0ooOoO0o0 . totalPrivilege :
      if 45 - 45: OooOoo + ooOOO / i1i1i1111I * i1
      if O0ooOoO0o0 . indexOfPrivilege + O0ooOoO0o0 . sentPrivilegeIndex > O0ooOoO0o0 . totalPrivilege :
       O0ooOoO0o0 . cardCount = O0ooOoO0o0 . cardCount + 1
       O0ooOoO0o0 . indexOfPrivilege = O0ooOoO0o0 . totalPrivilege
       O0ooOoO0o0 . totalPrivilege = O0ooOoO0o0 . totalPrivilege + 1
       if 71 - 71: IiI11Ii111 % Iii1i + oOo0O00 * I11iiIi11i1I / IiI11Ii111
       if 66 - 66: ooo000 * oOo0O00
       OoOOOOO = O0ooOoO0o0 . comm . getNewXid ( )
       ooO0O0OO = WGCommand . cmduploadPrivieges0x50ByCloudServer ( O0ooOoO0o0 . conSN ,
 O0ooOoO0o0 . privilegesAll ,
 O0ooOoO0o0 . cardCount ,
 O0ooOoO0o0 . indexOfPrivilege ,
 OoOOOOO )
       O0ooOoO0o0 . indexOfPrivilege = O0ooOoO0o0 . indexOfPrivilege + 1
     elif O0ooOoO0o0 . totalPrivilege2024err512 > 0 and (
 O0ooOoO0o0 . totalPrivilege2024err512 + 1 ) == O0ooOoO0o0 . totalPrivilege :
      if 83 - 83: i1
      if O0ooOoO0o0 . indexOfPrivilege + O0ooOoO0o0 . sentPrivilegeIndex > O0ooOoO0o0 . totalPrivilege :
       O0ooOoO0o0 . indexOfPrivilege = O0ooOoO0o0 . cardCount - 1
       if 64 - 64: i1 . IiI11Ii111 - I11iiIi11i1I . Iii1i
       OoOOOOO = O0ooOoO0o0 . comm . getNewXid ( )
       if 47 - 47: ooo000 / Ooo0Ooo % IiIIii11Ii
       if 70 - 70: IIiIIiIi11I1 / Iii1i . i1i1i1111I % ooOOO . Ii / Ii
       if 51 - 51: I11iiIi11i1I + Ooo0Ooo - ooo000 * oOO . oOO
       if 79 - 79: i1i1i1111I + oOo0O00
       if 11 - 11: OooOoo / i1iiIII111 % i1I - i1i1i1111I * oOo0O00
       ooO0O0OO = WGCommand . cmdDeletePriviegeByCloudServer ( O0ooOoO0o0 . conSN ,
 O0ooOoO0o0 . privilegesAll ,
 O0ooOoO0o0 . cardCount ,
 O0ooOoO0o0 . indexOfPrivilege ,
 OoOOOOO )
       if 90 - 90: i1 * i1 . Ooo0Ooo . Oo
       O0ooOoO0o0 . cardCount = O0ooOoO0o0 . cardCount - 1
       O0ooOoO0o0 . indexOfPrivilege = O0ooOoO0o0 . totalPrivilege - 1
       O0ooOoO0o0 . totalPrivilege = O0ooOoO0o0 . totalPrivilege - 1
   elif O0ooOoO0o0 . method == 'UploadAllTimeProfiles' :
    ooO0O0OO = getcontrolsegCommand ( O0ooOoO0o0 )
   elif O0ooOoO0o0 . method == 'UploadHolidayControl' :
    ooO0O0OO = self . getHolidayConfigCommand ( O0ooOoO0o0 )
   elif O0ooOoO0o0 . method == 'DownloadSwipe' :
    self . nxp4GDelay ( )
    if O0ooOoO0o0 . getAllSwipeStep == 901 :
     if 59 - 59: Ii % I1Ii1I1 + Iii1i . OooOoo * Iii1i
     OoOOOOO = O0ooOoO0o0 . comm . getNewXid ( )
     ooO0O0OO = WGCommand . cmdgetrecordParam1024ByCloudServer ( O0ooOoO0o0 . conSN ,
 O0ooOoO0o0 . receviedSwipeIndex + 1 ,
 OoOOOOO )
     O0ooOoO0o0 . getAllSwipeStep = 1
    elif O0ooOoO0o0 . getAllSwipeStep == 1 :
     if 21 - 21: I11iiIi11i1I + ooOOO % IiIIii11Ii / OooOoo
     O00oO00oO0O = O0ooOoO0o0 . comm . recv
     if 96 - 96: Oo * i1iiIII111 . Ooo0Ooo
     if 35 - 35: ooOOO . i1I * i1i1i1111I * iI1iII1I1I1i - I11iiIi11i1I
     o0oOoOo00 = WGTools . getLongByByte ( O00oO00oO0O , 8 , 4 )
     Oo0o0OOOOo0 = WGTools . getLongByByte ( O00oO00oO0O , 64 + 8 , 4 )
     II1Iiii1 = WGTools . getLongByByte ( O00oO00oO0O , 64 + 64 + 8 , 4 )
     II1iII1Ii1 = WGTools . getLongByByte ( O00oO00oO0O , 64 + 64 + 64 + 8 , 4 )
     i1iiiiiIIIiii = WGTools . getLongByByte ( O00oO00oO0O , 64 + 64 + 64 + 8 + 4 , 1 )
     if 71 - 71: Ooo0Ooo * i1iiIII111 / Ooo0Ooo / i1iiIII111 * i1i1i1111I + i1I
     if 48 - 48: I11iiIi11i1I
     if ( ( II1iII1Ii1 > 0 ) and 0 < i1iiiiiIIIiii < 0xff
 and O0ooOoO0o0 . receviedSwipeIndex > 0 ) :
      O0ooOoO0o0 . recordIndexGot4GetSwipe = II1iII1Ii1
      pass
     elif O0ooOoO0o0 . getRecordGotLastIndex == II1Iiii1 :
      O0ooOoO0o0 . recordIndexGot4GetSwipe = II1Iiii1 + 1
     elif ( o0oOoOo00 >= Oo0o0OOOOo0 ) and ( o0oOoOo00 <= II1Iiii1 ) :
      O0ooOoO0o0 . recordIndexGot4GetSwipe = o0oOoOo00 + 1
      pass
     else :
      O0ooOoO0o0 . recordIndexGot4GetSwipe = Oo0o0OOOOo0
     O0ooOoO0o0 . recordlastSwipeIndex = II1Iiii1
     O0ooOoO0o0 . recordfirstSwipeIndex = Oo0o0OOOOo0
     if 87 - 87: I1Ii1I1
     if 29 - 29: ooo000 . iI1iII1I1I1i . oOo0O00 + i1i1i1111I + oOO
     if 59 - 59: IiIIii11Ii
     if 26 - 26: oOo0O00 % IiI11Ii111 * i1
     if 60 - 60: IIiIIiIi11I1 % oOO / i1
     if 20 - 20: Ooo0Ooo
     if 4 - 4: IiIIii11Ii % Iii1i
     if 43 - 43: ooo000
     if 95 - 95: Oo + I11iiIi11i1I / Ooo0Ooo / Ii - ooOOO / i1i1i1111I
     if O0ooOoO0o0 . getRecordTimeControl > 0 :
      ooO0O0OO = self . dealGettingSwipeWithTimeControl ( O0ooOoO0o0 )
     else :
      O0ooOoO0o0 . getAllSwipeStep = 2
      OoOOOOO = O0ooOoO0o0 . comm . getNewXid ( )
      ooO0O0OO = WGCommand . cmdgetrecord1024_Card8ByCloudServer ( O0ooOoO0o0 . conSN ,
 O0ooOoO0o0 . recordIndexGot4GetSwipe ,
 OoOOOOO )
    elif O0ooOoO0o0 . getAllSwipeStep == 2 :
     ooO0O0OO = self . dealGettingSwipe ( O0ooOoO0o0 )
    elif O0ooOoO0o0 . getAllSwipeStep in [ 3 , 4 ] :
     ooO0O0OO = self . dealGettingSwipeWithTimeControl ( O0ooOoO0o0 )
   elif ( O0ooOoO0o0 . method == 'GetPrivilege' ) :
    self . nxp4GDelay ( )
    if ( O0ooOoO0o0 . getAllSwipeStep == 1 ) :
     if 6 - 6: Ooo0Ooo % IiIIii11Ii
     O00oO00oO0O = O0ooOoO0o0 . comm . recv
     oo0o0Oo00oO = struct . unpack_from ( "I" , O00oO00oO0O , 8 ) [ 0 ]
     if oo0o0Oo00oO > 0 :
      if 85 - 85: oOo0O00 / ooOOO
      O0OOOOoooo0oo = 0
      iIIIi1IiI = 0
      Oooo0O = oo0o0Oo00oO
      iii1iII = 0
      IiiII1 = 0
      if 96 - 96: Oo / Oo - Oo / Ii . i1
      O0ooOoO0o0 . getAllSwipeStep = 2
      OoOOOOO = O0ooOoO0o0 . comm . getNewXid ( )
      O0ooOoO0o0 . PrivilegeNum = oo0o0Oo00oO
      O0ooOoO0o0 . recordIndexGot4GetSwipe = 1
      ooO0O0OO = WGCommand . cmdgetPriviegeInfoByIndex1024ByCloudServer ( O0ooOoO0o0 . conSN ,
 O0ooOoO0o0 . recordIndexGot4GetSwipe ,
 OoOOOOO )
    elif O0ooOoO0o0 . getAllSwipeStep == 2 :
     ooO0O0OO = self . dealGettingPrivileges ( O0ooOoO0o0 )
   elif O0ooOoO0o0 . method == 'GetTimeProfiles' :
    ooO0O0OO = self . dealGettingControlSegments ( O0ooOoO0o0 )
    if 17 - 17: IiIIii11Ii - i1i1i1111I
   if ooO0O0OO is not None :
    if 75 - 75: i1i1i1111I + i1i1i1111I . iI1iII1I1I1i / i1i1i1111I / i1iiIII111
    if 16 - 16: iI1iII1I1I1i
    if 7 - 7: Ooo0Ooo % ooo000
    if 64 - 64: ooo000
    if 88 - 88: IiIIii11Ii / I1Ii1I1 / ooOOO + iI1iII1I1I1i
    if 20 - 20: IiI11Ii111
    if 80 - 80: oOo0O00 / Ooo0Ooo - IIiIIiIi11I1 % i1i1i1111I . ooOOO
    if 50 - 50: I1I - I11iiIi11i1I
    if 32 - 32: Iii1i % IiIIii11Ii - oOO - IiIIii11Ii - I11iiIi11i1I % i1iiIII111
    O0ooOoO0o0 . lastCommandByte = bytes ( ooO0O0OO )
    O0ooOoO0o0 . comm . run (
 O0ooOoO0o0 . lastCommandByte )
    if 50 - 50: Iii1i / IiI11Ii111 + i1
    if 4 - 4: IIiIIiIi11I1 . IiIIii11Ii % i1I
    if 30 - 30: i1 . i1
    O0ooOoO0o0 . tryMaxTimesCount = wgGlobal . commTimeout10ms
    II1 = deferLater ( reactor , 0.01 , lambda : request )
    II1 . addCallback ( self . _delayedRender )
    return
  if O0ooOoO0o0 . method == 'GetRecordBuffer' :
   IIIII1I11I = ( { "success" : False , "msg" : "No new swipes" , "code" : 0 } )
   OOo0OOO = self . getNewSwipes ( O0ooOoO0o0 )
   if len ( OOo0OOO ) > 0 :
    IIIII1I11I = ( { "success" : True , "msg" : "controller instructions execute successfully ok" , "code" : 1 , "SwipeCount" : len ( OOo0OOO ) ,
 "NewSwipeInformation" : OOo0OOO } )
    if 5 - 5: ooo000 + OooOoo
  elif O0ooOoO0o0 . method == 'GetQRCode' :
   IIIII1I11I = ( { "success" : False , "msg" : "No QR Code" , "code" : 0 } )
   OOo0OOO = [ ]
   for ii1ii in O0ooOoO0o0 . wgpacketList4MonitorQR :
    I1IIiIi1iiI1i = WGControllerinfo ( ii1ii , ( "0.0.0.0" , 0 ) )
    if 80 - 80: ooo000 * ooo000 . i1 + IIiIIiIi11I1 . ooOOO
    if ( I1IIiIi1iiI1i . recordIndex >= 1 ) :
     if 48 - 48: i1iiIII111
     OO00oo = str ( binascii . hexlify ( O0ooOoO0o0 . comm . recv [ 64 : 64 + I1IIiIi1iiI1i . recordIndex ] ) ,
 encoding = 'UTF-8' )
     IIII1I11iiIiI = ""
     try :
      IIII1I11iiIiI = str ( ii1ii [ 64 : 64 + I1IIiIi1iiI1i . recordIndex ] , encoding = "utf-8" )
     except Exception as i1Ii :
      pass
      pass
     O0i11Ii1 = ( {
 "ControllerSN" : I1IIiIi1iiI1i . controllerSN ,
 'PrimitHexData' : OO00oo ,
 'ConvertedToString' : IIII1I11iiIiI ,
 'Time' : I1IIiIi1iiI1i . timeOfCon . strftime ( "%Y-%m-%d %H:%M:%S" ) ,
 'DoorNO' : I1IIiIi1iiI1i . recordDoorNO ,
 'InExit' : 'In' if ii1ii [ 15 ] == 1 else 'Exit' ,
     'Sid' : I1IIiIi1iiI1i . sid
 } )
     OOo0OOO . append ( O0i11Ii1 )
   if len ( OOo0OOO ) > 0 :
    IIIII1I11I = ( { "success" : True , "msg" : "controller instructions execute successfully ok" , "code" : 1 ,
 "QRCodeInformation" : OOo0OOO } )
    if 73 - 73: I1Ii1I1
  elif ( O0ooOoO0o0 . method in [ 'Primit64ByteCommand' , 'QueryControllerStatus' , 'DownloadSwipe' , 'GetPrivilegeTotal' , "QueryPrivilege" ,
 'GetPrivilege' ,
 'GetTimeProfiles' , 'GetDoorControlParameter' ,
  # Ii / i1
  "GetPrivilegeWithSelectedID" ] ) :
   if O0ooOoO0o0 . comm . runStatus == 0 :
    IIIII1I11I = (
 { "success" : True , "msg" : "controller instructions execute successfully ok" , "code" : 1 , "ControllerSN" : O0ooOoO0o0 . conSN ,
 "ReturnPacket" : str ( binascii . hexlify ( O0ooOoO0o0 . comm . recv ) , encoding = 'UTF-8' ) } )
    if O0ooOoO0o0 . method == 'QueryControllerStatus' :
     I1IIiIi1iiI1i = WGControllerinfo ( O0ooOoO0o0 . comm . recv , ( "0.0.0.0" , 0 ) )
     II = int ( O0ooOoO0o0 . conSN / 100000000 )
     if 91 - 91: IiIIii11Ii + iI1iII1I1I1i
     if 65 - 65: Oo * Iii1i * IiIIii11Ii / IIiIIiIi11I1
     if 77 - 77: IIiIIiIi11I1 / oOO % IiIIii11Ii + I1Ii1I1
     ooOoo0 = 0
     if 100 - 100: i1 / I1I
     if 35 - 35: I11iiIi11i1I - Iii1i . OooOoo - I1Ii1I1 * Iii1i % i1
     if 33 - 33: ooOOO + ooo000 - iI1iII1I1I1i + I1I + iI1iII1I1I1i
     if 39 - 39: IiI11Ii111 % i1I - Iii1i . IiIIii11Ii % IiI11Ii111 % IiI11Ii111
     if ( O0ooOoO0o0 . comm . recv [ 50 ] & 0x80 ) > 0 :
      ooOoo0 = 1
     if ooOoo0 == 1 :
      if II == 1 :
       OoOoOO0OOO00 = ( {
 'Time' : I1IIiIi1iiI1i . timeOfCon . strftime ( "%Y-%m-%d %H:%M:%S" ) ,
       'Door1#' : 'Closed' if O0ooOoO0o0 . comm . recv [ 28 ] == 0 else 'Open' ,

       'ExternOutput1' : 'NormalClosed' if ( O0ooOoO0o0 . comm . recv [ 54 ] & 0x1 ) == 0 else 'NormalOpen' ,
 'ExternOutput2' : 'NormalClosed' if ( O0ooOoO0o0 . comm . recv [ 54 ] & 0x2 ) == 0 else 'NormalOpen' ,
 'ExternOutput3' : 'NormalClosed' if ( O0ooOoO0o0 . comm . recv [ 54 ] & 0x4 ) == 0 else 'NormalOpen' ,
 'ExternOutput4' : 'NormalClosed' if ( O0ooOoO0o0 . comm . recv [ 54 ] & 0x8 ) == 0 else 'NormalOpen' ,
 'ExternInput1' : 'Connected' if ( O0ooOoO0o0 . comm . recv [ 54 ] & 0x10 ) != 0 else 'Unconnected' ,
 'ExternInput2' : 'Connected' if ( O0ooOoO0o0 . comm . recv [ 54 ] & 0x20 ) != 0 else 'Unconnected' ,
 'ExternInput3' : 'Connected' if ( O0ooOoO0o0 . comm . recv [ 54 ] & 0x40 ) != 0 else 'Unconnected' ,
 'ExternInput4' : 'Connected' if ( O0ooOoO0o0 . comm . recv [ 54 ] & 0x80 ) == 0 else 'Unconnected' ,
 'Fire' : 'Deactive' if ( O0ooOoO0o0 . comm . recv [ 50 ] & 0x2 ) == 0 else 'Active' ,
 'LastSixRecords' : I1IIiIi1iiI1i . get5SwipeJSON ( 0 )
       } )
      elif II == 2 :
       OoOoOO0OOO00 = ( {
 'Time' : I1IIiIi1iiI1i . timeOfCon . strftime ( "%Y-%m-%d %H:%M:%S" ) ,
       'Door1#' : 'Closed' if O0ooOoO0o0 . comm . recv [ 28 ] == 0 else 'Open' ,
 'Door2#' : 'Closed' if O0ooOoO0o0 . comm . recv [ 29 ] == 0 else 'Open' ,
 'ExternOutput1' : 'NormalClosed' if ( O0ooOoO0o0 . comm . recv [ 54 ] & 0x1 ) == 0 else 'NormalOpen' ,
 'ExternOutput2' : 'NormalClosed' if ( O0ooOoO0o0 . comm . recv [ 54 ] & 0x2 ) == 0 else 'NormalOpen' ,
 'ExternOutput3' : 'NormalClosed' if ( O0ooOoO0o0 . comm . recv [ 54 ] & 0x4 ) == 0 else 'NormalOpen' ,
 'ExternOutput4' : 'NormalClosed' if ( O0ooOoO0o0 . comm . recv [ 54 ] & 0x8 ) == 0 else 'NormalOpen' ,
 'ExternInput1' : 'Connected' if ( O0ooOoO0o0 . comm . recv [ 54 ] & 0x10 ) != 0 else 'Unconnected' ,
 'ExternInput2' : 'Connected' if ( O0ooOoO0o0 . comm . recv [ 54 ] & 0x20 ) != 0 else 'Unconnected' ,
 'ExternInput3' : 'Connected' if ( O0ooOoO0o0 . comm . recv [ 54 ] & 0x40 ) != 0 else 'Unconnected' ,
 'ExternInput4' : 'Connected' if ( O0ooOoO0o0 . comm . recv [ 54 ] & 0x80 ) == 0 else 'Unconnected' ,
 'Fire' : 'Deactive' if ( O0ooOoO0o0 . comm . recv [ 50 ] & 0x2 ) == 0 else 'Active' ,
 'LastSixRecords' : I1IIiIi1iiI1i . get5SwipeJSON ( 0 )
       } )
      else :
       OoOoOO0OOO00 = ( {
 'Time' : I1IIiIi1iiI1i . timeOfCon . strftime ( "%Y-%m-%d %H:%M:%S" ) ,
       'Door1#' : 'Closed' if O0ooOoO0o0 . comm . recv [ 28 ] == 0 else 'Open' ,
 'Door2#' : 'Closed' if O0ooOoO0o0 . comm . recv [ 29 ] == 0 else 'Open' ,
 'Door3#' : 'Closed' if O0ooOoO0o0 . comm . recv [ 30 ] == 0 else 'Open' ,
 'Door4#' : 'Closed' if O0ooOoO0o0 . comm . recv [ 31 ] == 0 else 'Open' ,
 'ExternOutput1' : 'NormalClosed' if ( O0ooOoO0o0 . comm . recv [ 54 ] & 0x1 ) == 0 else 'NormalOpen' ,
 'ExternOutput2' : 'NormalClosed' if ( O0ooOoO0o0 . comm . recv [ 54 ] & 0x2 ) == 0 else 'NormalOpen' ,
 'ExternOutput3' : 'NormalClosed' if ( O0ooOoO0o0 . comm . recv [ 54 ] & 0x4 ) == 0 else 'NormalOpen' ,
 'ExternOutput4' : 'NormalClosed' if ( O0ooOoO0o0 . comm . recv [ 54 ] & 0x8 ) == 0 else 'NormalOpen' ,
 'ExternInput1' : 'Connected' if ( O0ooOoO0o0 . comm . recv [ 54 ] & 0x10 ) != 0 else 'Unconnected' ,
 'ExternInput2' : 'Connected' if ( O0ooOoO0o0 . comm . recv [ 54 ] & 0x20 ) != 0 else 'Unconnected' ,
 'ExternInput3' : 'Connected' if ( O0ooOoO0o0 . comm . recv [ 54 ] & 0x40 ) != 0 else 'Unconnected' ,
 'ExternInput4' : 'Connected' if ( O0ooOoO0o0 . comm . recv [ 54 ] & 0x80 ) == 0 else 'Unconnected' ,
 'Fire' : 'Deactive' if ( O0ooOoO0o0 . comm . recv [ 50 ] & 0x2 ) == 0 else 'Active' ,
 'LastSixRecords' : I1IIiIi1iiI1i . get5SwipeJSON ( 0 )
       } )
     else :
      if II == 1 :
       OoOoOO0OOO00 = ( {
 'Time' : I1IIiIi1iiI1i . timeOfCon . strftime ( "%Y-%m-%d %H:%M:%S" ) ,
       'Door1#' : 'Closed' if O0ooOoO0o0 . comm . recv [ 28 ] == 0 else 'Open' ,
 'LastSixRecords' : I1IIiIi1iiI1i . get5SwipeJSON ( 0 )
       } )
      elif II == 2 :
       OoOoOO0OOO00 = ( {
 'Time' : I1IIiIi1iiI1i . timeOfCon . strftime ( "%Y-%m-%d %H:%M:%S" ) ,
       'Door1#' : 'Closed' if O0ooOoO0o0 . comm . recv [ 28 ] == 0 else 'Open' ,
 'Door2#' : 'Closed' if O0ooOoO0o0 . comm . recv [ 29 ] == 0 else 'Open' ,
 'LastSixRecords' : I1IIiIi1iiI1i . get5SwipeJSON ( 0 )
       } )
      else :
       OoOoOO0OOO00 = ( {
 'Time' : I1IIiIi1iiI1i . timeOfCon . strftime ( "%Y-%m-%d %H:%M:%S" ) ,
       'Door1#' : 'Closed' if O0ooOoO0o0 . comm . recv [ 28 ] == 0 else 'Open' ,
 'Door2#' : 'Closed' if O0ooOoO0o0 . comm . recv [ 29 ] == 0 else 'Open' ,
 'Door3#' : 'Closed' if O0ooOoO0o0 . comm . recv [ 30 ] == 0 else 'Open' ,
 'Door4#' : 'Closed' if O0ooOoO0o0 . comm . recv [ 31 ] == 0 else 'Open' ,
 'LastSixRecords' : I1IIiIi1iiI1i . get5SwipeJSON ( 0 )
       } )
       if 84 - 84: OooOoo / i1 % Ii
     IIIII1I11I = (
 { "success" : True , "msg" : "controller instructions execute successfully ok" , "code" : 1 , "ControllerSN" : O0ooOoO0o0 . conSN ,
 "ControllerInformation" : ( OoOoOO0OOO00 ) } )
    elif ( O0ooOoO0o0 . method == 'DownloadSwipe' ) :
     if ( O0ooOoO0o0 . recordCount > 0 ) :
      IIIII1I11I = (
 { "success" : True , "msg" : "controller instructions execute successfully ok" , "code" : 1 ,
 "ControllerSN" : O0ooOoO0o0 . conSN ,
 "GetSwipeNumber" : O0ooOoO0o0 . recordCount ,
 "LastSwipeIndex" : O0ooOoO0o0 . recordIndexGot4GetSwipe ,
 "RecordInformation" : O0ooOoO0o0 . recordList } )
     else :
      IIIII1I11I = (
 { "success" : True , "msg" : "controller instructions execute successfully ok" , "code" : 1 ,
 "ControllerSN" : O0ooOoO0o0 . conSN ,
 "GetSwipeNumber" : O0ooOoO0o0 . recordCount } )
    elif O0ooOoO0o0 . method == 'GetPrivilege' :
     if O0ooOoO0o0 . recordCount > 0 :
      IIIII1I11I = (
 { "success" : True , "msg" : "controller instructions execute successfully ok" , "code" : 1 ,
 "ControllerSN" : O0ooOoO0o0 . conSN ,
 "GotPrivilegeNumber" : O0ooOoO0o0 . recordCount ,
 "LastPrivilegeIndex" : O0ooOoO0o0 . recordIndexGot4GetSwipe ,
 "RecordInformation" : O0ooOoO0o0 . recordList } )
     else :
      IIIII1I11I = (
 { "success" : True , "msg" : "controller instructions execute successfully ok" , "code" : 1 ,
 "ControllerSN" : O0ooOoO0o0 . conSN ,
 "GotPrivilegeNumber" : O0ooOoO0o0 . recordCount } )
    elif O0ooOoO0o0 . method == 'GetTimeProfiles' :
     if O0ooOoO0o0 . recordCount > 0 :
      IIIII1I11I = (
 { "success" : True , "msg" : "controller instructions execute successfully ok" , "code" : 1 ,
 "ControllerSN" : O0ooOoO0o0 . conSN ,
 "GotTimeProfileNumber" : O0ooOoO0o0 . recordCount ,
 "RecordInformation" : O0ooOoO0o0 . recordList } )
     else :
      IIIII1I11I = (
 { "success" : True , "msg" : "controller instructions execute successfully ok" , "code" : 1 ,
 "ControllerSN" : O0ooOoO0o0 . conSN ,
 "GotTimeProfileNumber" : O0ooOoO0o0 . recordCount } )
    elif O0ooOoO0o0 . method == 'GetPrivilegeTotal' :
     IIIII1I11I = (
 { "success" : True , "msg" : "controller instructions execute successfully ok" , "code" : 1 , "ControllerSN" : O0ooOoO0o0 . conSN ,
 "PrivilegeTotal" : struct . unpack_from ( "I" , O0ooOoO0o0 . comm . recv , 8 ) [ 0 ] } )
     Oo0o0OOOOOO0 = struct . unpack_from ( "I" , O0ooOoO0o0 . comm . recv , 16 ) [ 0 ]
     if Oo0o0OOOOOO0 > 0 :
      IIIII1I11I = (
 { "success" : True , "msg" : "controller instructions execute successfully ok" , "code" : 1 ,
 "ControllerSN" : O0ooOoO0o0 . conSN ,
 "PrivilegeTotal" : struct . unpack_from ( "I" , O0ooOoO0o0 . comm . recv , 8 ) [ 0 ] ,
 "DeletedPrivileteTotal" : Oo0o0OOOOOO0 } )
      if 5 - 5: i1I * i1iiIII111 / i1 * oOO * IIiIIiIi11I1
    elif O0ooOoO0o0 . method == 'GetDoorControlParameter' :
     O00o = ( 'NormalOpen' , 'NormalClosed' , 'OnLine' )
     oo0O00o0O = [ "OnLine" , "OnLine" , "OnLine" , "OnLine" ]
     ii1IIII = "OnLine"
     if 34 - 34: iI1iII1I1I1i + IIiIIiIi11I1 . i1I . IiI11Ii111 % i1i1i1111I
     if 61 - 61: Oo % ooo000
     if 68 - 68: Ii - OooOoo / I1I
     if 44 - 44: iI1iII1I1I1i % i1iiIII111 / I1Ii1I1 * i1i1i1111I
     if 63 - 63: I1Ii1I1 * Ii + Iii1i
     for oOOOo0ooOOOO in range ( 4 ) :
      if O0ooOoO0o0 . comm . recv [ 64 * oOOOo0ooOOOO + 9 ] in ( 1 , 2 , 3 ) :
       oo0O00o0O [ oOOOo0ooOOOO ] = O00o [ O0ooOoO0o0 . comm . recv [ 64 * oOOOo0ooOOOO + 9 ] - 1 ]
     if O0ooOoO0o0 . conSN > 400000000 :
      IIIII1I11I = (
 { "success" : True , "msg" : "controller instructions execute successfully ok" , "code" : 1 ,
 "ControllerSN" : O0ooOoO0o0 . conSN ,
 "1#DoorControlMode" : oo0O00o0O [ 0 ] ,
 "1#DoorOpenDelay(seconds)" : O0ooOoO0o0 . comm . recv [ 64 * 0 + 10 ] ,
 "2#DoorControlMode" : oo0O00o0O [ 1 ] ,
 "2#DoorOpenDelay(seconds)" : O0ooOoO0o0 . comm . recv [ 64 * 1 + 10 ] ,
 "3#DoorControlMode" : oo0O00o0O [ 2 ] ,
 "3#DoorOpenDelay(seconds)" : O0ooOoO0o0 . comm . recv [ 64 * 2 + 10 ] ,
 "4#DoorControlMode" : oo0O00o0O [ 3 ] ,
 "4#DoorOpenDelay(seconds)" : O0ooOoO0o0 . comm . recv [ 64 * 3 + 10 ]
 } )
     elif O0ooOoO0o0 . conSN > 200000000 :
      IIIII1I11I = (
 { "success" : True , "msg" : "controller instructions execute successfully ok" , "code" : 1 ,
 "ControllerSN" : O0ooOoO0o0 . conSN ,
 "1#DoorControlMode" : oo0O00o0O [ 0 ] ,
 "1#DoorOpenDelay(seconds)" : O0ooOoO0o0 . comm . recv [ 64 * 0 + 10 ] ,
 "2#DoorControlMode" : oo0O00o0O [ 1 ] ,
 "2#DoorOpenDelay(seconds)" : O0ooOoO0o0 . comm . recv [ 64 * 1 + 10 ]
 } )
     else :
      IIIII1I11I = (
 { "success" : True , "msg" : "controller instructions execute successfully ok" , "code" : 1 ,
 "ControllerSN" : O0ooOoO0o0 . conSN ,
 "1#DoorControlMode" : oo0O00o0O [ 0 ] ,
 "1#DoorOpenDelay(seconds)" : O0ooOoO0o0 . comm . recv [ 64 * 0 + 10 ]
 } )
      if 58 - 58: I1Ii1I1 / I1Ii1I1 % IIiIIiIi11I1
    elif O0ooOoO0o0 . method == 'QueryPrivilege' :
     iI1IIIIIii1 = struct . unpack_from ( "I" , O0ooOoO0o0 . comm . recv , 8 ) [ 0 ]
     if iI1IIIIIii1 == 0 :
      IIIII1I11I = ( { "success" : False , "msg" : "Controller run commmand failed" , "code" : 0 , "Reason" : "This card is not authorized" ,
 "ControllerSN" : O0ooOoO0o0 . conSN } )
     else :
      IIIII1I11I = (
 { "success" : True , "msg" : "controller instructions execute successfully ok" , "code" : 1 ,
 "ControllerSN" : O0ooOoO0o0 . conSN ,
 "Privilege" : ( self . getPrivilegInfo ( O0ooOoO0o0 ) ) } )
      if 26 - 26: Iii1i + I11iiIi11i1I + Iii1i / Iii1i * i1 * i1
    elif O0ooOoO0o0 . method == 'GetPrivilegeWithSelectedID' :
     iI1IIIIIii1 = struct . unpack_from ( "I" , O0ooOoO0o0 . comm . recv , 8 ) [ 0 ]
     if iI1IIIIIii1 == 0 :
      IIIII1I11I = (
 { "success" : False , "msg" : "Controller run commmand failed" , "code" : 0 ,
 "Reason" : "No Privile(Getting Finished)" ,
 "ControllerSN" : O0ooOoO0o0 . conSN } )
     elif iI1IIIIIii1 == 0xffffffff :
      IIIII1I11I = ( { "success" : False , "msg" : "Controller run commmand failed" , "code" : 0 , "Reason" : "the privilege is deleted" ,
 "ControllerSN" : O0ooOoO0o0 . conSN } )
     else :
      IIIII1I11I = (
 { "success" : True , "msg" : "controller instructions execute successfully ok" , "code" : 1 ,
 "ControllerSN" : O0ooOoO0o0 . conSN ,
 "Privilege" : ( self . getPrivilegInfo ( O0ooOoO0o0 ) ) } )
   elif O0ooOoO0o0 . comm . runStatus == 1 :
    IIIII1I11I = ( { "success" : False , "msg" : "Controller run commmand failed" , "code" : 0 , "ControllerSN" : O0ooOoO0o0 . conSN ,
 "ReturnPacket" : str ( binascii . hexlify ( O0ooOoO0o0 . comm . recv ) , encoding = 'UTF-8' ) } )
   else :
    IIIII1I11I = ( { "success" : False , "msg" : "Controller Communicate Failed" , "code" : 0 , "ControllerSN" : O0ooOoO0o0 . conSN } )
    if 89 - 89: OooOoo + ooo000 . I11iiIi11i1I
  elif O0ooOoO0o0 . method in [ 'UploadAllPrivileges' , 'UploadAllPrivilegesByZip' ] :
   if 76 - 76: i1i1i1111I / oOo0O00 . oOo0O00
   if O0ooOoO0o0 . comm . runStatus == 0 :
    IIIII1I11I = (
 { "success" : True , "msg" : "controller instructions execute successfully ok" , "code" : 1 , "ControllerSN" : O0ooOoO0o0 . conSN } )
    if O0ooOoO0o0 . totalPrivilege <= ( O0ooOoO0o0 . sentPrivilegeIndex + O0ooOoO0o0 . cardCount ) :
     IIIII1I11I = (
 { "success" : True , "msg" : "controller instructions execute successfully ok" , "code" : 1 , "UploadStep" : "Upload Privileges Completely" ,
 "UploadedPrivilegeNumber" : ( O0ooOoO0o0 . sentPrivilegeIndex + O0ooOoO0o0 . cardCount ) ,
 "ControllerSN" : O0ooOoO0o0 . conSN } )
    else :
     IIIII1I11I = (
 { "success" : True , "msg" : "controller instructions execute successfully ok" , "code" : 1 ,
 "UploadStep" : "请继续上传剩下的权限..." ,
 "UploadedPrivilegeNumber" : ( O0ooOoO0o0 . sentPrivilegeIndex + O0ooOoO0o0 . cardCount ) ,
 "ControllerSN" : O0ooOoO0o0 . conSN } )
   elif O0ooOoO0o0 . comm . runStatus == 1 :
    IIIII1I11I = ( { "success" : False , "msg" : "Controller run commmand failed" , "code" : 0 ,
 "Reason" : "Privileges are uploaded in the order of card number asc, and the total number of privileges and the number of transmitted privileges are specified" ,
 "ControllerSN" : O0ooOoO0o0 . conSN } )
   else :
    IIIII1I11I = ( { "success" : False , "msg" : "Controller Communicate Failed" , "code" : 0 , "ControllerSN" : O0ooOoO0o0 . conSN } )
    if 59 - 59: IiI11Ii111 % i1iiIII111 % OooOoo - IIiIIiIi11I1 + I1I + I1Ii1I1
  elif O0ooOoO0o0 . method in [ 'UploadAllTimeProfiles' , 'UploadHolidayControl' ] :
   if 52 - 52: i1
   if O0ooOoO0o0 . comm . runStatus == 0 :
    IIIII1I11I = (
 { "success" : True , "msg" : "controller instructions execute successfully ok" , "code" : 1 , "ControllerSN" : O0ooOoO0o0 . conSN } )
   elif O0ooOoO0o0 . comm . runStatus == 1 :
    IIIII1I11I = ( { "success" : False , "msg" : "Controller run commmand failed" , "code" : 0 , "Reason" : "Configration incorrect" ,
 "ControllerSN" : O0ooOoO0o0 . conSN } )
   else :
    IIIII1I11I = ( { "success" : False , "msg" : "Controller Communicate Failed" , "code" : 0 , "ControllerSN" : O0ooOoO0o0 . conSN } )
    if 29 - 29: I1I / Iii1i * I11iiIi11i1I % Oo / Ii + ooo000
  elif O0ooOoO0o0 . method == 'ExtendedFunctions' :
   if 82 - 82: IiI11Ii111 % IiI11Ii111 . Ii
   if O0ooOoO0o0 . comm . runStatus == 0 :
    IIIII1I11I = (
 { "success" : True , "msg" : "controller instructions execute successfully ok" , "code" : 1 , "ControllerSN" : O0ooOoO0o0 . conSN } )
    if O0ooOoO0o0 . comm . recv [ 8 ] == 1 :
     pass
    else :
     IIIII1I11I = (
 { "success" : False , "msg" : "Controller run commmand failed" , "code" : 0 ,
 "ControllerSN" : O0ooOoO0o0 . conSN } )
   elif O0ooOoO0o0 . comm . runStatus == 1 :
    IIIII1I11I = (
 { "success" : False , "msg" : "Controller run commmand failed" , "code" : 0 , "ControllerSN" : O0ooOoO0o0 . conSN } )
   else :
    IIIII1I11I = ( { "success" : False , "msg" : "Controller Communicate Failed" , "code" : 0 , "ControllerSN" : O0ooOoO0o0 . conSN } )
  elif O0ooOoO0o0 . method == 'FunctionConfig' :
   if 85 - 85: Iii1i
   if O0ooOoO0o0 . comm . runStatus == 0 :
    IIIII1I11I = (
 { "success" : True , "msg" : "controller instructions execute successfully ok" , "code" : 1 , "ControllerSN" : O0ooOoO0o0 . conSN } )
    if O0ooOoO0o0 . comm . recv [ 8 ] == 1 :
     pass
    else :
     IIIII1I11I = (
 { "success" : False , "msg" : "Controller run commmand failed" , "code" : 0 ,
 "ControllerSN" : O0ooOoO0o0 . conSN } )
   elif O0ooOoO0o0 . comm . runStatus == 1 :
    IIIII1I11I = (
 { "success" : False , "msg" : "Controller run commmand failed" , "code" : 0 , "ControllerSN" : O0ooOoO0o0 . conSN } )
   else :
    IIIII1I11I = ( { "success" : False , "msg" : "Controller Communicate Failed" , "code" : 0 , "ControllerSN" : O0ooOoO0o0 . conSN } )
  elif O0ooOoO0o0 . method == 'SerialPortTransparentTransmission' :
   if 7 - 7: Ooo0Ooo . ooo000 - oOO . IIiIIiIi11I1 + OooOoo * I1I
   if O0ooOoO0o0 . comm . runStatus == 0 :
    IIIII1I11I = (
 { "success" : True , "msg" : "controller instructions execute successfully ok" , "code" : 1 , "ControllerSN" : O0ooOoO0o0 . conSN } )
    if O0ooOoO0o0 . comm . recv [ 8 ] == 1 :
     pass
    else :
     IIIII1I11I = ( { "success" : False , "msg" : "Controller run commmand failed" , "Reason" : "Serial ComPort not open" , "code" : 0 ,
 "ControllerSN" : O0ooOoO0o0 . conSN } )
   elif O0ooOoO0o0 . comm . runStatus == 1 :
    if 89 - 89: Iii1i * Ooo0Ooo + Oo * I11iiIi11i1I * IiI11Ii111 + IiI11Ii111
    IIIII1I11I = ( { "success" : False , "msg" : "Controller run commmand failed" , "Reason" : "Serial ComPort not open" , "code" : 0 ,
 "ControllerSN" : O0ooOoO0o0 . conSN } )
   else :
    IIIII1I11I = ( { "success" : False , "msg" : "Controller Communicate Failed" , "code" : 0 , "ControllerSN" : O0ooOoO0o0 . conSN } )
  else :
   if 90 - 90: Oo - I11iiIi11i1I
   if O0ooOoO0o0 . comm . runStatus == 0 :
    IIIII1I11I = (
 { "success" : True , "msg" : "controller instructions execute successfully ok" , "code" : 1 , "ControllerSN" : O0ooOoO0o0 . conSN } )
   elif O0ooOoO0o0 . comm . runStatus == 1 :
    IIIII1I11I = (
 { "success" : False , "msg" : "Controller run commmand failed" , "code" : 0 , "ControllerSN" : O0ooOoO0o0 . conSN } )
   else :
    IIIII1I11I = ( { "success" : False , "msg" : "Controller Communicate Failed" , "code" : 0 , "ControllerSN" : O0ooOoO0o0 . conSN } )
  IiIi1iI1I = ( { "jsonrpc" : "2.0" , "result" : IIIII1I11I , "id" : O0ooOoO0o0 . rpcID } )
  if 38 - 38: oOO . IIiIIiIi11I1
  if 27 - 27: i1iiIII111 - Iii1i / i1i1i1111I . i1I . IIiIIiIi11I1 * OooOoo
  if O0ooOoO0o0 . paramsCmd is None :
   pass
  elif len ( O0ooOoO0o0 . paramsCmd ) > 1 :
   if O0ooOoO0o0 . comm . runStatus == 0 :
    O0ooOoO0o0 . paramsResultOK . append ( O0ooOoO0o0 . conSN )
   elif O0ooOoO0o0 . comm . runStatus == 1 :
    O0ooOoO0o0 . paramsResultFailed . append ( O0ooOoO0o0 . conSN )
   elif O0ooOoO0o0 . comm . runStatus == 2 :
    O0ooOoO0o0 . paramsResultNotConnected . append ( O0ooOoO0o0 . conSN )
    if 12 - 12: Oo . i1 + oOo0O00 - iI1iII1I1I1i + Ii
   else :
    O0ooOoO0o0 . paramsResultNotConnected . append ( O0ooOoO0o0 . conSN )
   O0ooOoO0o0 . paramsResultDetail . append ( IIIII1I11I )
   iI = len ( O0ooOoO0o0 . paramsCmd )
   if O0ooOoO0o0 . paramsIndex < iI :
    if 47 - 47: Ooo0Ooo + Oo * Ii . OooOoo . I1Ii1I1 * i1iiIII111
    ooO0O0OO = self . dealParams ( request , O0ooOoO0o0 )
    if ooO0O0OO is not None :
     if 46 - 46: ooOOO % i1i1i1111I * i1iiIII111 + I1Ii1I1
     if 15 - 15: iI1iII1I1I1i - ooo000 + IIiIIiIi11I1 * Ooo0Ooo
     O0ooOoO0o0 . lastCommandByte = bytes ( ooO0O0OO )
     O0ooOoO0o0 . comm . run ( O0ooOoO0o0 . lastCommandByte )
     if 84 - 84: OooOoo . Ii
     if 21 - 21: Ooo0Ooo
     O0ooOoO0o0 . tryMaxTimesCount = wgGlobal . commTimeout10ms
     II1 = deferLater ( reactor , 0.01 , lambda : request )
     II1 . addCallback ( self . _delayedRender )
     return
   else :
    if 76 - 76: iI1iII1I1I1i % IiI11Ii111 / IiIIii11Ii - IiI11Ii111
    if 4 - 4: OooOoo * IIiIIiIi11I1 - Ooo0Ooo . Ii - ooOOO . i1iiIII111
    if 2 - 2: I11iiIi11i1I * i1I * i1I * i1iiIII111 / I11iiIi11i1I % IiI11Ii111
    if 13 - 13: i1 * IiIIii11Ii - ooo000 * OooOoo
    if 72 - 72: Iii1i . I1Ii1I1 * IIiIIiIi11I1 % I1Ii1I1 - i1i1i1111I
    if 97 - 97: i1 + ooOOO + I11iiIi11i1I . i1
    IIIII1I11I = (
 { "success" : True , "msg" : "controller instructions execute successfully ok" , "code" : 1 ,
 "detail" : O0ooOoO0o0 . paramsResultDetail } )
    if iI == len ( O0ooOoO0o0 . paramsResultOK ) :
     pass
    else :
     IIIII1I11I = ( { "success" : False , "msg" : "Controller run commmand failed" , "code" : 0 ,
 "FailedControllerSN" : O0ooOoO0o0 . paramsResultFailed ,
 "NotConnectedControllerSN" : O0ooOoO0o0 . paramsResultNotConnected ,
 "detail" : O0ooOoO0o0 . paramsResultDetail } )
    IiIi1iI1I = ( { "jsonrpc" : "2.0" , "result" : IIIII1I11I , "id" : O0ooOoO0o0 . rpcID } )
    if 71 - 71: ooo000 - i1i1i1111I / iI1iII1I1I1i - iI1iII1I1I1i % IIiIIiIi11I1 . iI1iII1I1I1i
    if 41 - 41: IIiIIiIi11I1
    if 96 - 96: Oo . Ooo0Ooo - oOO . Iii1i % IiI11Ii111 . IiI11Ii111
    if 82 - 82: oOO % iI1iII1I1I1i / i1iiIII111
    if 47 - 47: i1
    if 59 - 59: IiI11Ii111 % IIiIIiIi11I1 % IiIIii11Ii
    if 92 - 92: Oo . i1 * i1iiIII111 . IiIIii11Ii
    if 82 - 82: I11iiIi11i1I % Oo + Ii
    if 22 - 22: Ooo0Ooo / ooOOO . I1I % I1I
    if 16 - 16: iI1iII1I1I1i / i1iiIII111 / Ooo0Ooo . Ii
  request . responseHeaders . addRawHeader ( b"content-type" , b"application/json;charset=UTF-8" )
  request . responseHeaders . addRawHeader ( b"Access-Control-Allow-Origin" , b"*" )
  request . responseHeaders . addRawHeader ( b"Access-Control-Allow-Method" ,
 b"POST, GET, OPTIONS" )
  request . responseHeaders . addRawHeader ( b"Access-Control-Allow-Headers" , b"Content-Type" )
  if 82 - 82: Oo % iI1iII1I1I1i - i1I * OooOoo % Iii1i - I11iiIi11i1I
  if 95 - 95: oOO
  if 56 - 56: I11iiIi11i1I - i1I / OooOoo / ooo000 . IiI11Ii111
  if 78 - 78: ooo000 % IiI11Ii111 - i1
  if 36 - 36: oOo0O00 + OooOoo - Ooo0Ooo / IiI11Ii111
  if 90 - 90: oOo0O00 % oOO * oOO + I1I * I1I / IiI11Ii111
  if 92 - 92: IiIIii11Ii * OooOoo * I1Ii1I1
  if 65 - 65: i1iiIII111 * Oo * oOO + i1I - i1I
  if 86 - 86: oOO - Ooo0Ooo + I11iiIi11i1I . Iii1i . OooOoo - Ii
  if 86 - 86: I1I
  if 35 - 35: ooOOO + OooOoo
  if 8 - 8: I1I + Ii % iI1iII1I1I1i + IiI11Ii111 . oOO * i1
  if 96 - 96: ooo000 % I11iiIi11i1I / oOo0O00 * Ii * ooo000 - Ooo0Ooo
  request . write ( bytes ( json . dumps ( IiIi1iI1I , sort_keys = False , indent = 4 ) , encoding = 'utf8' ) )
  if 88 - 88: Ii % ooOOO . I1I
  if 80 - 80: IiIIii11Ii / oOO % IiI11Ii111 * I1I
  request . finish ( )
  if 100 - 100: oOo0O00 / I1Ii1I1 - i1i1i1111I * I1Ii1I1 / I11iiIi11i1I * Oo
  self . arrUsers . pop ( request )
  if 49 - 49: Ooo0Ooo
  if 36 - 36: OooOoo + i1I / Iii1i + iI1iII1I1I1i + OooOoo
  if 6 - 6: IiI11Ii111 + Ii
  if 100 - 100: oOo0O00 % i1I - IiIIii11Ii % i1iiIII111 . i1 % I1Ii1I1
  if 67 - 67: I11iiIi11i1I
  if 21 - 21: oOO % i1i1i1111I - i1 + I1I
  if 85 - 85: IiIIii11Ii + I1I + IiI11Ii111
  if 68 - 68: Iii1i % IiIIii11Ii . i1 - IiI11Ii111
 def _responseFailed ( self , err , call , requestSessionID = None ) :
  if 80 - 80: i1iiIII111 . ooo000
  try :
   if 15 - 15: oOO + oOo0O00 * I11iiIi11i1I . IiIIii11Ii
   if 66 - 66: IIiIIiIi11I1 - oOo0O00 . I1I * I11iiIi11i1I + i1i1i1111I
   mMonitorInfo . wglog ( '??????????????????? _responseFailed' )
   if requestSessionID is not None :
    if requestSessionID in self . arrUsers :
     self . arrUsers [ requestSessionID ] . responseStop = True
     self . arrUsers . pop ( requestSessionID )
    call . cancel ( )
   mMonitorInfo . wglog ( err )
  except Exception as i1Ii :
   pass
   mMonitorInfo . wglog ( "1303" )
   mMonitorInfo . wglog ( i1Ii )
   if 13 - 13: oOO % Iii1i
   if 81 - 81: I1I
   if 86 - 86: Ooo0Ooo / I1I . Ooo0Ooo % i1i1i1111I * OooOoo * Iii1i
 def _responseError ( self , request ) :
  if 59 - 59: Ii + i1i1i1111I . I1Ii1I1 . oOO + i1I . i1
  if 34 - 34: iI1iII1I1I1i - ooo000 * i1iiIII111 - Iii1i
  if 50 - 50: oOO . IiI11Ii111 . i1I . i1i1i1111I . I11iiIi11i1I + Oo
  IiIi1iI1I = ( { "jsonrpc" : "2.0" ,
 "error" : { "code" : - 32700 ,
 "message" : "Parse error: Invalid Command Format" ,
 "version" : wgGlobal . softwareVersion } ,
 "id" : None } )
  if 38 - 38: IiI11Ii111 + oOo0O00 . ooo000 - Iii1i - I1Ii1I1 - oOO
  if 29 - 29: ooo000 * oOO
  if 38 - 38: oOo0O00 / IiIIii11Ii * oOO . OooOoo % Ii . Iii1i
  if 74 - 74: oOO - i1i1i1111I % I1I + IiIIii11Ii * I1I
  if 53 - 53: OooOoo % I1Ii1I1 / IiI11Ii111 / I1I + I1Ii1I1 . i1I
  if 7 - 7: oOO - oOo0O00 . i1i1i1111I * Oo + I1I
  if 93 - 93: i1iiIII111 - OooOoo + i1 * oOo0O00 . IiI11Ii111
  if 9 - 9: IIiIIiIi11I1 + iI1iII1I1I1i
  if 43 - 43: oOo0O00 * i1I * i1I / IiIIii11Ii % i1iiIII111
  if 55 - 55: i1iiIII111 . i1
  if 29 - 29: Ooo0Ooo * IiIIii11Ii + i1iiIII111 / iI1iII1I1I1i - IiIIii11Ii - oOo0O00
  if 63 - 63: I1Ii1I1 . IiI11Ii111 * ooOOO . oOO / I1I
  if request in self . arrUsers :
   O0ooOoO0o0 = self . arrUsers [ request ]
   if O0ooOoO0o0 . responseStop :
    return
   O0ooOoO0o0 . responseStop = True
   if O0ooOoO0o0 . errMessage is None :
    pass
   else :
    IiIi1iI1I = O0ooOoO0o0 . errMessage
   self . arrUsers . pop ( request )
   if 34 - 34: i1i1i1111I * i1i1i1111I * I11iiIi11i1I . Iii1i * i1I % ooo000
   if 99 - 99: Ii / ooOOO % oOO % OooOoo - IiIIii11Ii
   if 51 - 51: oOo0O00 % OooOoo
   if 60 - 60: i1i1i1111I % IiIIii11Ii - Iii1i % i1 * IiI11Ii111
   if 88 - 88: OooOoo % iI1iII1I1I1i
  request . responseHeaders . addRawHeader ( b"content-type" , b"application/json;charset=UTF-8" )
  request . write ( bytes ( json . dumps ( IiIi1iI1I , sort_keys = False , indent = 4 ) , encoding = 'utf8' ) )
  request . finish ( )
  if 21 - 21: i1I % OooOoo
  if 95 - 95: IiIIii11Ii - i1 . i1 - ooOOO . i1 + Ii
 def _responseInvalidProd ( self , request ) :
  if 86 - 86: IiIIii11Ii % ooo000
  if 61 - 61: Ii . i1iiIII111 * I11iiIi11i1I . ooOOO
  if 95 - 95: oOO % I1Ii1I1 % ooo000
  IiIi1iI1I = ( { "jsonrpc" : "2.0" ,
 "error" : { "code" : - 32701 ,
 "message" : "This device is incompatible; please purchase genuine products from formal channels..." ,
 "version" : wgGlobal . softwareVersion } ,
 "id" : None } )
  if request in self . arrUsers :
   O0ooOoO0o0 = self . arrUsers [ request ]
   if O0ooOoO0o0 . responseStop :
    return
   O0ooOoO0o0 . responseStop = True
   if O0ooOoO0o0 . errMessage is None :
    pass
   else :
    IiIi1iI1I = O0ooOoO0o0 . errMessage
   self . arrUsers . pop ( request )
  request . responseHeaders . addRawHeader ( b"content-type" , b"application/json;charset=UTF-8" )
  request . write ( bytes ( json . dumps ( IiIi1iI1I , sort_keys = False , indent = 4 ) , encoding = 'utf8' ) )
  request . finish ( )
  if 84 - 84: i1I + i1i1i1111I * ooOOO % ooo000
 def _responselowversionCon ( self , request ) :
  if 29 - 29: IiIIii11Ii - IIiIIiIi11I1 + IiI11Ii111 - I11iiIi11i1I . OooOoo
  if 57 - 57: i1i1i1111I / I11iiIi11i1I
  if 83 - 83: OooOoo / I1Ii1I1 / IiIIii11Ii
  IiIi1iI1I = ( { "jsonrpc" : "2.0" ,
 "error" : { "code" : - 32701 ,
 "message" : "The driver version of this device is too low to upgrade. Please contact the dealer or manufacturer..." ,
 "version" : wgGlobal . softwareVersion } ,
 "id" : None } )
  if request in self . arrUsers :
   O0ooOoO0o0 = self . arrUsers [ request ]
   if O0ooOoO0o0 . responseStop :
    return
   O0ooOoO0o0 . responseStop = True
   if O0ooOoO0o0 . errMessage is None :
    pass
   else :
    IiIi1iI1I = O0ooOoO0o0 . errMessage
   self . arrUsers . pop ( request )
  request . responseHeaders . addRawHeader ( b"content-type" , b"application/json;charset=UTF-8" )
  request . write ( bytes ( json . dumps ( IiIi1iI1I , sort_keys = False , indent = 4 ) , encoding = 'utf8' ) )
  request . finish ( )
  if 78 - 78: i1 . i1iiIII111 - Oo * IIiIIiIi11I1 - I1I - i1I
  if 21 - 21: Iii1i - Ii / i1I / I1Ii1I1 % I11iiIi11i1I / Ii
  if 74 - 74: I1Ii1I1 . ooOOO
  if 24 - 24: IiI11Ii111 - Iii1i % oOo0O00 * I1I . iI1iII1I1I1i
  if 78 - 78: I1Ii1I1 - Ooo0Ooo / OooOoo % i1I
  if 99 - 99: I11iiIi11i1I % ooOOO
  if 22 - 22: i1iiIII111 * IiI11Ii111 - i1i1i1111I % ooo000 / OooOoo - Oo
  if 3 - 3: I11iiIi11i1I % Ooo0Ooo
  if 20 - 20: I1Ii1I1 . IiI11Ii111 - Ii % I11iiIi11i1I % Oo
  if 12 - 12: OooOoo * oOO % Ooo0Ooo . I11iiIi11i1I
  if 54 - 54: I11iiIi11i1I . i1 - IIiIIiIi11I1
  if 99 - 99: i1I + i1I * Ooo0Ooo . OooOoo
 def dealParams ( self , request , wgCommStatusVal ) :
  OoO00 = True
  if 53 - 53: Iii1i / Iii1i * i1I
  if 67 - 67: I11iiIi11i1I
  if 1 - 1: I1I * i1iiIII111 * IiIIii11Ii - Oo
  I1II1I1I1I1I = None
  ooO0O0OO = None
  if 97 - 97: oOO - oOO
  if 62 - 62: oOO + oOO
  if 62 - 62: i1I + ooo000 + OooOoo
  if 85 - 85: i1
  if 58 - 58: Oo / I11iiIi11i1I / i1iiIII111 - IiI11Ii111 % Ii * I1Ii1I1
  if 50 - 50: i1i1i1111I . IIiIIiIi11I1 / Ooo0Ooo % i1i1i1111I . i1 + IiIIii11Ii
  if wgCommStatusVal . method not in [ 'GetRecordBuffer' , 'GetQRCode' , 'CreateQRCode' , 'VisitorAdd' ,
 'VisitorCancel' , 'VisitorClearAll' ,
 'VisitorConfiguration' ,
 'ExternFunctions' ] :
   if 11 - 11: ooo000 . IiI11Ii111 - I11iiIi11i1I * IiI11Ii111 + Ii
   if 100 - 100: IIiIIiIi11I1 * iI1iII1I1I1i
   if 2 - 2: I11iiIi11i1I * oOo0O00
   if 25 - 25: IiI11Ii111
   if 66 - 66: i1 * I1Ii1I1 % Ii * i1 + Iii1i
   if 21 - 21: ooOOO
   if 100 - 100: ooo000 + i1I - I11iiIi11i1I / Iii1i
   if 95 - 95: i1i1i1111I . oOo0O00 % oOO * IiIIii11Ii % ooOOO + i1
   I1II1I1I1I1I = wgCommStatusVal . paramsCmd [ wgCommStatusVal . paramsIndex ]
   if 'ControllerSN' not in I1II1I1I1I1I :
    OoO00 = False
   else :
    wgCommStatusVal . conSN = I1II1I1I1I1I [ 'ControllerSN' ]
    if 78 - 78: ooo000 - i1I
  if OoO00 :
   if 1 - 1: Ooo0Ooo / Oo % oOO
   if 10 - 10: i1iiIII111 + I11iiIi11i1I . oOO + ooOOO % iI1iII1I1I1i
   if wgCommStatusVal . comm is None :
    wgCommStatusVal . comm = wgConRPC ( )
   OoOOOOO = wgCommStatusVal . comm . getNewXid ( )
   ooO0O0OO = None
   if 1 < 0 :
    pass
   elif wgCommStatusVal . method == 'RemoteOpenDoor' :
    OOO0O = 0 if 'DoorNO' not in I1II1I1I1I1I else I1II1I1I1I1I [ 'DoorNO' ]
    IIi = 1 if 'InExit' not in I1II1I1I1I1I else I1II1I1I1I1I [ 'InExit' ]
    o0oOOO00o0Oo = 0 if 'VirtualCardNO' not in I1II1I1I1I1I else I1II1I1I1I1I [ 'VirtualCardNO' ]
    oo0ooOO0O0o0 = 0
    if "DirectToFloorNO" in I1II1I1I1I1I :
     OOO0O = 1
     oo0ooOO0O0o0 = I1II1I1I1I1I [ "DirectToFloorNO" ]
    elif 170000000 < wgCommStatusVal . conSN < 179999999 and OOO0O > 0 :
     oo0ooOO0O0o0 = OOO0O
     OOO0O = 1
    ooO0O0OO = WGCommand . cmdremoteOpenDoorByCloudServer ( wgCommStatusVal . conSN , OOO0O , IIi , o0oOOO00o0Oo ,
 OoOOOOO , oo0ooOO0O0o0 )
   elif wgCommStatusVal . method == 'Reset' :
    OOO0O = 0 if 'ExternBoardPort' not in I1II1I1I1I1I else I1II1I1I1I1I [ 'ExternBoardPort' ]
    o00Oo0oO = 0
    ooO0O0OO = WGCommand . cmdremoteExternBoardByCloudServer ( wgCommStatusVal . conSN , OOO0O , o00Oo0oO , OoOOOOO )
   elif wgCommStatusVal . method == 'NormalOpen' :
    OOO0O = 0 if 'ExternBoardPort' not in I1II1I1I1I1I else I1II1I1I1I1I [ 'ExternBoardPort' ]
    o00Oo0oO = 0xfff0 if 'Delay(seconds)' not in I1II1I1I1I1I else I1II1I1I1I1I [ 'Delay(seconds)' ]
    if o00Oo0oO >= 0xffff :
     o00Oo0oO = 0xfff0
    ooO0O0OO = WGCommand . cmdremoteExternBoardByCloudServer ( wgCommStatusVal . conSN , OOO0O , o00Oo0oO , OoOOOOO )
    if 41 - 41: i1I / I1Ii1I1 + I1I
   elif wgCommStatusVal . method == 'QueryControllerStatus' :
    o0oOoOoO = b'17260000FFFFFFFF'
    ooO0O0OO = WGCommand . cmdgetComm64X37 ( wgCommStatusVal . conSN , o0oOoOoO , OoOOOOO )
   elif wgCommStatusVal . method == 'Primit64ByteCommand' :
    o0oOoOoO = '00' if 'CommandPacket' not in I1II1I1I1I1I else I1II1I1I1I1I [ 'CommandPacket' ]
    if ',' in o0oOoOoO :
     o0oOoOoO = o0oOoOoO . split ( ',' )
     ooO0O0OO = WGCommand . cmdgetComm1024X37 ( wgCommStatusVal . conSN , o0oOoOoO ,
 OoOOOOO )
    else :
     ooO0O0OO = WGCommand . cmdgetComm64X37 ( wgCommStatusVal . conSN , o0oOoOoO , OoOOOOO )
   elif wgCommStatusVal . method == 'SerialPortTransparentTransmission' :
    o0oOoOoO = '00' if 'HexCommandPacket' not in I1II1I1I1I1I else I1II1I1I1I1I [ 'HexCommandPacket' ]
    ooO0O0OO = WGCommand . cmdgetCommFromUARTInfo ( wgCommStatusVal . conSN , o0oOoOoO , OoOOOOO )
   elif wgCommStatusVal . method == 'ExtendedFunctions' :
    if 'FunctionCode' in I1II1I1I1I1I :
     o0oOoOoO = '00' if 'FunctionCode' not in I1II1I1I1I1I else WGTools . getHexString1Byte ( I1II1I1I1I1I [ 'FunctionCode' ] )
     o0oOoOoO = "17" + o0oOoOoO + "0000FFFFFFFF"
     for i11IIiI111iiIii1i in range ( len ( I1II1I1I1I1I [ 'ParameterValue' ] ) ) :
      o0oOoOoO = o0oOoOoO + WGTools . getHexString1Byte ( I1II1I1I1I1I [ 'ParameterValue' ] [ i11IIiI111iiIii1i ] )
     ooO0O0OO = WGCommand . cmdgetComm64X37 ( wgCommStatusVal . conSN , o0oOoOoO , OoOOOOO )
   elif wgCommStatusVal . method == 'AdjustTime' :
    OOoO = None if 'NewDateTime' not in I1II1I1I1I1I else I1II1I1I1I1I [ 'NewDateTime' ]
    ooO0O0OO = WGCommand . cmdAdjustTime ( wgCommStatusVal . conSN , OOoO , OoOOOOO )
    if 64 - 64: i1 / i1 * I1I + I1I / IiI11Ii111 / IiIIii11Ii
   elif wgCommStatusVal . method == 'SetDoorControlMode' :
    OOO0O = 0 if 'DoorNO' not in I1II1I1I1I1I else I1II1I1I1I1I [ 'DoorNO' ]
    O00o = 3
    if 'DoorControlMode' in I1II1I1I1I1I :
     if I1II1I1I1I1I [ 'DoorControlMode' ] == 'NormalOpen' :
      O00o = 1
     if I1II1I1I1I1I [ 'DoorControlMode' ] == 'NormalClosed' :
      O00o = 2
    o00Oo0oO = 3 if 'OpenDelay(seconds)' not in I1II1I1I1I1I else I1II1I1I1I1I [ 'OpenDelay(seconds)' ]
    ooO0O0OO = WGCommand . cmdSetControlModeByCloudServer ( wgCommStatusVal . conSN , OOO0O , O00o , o00Oo0oO ,
 OoOOOOO )
   elif wgCommStatusVal . method == 'GetDoorControlParameter' :
    ooO0O0OO = WGCommand . cmdGetControlModeByCloudServer ( wgCommStatusVal . conSN , OoOOOOO )
   elif wgCommStatusVal . method in [ 'UploadAllPrivileges' , 'UploadAllPrivilegesByZip' , 'AddEditPrivilege' ,
 'DeletePrivilege' ] :
    ii1 = None if "Privilege" not in I1II1I1I1I1I else I1II1I1I1I1I [ "Privilege" ]
    ooO0O0OO = None
    if ii1 is None :
     OoO00 = False
    else :
     ooOO0OO0OO = [ ]
     Ii1ii1II = None
     for I1iIi11I in ii1 :
      if 41 - 41: Iii1i . I1I * i1I - i1iiIII111 . IiI11Ii111 + ooOOO
      if 24 - 24: i1 + IIiIIiIi11I1 + i1iiIII111 % I1Ii1I1 + IIiIIiIi11I1
      OOOOo000 = 0
      Ii1ii1II = I1iIi11I
      if 'CardNO' in I1iIi11I :
       if type ( I1iIi11I [ 'CardNO' ] ) is list :
        OOOOo000 = I1iIi11I [ 'CardNO' ] [ 0 ]
       elif type ( I1iIi11I [ 'CardNO' ] ) is int :
        OOOOo000 = I1iIi11I [ 'CardNO' ]
        if 55 - 55: IiIIii11Ii - IiIIii11Ii
      if OOOOo000 == 0 :
       if ooO0O0OO == None :
        OoO00 = False
       break
      else :
       if 52 - 52: I1Ii1I1 - OooOoo % i1I
       if 88 - 88: ooOOO . i1
       if 72 - 72: I1I - OooOoo / Iii1i - I1Ii1I1
       if 54 - 54: I11iiIi11i1I / i1iiIII111 % oOo0O00 - ooOOO
       I1i = datetime . datetime ( 2099 , 12 , 31 , 23 , 59 , 59 )
       try :
        I11ii1iIIi1 = datetime . datetime . strptime (
 "2020-01-01 00:00:00" if 'BeginDateTime' not in I1iIi11I else I1iIi11I [ 'BeginDateTime' ] ,
 "%Y-%m-%d %H:%M:%S" )
        if I11ii1iIIi1 > I1i :
         I11ii1iIIi1 = I1i
       except Exception as i1Ii :
        pass
        I11ii1iIIi1 = datetime . datetime . strptime ( "2020-01-01 00:00:00" , "%Y-%m-%d %H:%M:%S" )
        if 8 - 8: IIiIIiIi11I1 + Oo
       try :
        Ii1IiiI1 = datetime . datetime . strptime (
 "2099-12-31 23:59:59" if 'EndDateTime' not in I1iIi11I else I1iIi11I [ 'EndDateTime' ] ,
 "%Y-%m-%d %H:%M:%S" )
        if Ii1IiiI1 > I1i :
         Ii1IiiI1 = I1i
       except Exception as i1Ii :
        pass
        if 58 - 58: ooOOO + IiIIii11Ii + oOO % IiIIii11Ii + Ooo0Ooo . Oo
        Ii1IiiI1 = I1i
        if 45 - 45: I1I % i1I % oOO * oOo0O00 / i1iiIII111 + I11iiIi11i1I
        if 63 - 63: i1i1i1111I - IiI11Ii111 - iI1iII1I1I1i + OooOoo * i1iiIII111 / Ooo0Ooo
        if 81 - 81: ooo000 % i1i1i1111I . i1iiIII111 / i1iiIII111 / i1iiIII111
        if 84 - 84: ooOOO * ooo000 % ooOOO
        if 57 - 57: i1I * iI1iII1I1I1i % Ooo0Ooo
       ooO0oO = 255 if 'Door1TimeProfileID' not in I1iIi11I else I1iIi11I [
 'Door1TimeProfileID' ]
       o0ooOO000o = 255 if 'Door2TimeProfileID' not in I1iIi11I else I1iIi11I [
 'Door2TimeProfileID' ]
       i111iIiIIii = 255 if 'Door3TimeProfileID' not in I1iIi11I else I1iIi11I [
 'Door3TimeProfileID' ]
       iIi111iIi1III = 255 if 'Door4TimeProfileID' not in I1iIi11I else I1iIi11I [
 'Door4TimeProfileID' ]
       ii , I11iiiIiiiI1i = 0 , 0
       OOO0OO = 0 if 'UserPassword' not in I1iIi11I else I1iIi11I [ 'UserPassword' ]
       if 'OnlyOnce' in I1iIi11I :
        if I1iIi11I [ 'OnlyOnce' ] == 'Enabled' :
         I11iiiIiiiI1i = 0x2
         if 4 - 4: i1i1i1111I % ooOOO . OooOoo % i1i1i1111I
         if 84 - 84: i1 + oOo0O00 / OooOoo - OooOoo
       if 'UnifiedControlTimeProfileArray' in I1iIi11I :
        i1OO0O0Oo00 = 0
        I111I1111III = 0
        for iIIIIiIii in I1iIi11I [ 'UnifiedControlTimeProfileArray' ] :
         if iIIIIiIii == 0 :
          ooO0oO = 0
          I111I1111III = 1
          break
         if iIIIIiIii == 1 :
          I111I1111III = 1
          break
         if ( iIIIIiIii >= 2 ) and ( iIIIIiIii <= 33 ) :
          i1OO0O0Oo00 |= ( 1 << ( iIIIIiIii - 2 ) )
        if I111I1111III == 0 :
         ooO0oO = i1OO0O0Oo00 & 0xff
         o0ooOO000o = ( i1OO0O0Oo00 >> 8 ) & 0xff
         i111iIiIIii = ( i1OO0O0Oo00 >> 16 ) & 0xff
         iIi111iIi1III = ( i1OO0O0Oo00 >> 24 ) & 0xff
         if 67 - 67: oOo0O00 + IIiIIiIi11I1
         I11iiiIiiiI1i = 3
         if 69 - 69: IIiIIiIi11I1
         OOO0OO = 0
         if "HolidayControlArray" in I1iIi11I :
          i1OO0O0Oo00 = 0
          I111I1111III = 0
          for iIIIIiIii in I1iIi11I [ 'HolidayControlArray' ] :
           if iIIIIiIii == 0 :
            ooO0oO = 0
            I111I1111III = 1
            break
           if iIIIIiIii == 1 :
            I111I1111III = 1
            break
           if ( iIIIIiIii >= 2 ) and ( iIIIIiIii <= 25 ) :
            i1OO0O0Oo00 |= ( 1 << ( iIIIIiIii - 2 ) )
          OOO0OO = i1OO0O0Oo00
       OOO = [ ]
       if "AllowFloorsNO" in I1iIi11I or "AllowCabinetDoorNO" in I1iIi11I :
        if not 180000000 > wgCommStatusVal . conSN > 170000000 :
         OoO00 = False
        else :
         OO = [ ]
         if "AllowFloorsNO" in I1iIi11I :
          ooO0o00ooOOO0 = I1iIi11I [ 'AllowFloorsNO' ]
         if "AllowCabinetDoorNO" in I1iIi11I :
          ooO0o00ooOOO0 = I1iIi11I [ 'AllowCabinetDoorNO' ]
         o0o0OOoo00 , OOoO0 , I111II , iiIi , O00OoO , i1iII = 0 , 0 , 0 , 0 , 0 , 0
         if "ForceMoreFloor" in I1iIi11I :
          i1iII = I1iIi11I [ "ForceMoreFloor" ]
         for oOOOo0ooOOOO in range ( 0 , len ( ooO0o00ooOOO0 ) ) :
          IiiiiiIiIIIII = ooO0o00ooOOO0 [ oOOOo0ooOOOO ]
          if 0 >= IiiiiiIiIIIII :
           pass
          elif 8 >= IiiiiiIiIIIII > 0 :
           o0o0OOoo00 = o0o0OOoo00 | ( 1 << ( IiiiiiIiIIIII - 1 ) )
          elif 16 >= IiiiiiIiIIIII > 8 :
           OOoO0 = OOoO0 | ( 1 << ( IiiiiiIiIIIII - 1 - 8 ) )
          elif 24 >= IiiiiiIiIIIII > 16 :
           I111II = I111II | ( 1 << ( IiiiiiIiIIIII - 1 - 16 ) )
          elif 32 >= IiiiiiIiIIIII > 24 :
           iiIi = iiIi | ( 1 << ( IiiiiiIiIIIII - 1 - 24 ) )
          elif 40 >= IiiiiiIiIIIII > 32 :
           O00OoO = O00OoO | ( 1 << ( IiiiiiIiIIIII - 1 - 32 ) )
         OOO = [ o0o0OOoo00 , OOoO0 , I111II , iiIi , O00OoO , i1iII ]
       if OoO00 :
        if type ( I1iIi11I [ 'CardNO' ] ) is list :
         if 60 - 60: i1iiIII111 . OooOoo . ooOOO . i1i1i1111I - IIiIIiIi11I1 % I1Ii1I1
         for oOOOo0ooOOOO in range ( 0 , len ( I1iIi11I [ 'CardNO' ] ) ) :
          OOOOo000 = I1iIi11I [ 'CardNO' ] [ oOOOo0ooOOOO ]
          if OOOOo000 >= 0x100000000 :
           wgCommStatusVal . cardbyte8 = True
          ooOO0OO0OO . append (
 [ OOOOo000 , I11ii1iIIi1 , Ii1IiiI1 , ooO0oO ,
 o0ooOO000o ,
 i111iIiIIii , iIi111iIi1III , OOO0OO , 0 ,

          I11iiiIiiiI1i , OOO ] )
        elif type ( I1iIi11I [ 'CardNO' ] ) is int :
         OOOOo000 = I1iIi11I [ 'CardNO' ]
         if 25 - 25: Iii1i - i1 . ooo000
         if 99 - 99: Ii / iI1iII1I1I1i / Oo * I11iiIi11i1I
         if OOOOo000 >= 0x100000000 :
          wgCommStatusVal . cardbyte8 = True
         ooOO0OO0OO . append (
 [ OOOOo000 , I11ii1iIIi1 , Ii1IiiI1 , ooO0oO ,
 o0ooOO000o ,
 i111iIiIIii , iIi111iIi1III , OOO0OO , 0 ,

         I11iiiIiiiI1i , OOO ] )
         if 86 - 86: ooo000 - oOo0O00
         if 42 - 42: Ii * oOO
         if 67 - 67: ooOOO
         if 62 - 62: I1I + Ii + I1I * i1 . Ooo0Ooo * i1iiIII111
         if 2 - 2: i1I + Oo
         if 51 - 51: Ii . i1I
         if 89 - 89: IiI11Ii111 * IiIIii11Ii / i1 . I1Ii1I1
         if 64 - 64: IiI11Ii111
         if 44 - 44: Ii . OooOoo + oOO * OooOoo . i1 - i1iiIII111
     if OoO00 :
      ooOO0OO0OO . sort ( key = itemgetter ( 0 ) )
      wgCommStatusVal . privilegesAll = ooOO0OO0OO
      wgCommStatusVal . cardCount = len ( ooOO0OO0OO )
      wgCommStatusVal . indexOfPrivilege = 0
      wgCommStatusVal . totalPrivilege = wgCommStatusVal . cardCount if "PrivilegeTotal" not in I1II1I1I1I1I else I1II1I1I1I1I [
 "PrivilegeTotal" ]
      wgCommStatusVal . sentPrivilegeIndex = 0 if "UploadedPrivilegeNumber" not in I1II1I1I1I1I else I1II1I1I1I1I [
 "UploadedPrivilegeNumber" ]
      if 72 - 72: iI1iII1I1I1i + I1I * ooo000 . OooOoo + Ii + IIiIIiIi11I1
      if 91 - 91: oOo0O00 % IIiIIiIi11I1 % i1I / I1Ii1I1
      if wgCommStatusVal . method in [ 'UploadAllPrivileges' ,
 'UploadAllPrivilegesByZip' ] :
       wgCommStatusVal . totalPrivilege2024err512 = wgCommStatusVal . totalPrivilege
       if 70 - 70: iI1iII1I1I1i + IiI11Ii111 + oOO
       if 21 - 21: I11iiIi11i1I
       if 20 - 20: ooOOO + IiIIii11Ii % Iii1i - I11iiIi11i1I
       if 49 - 49: Iii1i / IiIIii11Ii % i1 % i1i1i1111I + oOO * ooo000
       if wgCommStatusVal . totalPrivilege2024err512 > 0 and wgCommStatusVal . totalPrivilege2024err512 % 512 == 0 :
        if wgCommStatusVal . cardCount + wgCommStatusVal . indexOfPrivilege + wgCommStatusVal . sentPrivilegeIndex >= wgCommStatusVal . totalPrivilege :
         if 25 - 25: IIiIIiIi11I1 * OooOoo % oOo0O00 % Ooo0Ooo + i1iiIII111
         i1iiiiiiiI = copy . deepcopy ( ooOO0OO0OO [ len ( ooOO0OO0OO ) - 1 ] )
         ooOO0OO0OO . append ( i1iiiiiiiI )
         ooOO0OO0OO [ len ( ooOO0OO0OO ) - 1 ] [ 0 ] = ooOO0OO0OO [ len ( ooOO0OO0OO ) - 1 ] [ 0 ] + 1
         if 25 - 25: Ii
         wgCommStatusVal . totalPrivilege = wgCommStatusVal . totalPrivilege + 1
         wgCommStatusVal . cardCount = wgCommStatusVal . cardCount + 1
      if wgGlobal . supportNXP4G > 0 and wgCommStatusVal . cardCount > 1 :
       o0oOoOoO = b'17260000FFFFFFFF'
       ooO0O0OO = WGCommand . cmdgetComm64X37 ( wgCommStatusVal . conSN , o0oOoOoO , OoOOOOO )
       wgCommStatusVal . getAllSwipeStep = 901
      else :
       ooO0O0OO = self . getPrivilegeCommand ( wgCommStatusVal )
      wgOptimizePrivilege . updatePrivilegeCommandMode ( wgCommStatusVal . conSN ,
 wgCommStatusVal . method , Ii1ii1II ,
 wgCommStatusVal . rpcID )
   elif wgCommStatusVal . method == 'PrivilegeClear' :
    ooO0O0OO = WGCommand . cmdclearPriviege64ByCloudServer ( wgCommStatusVal . conSN , OoOOOOO )
   elif wgCommStatusVal . method == 'GetPrivilegeTotal' :
    ooO0O0OO = WGCommand . cmdgetPriviegeNum64ByCloudServer ( wgCommStatusVal . conSN , OoOOOOO )
   elif wgCommStatusVal . method == 'QueryPrivilege' :
    if "CardNO" in I1II1I1I1I1I :
     if 74 - 74: IIiIIiIi11I1 - IiI11Ii111 % i1I * Ii + i1 + IiI11Ii111
     if 92 - 92: Iii1i
     if 27 - 27: i1i1i1111I - Ii - oOO + Ooo0Ooo * Ii + IiI11Ii111
     if 35 - 35: i1i1i1111I . i1i1i1111I + I11iiIi11i1I / Oo . i1
     if 69 - 69: I1I / i1 % I1Ii1I1 % oOO
     if 96 - 96: Oo - i1I * iI1iII1I1I1i + Ooo0Ooo * Oo
     if type ( I1II1I1I1I1I [ 'CardNO' ] ) is list :
      OOOOo000 = I1II1I1I1I1I [ 'CardNO' ] [ 0 ]
      wgCommStatusVal . cardCount = len ( I1II1I1I1I1I [ "CardNO" ] )
      if 22 - 22: ooo000 % I11iiIi11i1I
      ooO0O0OO = WGCommand . cmdgetPriviegeInfoByCardNO64ByCloudServer ( wgCommStatusVal . conSN , OOOOo000 ,
 OoOOOOO )
     elif type ( I1II1I1I1I1I [ 'CardNO' ] ) is int :
      OOOOo000 = I1II1I1I1I1I [ 'CardNO' ]
      wgCommStatusVal . cardCount = 1
      if 44 - 44: oOO / iI1iII1I1I1i % i1iiIII111 + i1iiIII111 % Ooo0Ooo + Ooo0Ooo
      ooO0O0OO = WGCommand . cmdgetPriviegeInfoByCardNO64ByCloudServer ( wgCommStatusVal . conSN , OOOOo000 ,
 OoOOOOO )
      if 93 - 93: i1 % oOO % I1I
   elif wgCommStatusVal . method == 'GetPrivilegeWithSelectedID' :
    if "PrivilegeIndex" in I1II1I1I1I1I :
     if len ( I1II1I1I1I1I [ "PrivilegeIndex" ] ) > 0 :
      wgCommStatusVal . cardCount = len ( I1II1I1I1I1I [ "PrivilegeIndex" ] )
      OOOOo0o = I1II1I1I1I1I [ "PrivilegeIndex" ] [ 0 ]
      ooO0O0OO = WGCommand . cmdgetPriviegeInfoByIndex64ByCloudServer ( wgCommStatusVal . conSN ,
 OOOOo0o , OoOOOOO )
   elif wgCommStatusVal . method == 'DownloadSwipe' :
    if 37 - 37: I11iiIi11i1I . oOo0O00 / oOo0O00 . I1I / i1iiIII111
    wgCommStatusVal . getSwipeMaxlen = - 1 if "RecordNumberAtEveryTime" not in I1II1I1I1I1I else I1II1I1I1I1I [ "RecordNumberAtEveryTime" ]
    wgCommStatusVal . recordCount = 0
    wgCommStatusVal . recordList = [ ]
    I11ii1iIIi1 = datetime . datetime . strptime ( "2020-01-01 00:00:00" , "%Y-%m-%d %H:%M:%S" )
    Ii1IiiI1 = datetime . datetime . strptime ( "2099-12-31 23:59:59" , "%Y-%m-%d %H:%M:%S" )
    I1111iiiII = 0
    if "BeginDateTime" in I1II1I1I1I1I :
     try :
      I11ii1iIIi1 = datetime . datetime . strptime ( I1II1I1I1I1I [ 'BeginDateTime' ] , "%Y-%m-%d %H:%M:%S" )
      I1111iiiII |= 1
     except Exception as i1Ii :
      pass
      pass
    if "EndDateTime" in I1II1I1I1I1I :
     try :
      Ii1IiiI1 = datetime . datetime . strptime ( I1II1I1I1I1I [ 'EndDateTime' ] , "%Y-%m-%d %H:%M:%S" )
      I1111iiiII |= 2
     except Exception as i1Ii :
      pass
      pass
    wgCommStatusVal . dtpActivate = I11ii1iIIi1
    wgCommStatusVal . dtpDeactivate = Ii1IiiI1
    wgCommStatusVal . getRecordTimeControl = I1111iiiII
    wgCommStatusVal . getRecordGotLastIndex = - 1 if "GotRecordLastIndex" not in I1II1I1I1I1I else I1II1I1I1I1I [
 "GotRecordLastIndex" ]
    wgCommStatusVal . receviedSwipeIndex = - 1 if "GotRecordLastIndex" not in I1II1I1I1I1I else I1II1I1I1I1I [
 "GotRecordLastIndex" ]
    if wgGlobal . supportNXP4G > 0 :
     o0oOoOoO = b'17260000FFFFFFFF'
     ooO0O0OO = WGCommand . cmdgetComm64X37 ( wgCommStatusVal . conSN , o0oOoOoO , OoOOOOO )
     wgCommStatusVal . getAllSwipeStep = 901
    else :
     ooO0O0OO = WGCommand . cmdgetrecordParam1024ByCloudServer ( wgCommStatusVal . conSN ,
 wgCommStatusVal . receviedSwipeIndex + 1 ,
 OoOOOOO )
     wgCommStatusVal . getAllSwipeStep = 1
    self . nxp4GDelay ( )
    if 20 - 20: IiIIii11Ii + i1I
   elif wgCommStatusVal . method == 'GetPrivilege' :
    if 32 - 32: oOo0O00 + i1i1i1111I
    wgCommStatusVal . recordList . clear ( )
    wgCommStatusVal . getSwipeMaxlen = - 1 if "RecordNumberAtEveryTime" not in I1II1I1I1I1I else I1II1I1I1I1I [ "RecordNumberAtEveryTime" ]
    wgCommStatusVal . receviedSwipeIndex = - 1 if "GotRecordLastIndex" not in I1II1I1I1I1I else I1II1I1I1I1I [
 "GotRecordLastIndex" ]
    ooO0O0OO = WGCommand . cmdgetPriviegeNum64ByCloudServer ( wgCommStatusVal . conSN , OoOOOOO )
    wgCommStatusVal . getAllSwipeStep = 1
    self . nxp4GDelay ( )
   elif wgCommStatusVal . method == 'GetTimeProfiles' :
    wgCommStatusVal . recordList . clear ( )
    wgCommStatusVal . getSwipeMaxlen = 255
    wgCommStatusVal . recordIndexGot4GetSwipe = 0
    ooO0O0OO = WGCommand . cmdgetControlSegmentInfoByIndex1024ByCloudServer ( wgCommStatusVal . conSN ,
 wgCommStatusVal . recordIndexGot4GetSwipe ,
 OoOOOOO )
    if 74 - 74: I1I % i1i1i1111I * i1iiIII111 * IIiIIiIi11I1
   elif wgCommStatusVal . method == 'ConfirmGotSwipe' :
    if "LastSwipeIndex" in I1II1I1I1I1I :
     ooO0O0OO = WGCommand . cmdsetrecordIndexReadByCloudServer ( wgCommStatusVal . conSN ,
 I1II1I1I1I1I [ 'LastSwipeIndex' ] ,
 OoOOOOO )
     self . nxp4GDelay ( )
   elif wgCommStatusVal . method == 'FunctionConfig' :
    if "QRCodeTransparentTransmission" in I1II1I1I1I1I :
     if I1II1I1I1I1I [ 'QRCodeTransparentTransmission' ] == 'Enabled' :
      o0oOoOoO = "17F20000FFFFFFFF55AAAA55F10187"
     else :
      o0oOoOoO = "17F20000FFFFFFFF55AAAA55F10100"
     ooO0O0OO = WGCommand . cmdgetComm64X37 ( wgCommStatusVal . conSN , o0oOoOoO , OoOOOOO )
    elif "ActiveRecordDSPushButtonEvent" in I1II1I1I1I1I :
     if I1II1I1I1I1I [ 'ActiveRecordDSPushButtonEvent' ] == 'Enabled' :
      o0oOoOoO = "178E0000FFFFFFFF01"
     else :
      o0oOoOoO = "178E0000FFFFFFFF00"
     ooO0O0OO = WGCommand . cmdgetComm64X37 ( wgCommStatusVal . conSN , o0oOoOoO , OoOOOOO )
    elif ( "Input4DigitsPasswordAsCardNO" in I1II1I1I1I1I ) or ( "Input6DigitsPasswordAsCardNO" in I1II1I1I1I1I ) or (
 "Input8DigitsPasswordAsCardNO" in I1II1I1I1I1I ) :
     if 23 - 23: i1I * IiI11Ii111 . oOo0O00 * Ii
     if ( "Input4DigitsPasswordAsCardNO" in I1II1I1I1I1I ) and I1II1I1I1I1I [ 'Input4DigitsPasswordAsCardNO' ] == 'Enabled' :
      o0oOoOoO = "17F20000FFFFFFFF55AAAA55ED011F" + "DF 00 7E"
     elif ( "Input6DigitsPasswordAsCardNO" in I1II1I1I1I1I ) and I1II1I1I1I1I [ 'Input6DigitsPasswordAsCardNO' ] == 'Enabled' :
      o0oOoOoO = "17F20000FFFFFFFF55AAAA55ED012F" + "DF 00 7E"
     elif ( "Input8DigitsPasswordAsCardNO" in I1II1I1I1I1I ) and I1II1I1I1I1I [ 'Input8DigitsPasswordAsCardNO' ] == 'Enabled' :
      o0oOoOoO = "17F20000FFFFFFFF55AAAA55ED013F" + "DF 00 7E"
     else :
      o0oOoOoO = "17F20000FFFFFFFF55AAAA55ED0100" + "DF 00 00"
     ooO0O0OO = WGCommand . cmdgetComm64X37 ( wgCommStatusVal . conSN , o0oOoOoO , OoOOOOO )
    elif "AllowNormalOpenFloors" in I1II1I1I1I1I :
     if 180000000 > wgCommStatusVal . conSN > 170000000 :
      ooO0o00ooOOO0 = I1II1I1I1I1I [ 'AllowNormalOpenFloors' ]
      oO = [ 0 , 0 , 0 , 0 , 0 ]
      Ooo000o0 = True
      for oOOOo0ooOOOO in range ( 0 , len ( ooO0o00ooOOO0 ) ) :
       IiiiiiIiIIIII = ooO0o00ooOOO0 [ oOOOo0ooOOOO ]
       if 0 >= IiiiiiIiIIIII :
        pass
       elif 40 >= IiiiiiIiIIIII > 0 :
        oO [ ( IiiiiiIiIIIII - 1 ) >> 3 ] |= ( 1 << ( ( IiiiiiIiIIIII - 1 ) & 0x7 ) )
        Ooo000o0 = False
      if not Ooo000o0 :
       o0oOoOoO = "17F20000FFFFFFFF55AAAA551B00011C00011D0001"
       for IiiiiiIiIIIII in range ( len ( oO ) ) :
        if 100 - 100: Ii - I11iiIi11i1I + i1iiIII111 . i1I % i1iiIII111 / I11iiIi11i1I
        o0oOoOoO += "{}00{}" . format ( '%02X' % ( IiiiiiIiIIIII + 0x14 ) ,
 '%02X' % oO [ IiiiiiIiIIIII ] )
      else :
       o0oOoOoO = "17F20000FFFFFFFF55AAAA551B00001C00001D0000"
      ooO0O0OO = WGCommand . cmdgetComm64X37 ( wgCommStatusVal . conSN , o0oOoOoO , OoOOOOO )
      if 90 - 90: Ii / ooo000
      if 58 - 58: I11iiIi11i1I % i1 . oOo0O00 - OooOoo - OooOoo
      if 44 - 44: IIiIIiIi11I1
      if 74 - 74: oOO . ooOOO - ooo000 . Ooo0Ooo % OooOoo * OooOoo
      if 62 - 62: IIiIIiIi11I1 / i1I - oOO / I11iiIi11i1I % i1
      if 32 - 32: ooOOO
   elif wgCommStatusVal . method == 'GetRecordBuffer' :
    wgCommStatusVal . wgpacketList4Monitor = [ ]
    o0oOoOoO = b'172000009DC99A3B'
    wgCommStatusVal . conSN = 999999901
    ooO0O0OO = WGCommand . cmdgetComm64X37 ( wgCommStatusVal . conSN , o0oOoOoO , OoOOOOO )
   elif wgCommStatusVal . method == 'GetQRCode' :
    wgCommStatusVal . wgpacketList4MonitorQR = [ ]
    o0oOoOoO = b'172000009EC99A3B'
    wgCommStatusVal . conSN = 999999902
    ooO0O0OO = WGCommand . cmdgetComm64X37 ( wgCommStatusVal . conSN , o0oOoOoO , OoOOOOO )
    if 100 - 100: i1I + Oo . Ooo0Ooo * Ooo0Ooo
   elif wgCommStatusVal . method == 'ClearTimeProfiles' :
    wgCommStatusVal . sentcontrolsegIndex = - 1
    ooO0O0OO = getcontrolsegCommand ( wgCommStatusVal )
   elif wgCommStatusVal . method == 'UploadAllTimeProfiles' :
    OOO00 = None if "TimeProfile" not in I1II1I1I1I1I else I1II1I1I1I1I [ "TimeProfile" ]
    ooO0O0OO = None
    if OOO00 is None :
     OoO00 = False
    else :
     II1I = [ ]
     for iIIIIiIii in OOO00 :
      if 80 - 80: Ii - i1
      I1ii = 0 if 'TimeProfileID' not in iIIIIiIii else iIIIIiIii [ 'TimeProfileID' ]
      if ( I1ii > 254 ) or ( I1ii < 2 ) :
       if ooO0O0OO is None :
        OoO00 = False
       break
      else :
       try :
        I11ii1iIIi1 = datetime . datetime . strptime (
 "2020-01-01" if 'BeginDate' not in iIIIIiIii else iIIIIiIii [ 'BeginDate' ] , "%Y-%m-%d" )
       except Exception as i1Ii :
        pass
        I11ii1iIIi1 = datetime . datetime . strptime ( "2020-01-01" , "%Y-%m-%d" )
       try :
        Ii1IiiI1 = datetime . datetime . strptime (
 "2099-12-31" if 'EndDate' not in iIIIIiIii else iIIIIiIii [ 'EndDate' ] , "%Y-%m-%d" )
       except Exception as i1Ii :
        pass
        Ii1IiiI1 = datetime . datetime . strptime ( "2099-12-31" , "%Y-%m-%d" )
       iiIiI1iIIIi = 1 if 'Mon' not in iIIIIiIii else iIIIIiIii [ 'Mon' ]
       o0oo00O0O00o0 = 1 if 'Tue' not in iIIIIiIii else iIIIIiIii [ 'Tue' ]
       I11iIiiIi11 = 1 if 'Wed' not in iIIIIiIii else iIIIIiIii [ 'Wed' ]
       o0ooO0O00 = 1 if 'Thu' not in iIIIIiIii else iIIIIiIii [ 'Thu' ]
       oOo00oOO00 = 1 if 'Fri' not in iIIIIiIii else iIIIIiIii [ 'Fri' ]
       i1I11 = 1 if 'Sat' not in iIIIIiIii else iIIIIiIii [ 'Sat' ]
       i1III = 1 if 'Sun' not in iIIIIiIii else iIIIIiIii [ 'Sun' ]
       if 51 - 51: Iii1i / IiIIii11Ii + oOo0O00 + I11iiIi11i1I / Ii + ooOOO
       oOooOO0oo0 = datetime . datetime . strptime (
 "00:00" if 'TimeZone1BeginTime' not in iIIIIiIii else iIIIIiIii [ 'TimeZone1BeginTime' ] , "%H:%M" )
       oo0oOO0O = datetime . datetime . strptime (
 "00:00" if 'TimeZone1BeginTime' not in iIIIIiIii else iIIIIiIii [ 'TimeZone1EndTime' ] , "%H:%M" )
       o0o00 = datetime . datetime . strptime (
 "00:00" if 'TimeZone2BeginTime' not in iIIIIiIii else iIIIIiIii [ 'TimeZone2BeginTime' ] , "%H:%M" )
       i111iI = datetime . datetime . strptime (
 "00:00" if 'TimeZone2BeginTime' not in iIIIIiIii else iIIIIiIii [ 'TimeZone2EndTime' ] , "%H:%M" )
       ii111ii = datetime . datetime . strptime (
 "00:00" if 'TimeZone3BeginTime' not in iIIIIiIii else iIIIIiIii [ 'TimeZone3BeginTime' ] , "%H:%M" )
       ooOOOOO000Ooo = datetime . datetime . strptime (
 "00:00" if 'TimeZone3BeginTime' not in iIIIIiIii else iIIIIiIii [ 'TimeZone3EndTime' ] , "%H:%M" )
       if 14 - 14: Iii1i / IiI11Ii111
       ooo0oOo0Oo0 = 0 if 'NextLinkedTimeProfileID' not in iIIIIiIii else iIIIIiIii [ 'NextLinkedTimeProfileID' ]
       OOOO = 1 if 'HolidayControl' not in iIIIIiIii else iIIIIiIii [ 'HolidayControl' ]
       II1I . append (
 [ I1ii , I11ii1iIIi1 , Ii1IiiI1 , iiIiI1iIIIi , o0oo00O0O00o0 , I11iIiiIi11 , o0ooO0O00 , oOo00oOO00 , i1I11 , i1III ,
 oOooOO0oo0 , oo0oOO0O , o0o00 , i111iI , ii111ii , ooOOOOO000Ooo ,
 ooo0oOo0Oo0 , OOOO ] )
     if OoO00 :
      II1I . sort ( key = itemgetter ( 0 ) )
      wgCommStatusVal . controlsegAll = II1I
      wgCommStatusVal . controlsegCount = len ( II1I )
      wgCommStatusVal . indexOfcontrolseg = - 1
      wgCommStatusVal . totalcontrolseg = wgCommStatusVal . controlsegCount
      wgCommStatusVal . sentcontrolsegIndex = 0
      ooO0O0OO = getcontrolsegCommand ( wgCommStatusVal )
   elif wgCommStatusVal . method == 'UploadHolidayControl' :
    OOO00 = None if "Holiday(OffWork)" not in I1II1I1I1I1I else I1II1I1I1I1I [ "Holiday(OffWork)" ]
    iiiIi = None if "NeedWork" not in I1II1I1I1I1I else I1II1I1I1I1I [ "NeedWork" ]
    O00oo = 0 if "HolidayID" not in I1II1I1I1I1I else I1II1I1I1I1I [ "HolidayID" ]
    ooO0O0OO = None
    if ( OOO00 is None ) and iiiIi is None :
     OoO00 = False
    else :
     II1I = [ ]
     for i1I1IIiII in [ OOO00 , iiiIi ] :
      if i1I1IIiII is OOO00 :
       III11111111i1 = 1
      if i1I1IIiII is iiiIi :
       III11111111i1 = 2
      for iIIIIiIii in i1I1IIiII :
       I11ii1iIIi1 = datetime . datetime . strptime ( "2020-01-01 00:00:00" ,
 "%Y-%m-%d %H:%M:%S" )
       Ii1IiiI1 = datetime . datetime . strptime ( "2099-12-31 23:59:59" ,
 "%Y-%m-%d %H:%M:%S" )
       if "BeginDateTime" in iIIIIiIii :
        try :
         I11ii1iIIi1 = datetime . datetime . strptime ( iIIIIiIii [ 'BeginDateTime' ] , "%Y-%m-%d %H:%M:%S" )
        except Exception as i1Ii :
         pass
         pass
       if "EndDateTime" in iIIIIiIii :
        try :
         Ii1IiiI1 = datetime . datetime . strptime ( iIIIIiIii [ 'EndDateTime' ] , "%Y-%m-%d %H:%M:%S" )
        except Exception as i1Ii :
         pass
         pass
       II1I . append (
 [ III11111111i1 , I11ii1iIIi1 , Ii1IiiI1 ] )
       if 14 - 14: Ii - I11iiIi11i1I / ooo000 % Ii
     if ( OoO00 ) :
      if 72 - 72: Ii % oOo0O00 / ooo000 - oOo0O00
      wgCommStatusVal . controlsegAll = II1I
      wgCommStatusVal . controlsegCount = len ( II1I )
      wgCommStatusVal . indexOfcontrolseg = - 1
      wgCommStatusVal . totalcontrolseg = wgCommStatusVal . controlsegCount
      wgCommStatusVal . sentcontrolsegIndex = 0
      if 100 - 100: I1Ii1I1 - oOo0O00 - IiI11Ii111
      wgCommStatusVal . holidaysNO = O00oo
      ooO0O0OO = self . getHolidayConfigCommand ( wgCommStatusVal )
      if 7 - 7: OooOoo % iI1iII1I1I1i - I11iiIi11i1I . I1Ii1I1 . oOO % OooOoo
  if not ( ooO0O0OO is None ) :
   wgCommStatusVal . paramsIndex = wgCommStatusVal . paramsIndex + 1
   if 51 - 51: iI1iII1I1I1i + I1Ii1I1 . i1I - I1I
  return ooO0O0OO
  if 59 - 59: ooOOO
  if 42 - 42: I1Ii1I1 * Oo * Oo . iI1iII1I1I1i * IiIIii11Ii * i1i1i1111I
  if 68 - 68: I11iiIi11i1I - I1Ii1I1 % oOO - Ii - i1iiIII111 / i1I
 validCommands = [ 'Primit64ByteCommand' , 'RemoteOpenDoor' , 'QueryControllerStatus' , 'AdjustTime' ,
 'AddEditPrivilege' , 'DeletePrivilege' , 'PrivilegeClear' , 'UploadAllPrivileges' , 'UploadAllPrivilegesByZip' , "GetPrivilegeTotal" ,
 "QueryPrivilege" ,
 "GetPrivilegeWithSelectedID" ,
 'DownloadSwipe' , 'ConfirmGotSwipe' ,
 'SetDoorControlMode' ,
 'GetDoorControlParameter' ,
 'GetRecordBuffer' ,
 'GetQRCode' ,
 'GetPrivilege' , 'UploadAllTimeProfiles' , 'ClearTimeProfiles' , 'GetTimeProfiles' , 'ExtendedFunctions' ,
 'FunctionConfig' ,
 'UploadHolidayControl' ,
 'CreateQRCode' ,
 'NormalOpen' , 'Reset' ,
 'SerialPortTransparentTransmission' ,
 'VisitorAdd' , 'VisitorCancel' , 'VisitorClearAll' , 'VisitorConfiguration' ,
 'ExternFunctions' ,
 'end' ]
 if 85 - 85: OooOoo / I1Ii1I1
 if 99 - 99: Ooo0Ooo . oOo0O00 + iI1iII1I1I1i * I1Ii1I1 + OooOoo . I1I
 if 1 - 1: Iii1i + IIiIIiIi11I1 - oOO - IiI11Ii111 . IIiIIiIi11I1
 if 31 - 31: IIiIIiIi11I1 % iI1iII1I1I1i
 if 53 - 53: IiI11Ii111 . Iii1i % oOO / ooOOO
 check_whitespace_times = 0
 if 80 - 80: I1I % I1Ii1I1 . Ii / IiIIii11Ii * OooOoo . Ii
 def contains_whitespace ( self , text ) :
  if 86 - 86: oOo0O00 % i1i1i1111I + Oo . I1Ii1I1 - I1Ii1I1
  return bool ( re . search ( r'\s' , text ) )
  if 87 - 87: IiI11Ii111 % oOO % I1Ii1I1
 def check_whitespace_keys ( self , data ) :
  if 59 - 59: IiIIii11Ii % i1i1i1111I . i1iiIII111 + ooo000 + Ooo0Ooo . oOO
  if 9 - 9: OooOoo - ooOOO . i1iiIII111
  self . check_whitespace_times = self . check_whitespace_times + 1
  if self . check_whitespace_times > 50 :
   return None
  oo0oo0000oO00 = None
  if isinstance ( data , dict ) :
   for OOO000Oo00O , O0o0 in data . items ( ) :
    if 38 - 38: Oo . Iii1i
    if self . contains_whitespace ( OOO000Oo00O ) :
     return OOO000Oo00O
     if 60 - 60: I1I . Ooo0Ooo % Ii - IiIIii11Ii + I1I % Iii1i
    oo0oo0000oO00 = self . check_whitespace_keys ( O0o0 )
    if oo0oo0000oO00 is not None :
     return oo0oo0000oO00
  elif isinstance ( data , list ) :
   for IiII11 in data :
    if 42 - 42: Oo
    oo0oo0000oO00 = self . check_whitespace_keys ( IiII11 )
    if oo0oo0000oO00 is not None :
     return oo0oo0000oO00
  return oo0oo0000oO00
  if 88 - 88: ooo000 + i1I * IiI11Ii111
  if 4 - 4: i1iiIII111 / i1iiIII111
 def render_POST ( self , request ) :
  if 87 - 87: Ii - OooOoo * OooOoo - iI1iII1I1I1i
  try :
   if 69 - 69: Ooo0Ooo - Ii * I11iiIi11i1I
   if 39 - 39: i1iiIII111 * oOO % I1I . i1iiIII111 % IiIIii11Ii
   if 9 - 9: Iii1i + i1iiIII111
   if 49 - 49: I1Ii1I1 % IiI11Ii111 % I1Ii1I1 - Oo % i1iiIII111 + Ii
   if 35 - 35: IIiIIiIi11I1 . IiIIii11Ii / oOo0O00 - I1I
   if 68 - 68: Oo / Ii + I1I
   if 12 - 12: Iii1i % I11iiIi11i1I - I1I / i1iiIII111
   if 62 - 62: oOo0O00 % OooOoo + I11iiIi11i1I . OooOoo * Ii / iI1iII1I1I1i
   if 50 - 50: Oo % oOo0O00 . IiI11Ii111 . i1iiIII111 . Ii - Oo
   try :
    if not wgGlobal . checkwhitelist (
 request . client . host ) :
     if 67 - 67: oOo0O00 * i1I . I1I + I1I + oOo0O00 / ooOOO
     if 69 - 69: Oo - OooOoo + I1Ii1I1
     request . transport . abortConnection ( )
     return NOT_DONE_YET
   except Exception as o0iI1IIi1I1i :
    pass
    if 22 - 22: oOo0O00
    mMonitorInfo . wglog ( "1303" )
    mMonitorInfo . wglog ( o0iI1IIi1I1i )
    if 79 - 79: iI1iII1I1I1i % OooOoo . Iii1i
   O0ooOoO0o0 = wgCommStatus ( )
   self . arrUsers [ request ] = O0ooOoO0o0
   O0ooOoO0o0 . deactivateTime = time . time ( ) + 5 * 60
   if 61 - 61: Oo . Ii - Ooo0Ooo . I1Ii1I1 - IiI11Ii111 * i1I
   if 81 - 81: iI1iII1I1I1i * IiIIii11Ii % i1iiIII111 + oOO / iI1iII1I1I1i . i1I
   if 17 - 17: iI1iII1I1I1i
   IIIII1I11I = dict ( )
   O0ooOoO0o0 . conSN = 0
   O0ooOoO0o0 . paramsIndex = 0
   O0ooOoO0o0 . responseStop = False
   if 13 - 13: iI1iII1I1I1i + i1 - OooOoo / IiI11Ii111
   if 34 - 34: I1Ii1I1 - i1iiIII111 * i1iiIII111
   OooOOoOO0 = False
   if 74 - 74: Oo % ooo000
   if 92 - 92: i1iiIII111
   if 72 - 72: oOo0O00 . iI1iII1I1I1i % i1I - i1 - i1 % oOO
   if 21 - 21: i1i1i1111I - I1I + i1I * Ooo0Ooo
   if 56 - 56: oOO + i1 * i1i1i1111I / i1I * IIiIIiIi11I1
   if 15 - 15: iI1iII1I1I1i % oOO + iI1iII1I1I1i . oOo0O00 / ooo000
   if 9 - 9: IiI11Ii111 . i1iiIII111 - Ii - I1I . OooOoo
   if 75 - 75: OooOoo . OooOoo * oOO - ooo000 + i1I % iI1iII1I1I1i
   if 26 - 26: i1iiIII111 * oOo0O00
   if 73 - 73: Ooo0Ooo + IiIIii11Ii * i1I . IiI11Ii111 . ooo000 % OooOoo
   if 38 - 38: IiIIii11Ii
   if 71 - 71: Iii1i
   if 91 - 91: Oo + Iii1i + Ooo0Ooo / i1I * ooo000
   if 81 - 81: ooo000 * ooo000 - Ooo0Ooo
   if 70 - 70: I1Ii1I1 * IIiIIiIi11I1
   if 18 - 18: ooo000 % IiIIii11Ii
   if 54 - 54: OooOoo + OooOoo
   if len ( request . args ) > 0 :
    for ii1ii in request . args :
     IIIII1I11I [ ii1ii . decode ( 'utf-8' ) ] = request . args [ ii1ii ] [ 0 ] . decode ( 'utf-8' )
     if 2 - 2: Iii1i
     if 19 - 19: Ooo0Ooo - i1i1i1111I / Ooo0Ooo / IiI11Ii111 - IiI11Ii111 - I1Ii1I1
     if 59 - 59: oOO - ooo000 - i1 + Ooo0Ooo / IiI11Ii111
   else :
    if 1 - 1: i1 - I11iiIi11i1I * Ooo0Ooo + i1I % IiIIii11Ii
    iI1Ii1I1ii1 = request . content . read ( )
    if 94 - 94: iI1iII1I1I1i + i1i1i1111I % IiI11Ii111 % i1 . IIiIIiIi11I1
    try :
     if 81 - 81: i1i1i1111I * oOO * oOo0O00 % Ii % oOO + Iii1i
     OO00OOOOOo = iI1Ii1I1ii1 . decode ( "utf-8" )
     if OO00OOOOOo . startswith ( "'" ) or OO00OOOOOo . startswith (
 "\"" ) :
      OO00OOOOOo = OO00OOOOOo [ 1 : - 1 ]
      OO00OOOOOo = OO00OOOOOo . replace ( '%20' , ' ' ) . replace ( '&nbsp' , ' ' ) . replace ( r'\"' , r'"' )
      if 5 - 5: oOo0O00 % i1I * Ii + IIiIIiIi11I1 * I1Ii1I1 % i1I
      if 7 - 7: IiI11Ii111 + oOo0O00 . i1i1i1111I - I11iiIi11i1I / ooOOO . ooOOO
     IIIII1I11I = json . loads ( OO00OOOOOo )
     if 17 - 17: ooOOO + Iii1i + Oo * I1Ii1I1 % i1I
     OooOOoOO0 = True
     self . check_whitespace_times = 0
     IiI1iIi = self . check_whitespace_keys ( IIIII1I11I )
     if IiI1iIi is not None :
      OooOOoOO0 = False
      try :
       if 68 - 68: i1iiIII111
       mMonitorInfo . wglog ( "??????????????????? 1304A HTTPError" )
       mMonitorInfo . wglog ( iI1Ii1I1ii1 )
       try :
        if 11 - 11: OooOoo % IIiIIiIi11I1
        if 97 - 97: i1 - iI1iII1I1I1i * I1Ii1I1 * I1I
        if 74 - 74: Ii + ooOOO * Ii . iI1iII1I1I1i / IIiIIiIi11I1 - oOo0O00
        O0ooOoO0o0 . errMessage = (
 { "jsonrpc" : "2.0" , "error" : { "code" : - 62700 , "message" : "{}---{}" . format ( IiI1iIi ,
 "含有空格(作为键值,禁止包含空格), 请纠正" ) ,
 "ProblemSource" : " 请排查: 空格" } ,
 "id" : None } )
       except Exception as o00OOOo0 :
        pass
        pass
       II1 = deferLater ( reactor , 0.01 , lambda : request )
       II1 . addCallback ( self . _responseError )
       return NOT_DONE_YET
      except Exception as iI11 :
       if 56 - 56: oOo0O00
       pass
       mMonitorInfo . wglog ( "1301A" )
       mMonitorInfo . wglog ( iI11 )
    except Exception as OO00oo00OO00 :
     pass
     if 35 - 35: ooOOO + ooOOO . i1I
     if 51 - 51: i1 * i1I * I11iiIi11i1I / i1iiIII111
     if 87 - 87: i1iiIII111 / Iii1i % Iii1i * Iii1i . Oo - I11iiIi11i1I
     if 14 - 14: IiIIii11Ii - oOo0O00 / I1I + Iii1i . i1i1i1111I % Ii
     try :
      from urllib . parse import parse_qs
      if 77 - 77: IiI11Ii111 / Oo * Oo * IiI11Ii111 . ooo000 / i1I
      iiIII1i1III11 = parse_qs ( iI1Ii1I1ii1 . decode ( 'utf-8' ) )
      for ii1ii in iiIII1i1III11 :
       IIIII1I11I [ ii1ii ] = iiIII1i1III11 [ ii1ii ] [ 0 ]
     except Exception as OoOo :
      pass
      if 49 - 49: Ii + ooOOO + iI1iII1I1I1i / i1i1i1111I
      pass
      if 63 - 63: ooo000 % I1Ii1I1
      if 83 - 83: OooOoo . Ooo0Ooo % IiI11Ii111 / Oo
      if 57 - 57: Oo + i1i1i1111I . i1I . ooOOO * Iii1i - IIiIIiIi11I1
   OoO00 = True
   if 20 - 20: Iii1i * ooo000 . OooOoo + i1iiIII111 * i1I - Iii1i
   if 66 - 66: IIiIIiIi11I1 - ooo000 - i1i1i1111I * i1 % ooo000 . IIiIIiIi11I1
   I1IIi11 = True
   if not ( ( "jsonrpc" in IIIII1I11I ) and ( "method" in IIIII1I11I ) and ( "id" in IIIII1I11I ) ) :
    OoO00 = False
   elif not ( "params" in IIIII1I11I ) :
    if 12 - 12: i1iiIII111 % iI1iII1I1I1i . oOo0O00
    if 83 - 83: oOO / Ii
    if 50 - 50: oOo0O00 / ooo000 * IiIIii11Ii . i1i1i1111I - iI1iII1I1I1i * I1I
    if IIIII1I11I [ 'method' ] not in [ 'GetRecordBuffer' , 'GetQRCode' ,
 'VisitorClearAll' ,
 'ExternFunctions' ] :
     OoO00 = False
    else :
     I1IIi11 = False
     if 18 - 18: I1I
     if 4 - 4: i1 % ooo000 - oOO . oOo0O00 * oOO - iI1iII1I1I1i
   elif IIIII1I11I [ 'jsonrpc' ] != '2.0' :
    OoO00 = False
   elif not ( IIIII1I11I [ 'method' ] in self . validCommands ) :
    OoO00 = False
   elif IIIII1I11I [ 'id' ] is None :
    OoO00 = False
   elif IIIII1I11I [ 'params' ] is None :
    OoO00 = False
    if 3 - 3: i1iiIII111
    if 8 - 8: Ii * Oo - I1I
   if OoO00 :
    if 84 - 84: iI1iII1I1I1i % oOO * i1I / i1i1i1111I / OooOoo . IIiIIiIi11I1
    O0ooOoO0o0 . rpcID = IIIII1I11I [ 'id' ]
    O0ooOoO0o0 . method = IIIII1I11I [ 'method' ]
    if 84 - 84: IIiIIiIi11I1
    if IIIII1I11I [ 'method' ] in [ 'VisitorAdd' , 'VisitorCancel' , 'VisitorClearAll' ,
 'VisitorConfiguration' ] :
     O0ooOoO0o0 . reset ( )
     O0ooOoO0o0 . errMessage = self . dealvisitorInfo ( O0ooOoO0o0 . rpcID ,
 IIIII1I11I )
     II1 = deferLater ( reactor , 0.01 , lambda : request )
     II1 . addCallback ( self . _responseError )
     return NOT_DONE_YET
    if IIIII1I11I [ 'method' ] in [ 'ExternFunctions' ] :
     O0ooOoO0o0 . reset ( )
     O0ooOoO0o0 . errMessage = self . dealexternfunc ( O0ooOoO0o0 . rpcID ,
 IIIII1I11I )
     II1 = deferLater ( reactor , 0.01 , lambda : request )
     II1 . addCallback ( self . _responseError )
     return NOT_DONE_YET
    I1II1I1I1I1I = None
    if I1IIi11 :
     if 80 - 80: i1
     i1iI = IIIII1I11I [ 'params' ]
     i1OO0O0Oo00 = json . dumps ( i1iI , ensure_ascii = False )
     if 13 - 13: I1Ii1I1 % i1i1i1111I % Oo . IIiIIiIi11I1
     O0ooOoO0o0 . reset ( )
     if 77 - 77: i1i1i1111I / Ooo0Ooo / ooo000 + Oo + i1I
     if OooOOoOO0 :
      if 70 - 70: I1I + Ii
      O0ooOoO0o0 . paramsCmd = json . JSONDecoder ( ) . decode ( i1OO0O0Oo00 )
      I1II1I1I1I1I = ( json . JSONDecoder ( ) . decode ( i1OO0O0Oo00 ) ) [ 0 ]
     else :
      if 76 - 76: i1i1i1111I + Oo
      O0ooOoO0o0 . paramsCmd = json . JSONDecoder ( ) . decode ( json . JSONDecoder ( ) . decode ( i1OO0O0Oo00 ) )
      I1II1I1I1I1I = json . JSONDecoder ( ) . decode ( json . JSONDecoder ( ) . decode ( i1OO0O0Oo00 ) ) [ 0 ]
     if 'ControllerSN' not in I1II1I1I1I1I :
      OoO00 = False
      if 36 - 36: I1Ii1I1 - IiIIii11Ii
      if IIIII1I11I [ 'method' ] == "CreateQRCode" :
       if 71 - 71: i1 - i1I
       if 6 - 6: IiI11Ii111 . ooo000
       O0ooOoO0o0 . errMessage = self . createNewQR ( I1II1I1I1I1I , O0ooOoO0o0 ,
 O0ooOoO0o0 . rpcID )
       II1 = deferLater ( reactor , 0.01 , lambda : request )
       II1 . addCallback ( self . _responseError )
       return NOT_DONE_YET
       if 100 - 100: IIiIIiIi11I1 . i1i1i1111I
       if 1 - 1: I1Ii1I1
       if 12 - 12: i1I * Ooo0Ooo + IIiIIiIi11I1 * OooOoo * OooOoo / ooOOO
       if 67 - 67: i1 - IiI11Ii111 / Ii * IiI11Ii111
       if 24 - 24: IiI11Ii111 - oOo0O00 . Ooo0Ooo + oOO . I1I / Oo
       if 68 - 68: IiI11Ii111
     else :
      if 47 - 47: i1 % I1I - Ii + Oo / OooOoo
      O0ooOoO0o0 . conSN = I1II1I1I1I1I [ 'ControllerSN' ]
      #print(2795,"web ControllerSN:",O0ooOoO0o0.conSN,WGRsa . invalidCon,WGRsa . lowversionCon)
      #if O0ooOoO0o0 . conSN in WGRsa . invalidCon and False : # tor add not check SN or version 
      if O0ooOoO0o0 . conSN in WGRsa . invalidCon:
       if O0ooOoO0o0 . conSN in WGRsa . lowversionCon :
        II1 = deferLater ( reactor , 0.01 , lambda : request )
        II1 . addCallback ( self . _responselowversionCon )
        return NOT_DONE_YET
       else :
        II1 = deferLater ( reactor , 0.01 , lambda : request )
        II1 . addCallback ( self . _responseInvalidProd )
        return NOT_DONE_YET
    if not ( webpwd is None ) :
     if 88 - 88: I1Ii1I1 - Ii / IiIIii11Ii . oOo0O00
     if 27 - 27: i1iiIII111 + iI1iII1I1I1i % Oo . Ii
     if 69 - 69: Iii1i / IIiIIiIi11I1
     if 66 - 66: i1i1i1111I
     if 31 - 31: i1I - i1iiIII111 % I1I - i1iiIII111 * Oo / i1iiIII111
     if 'webpwd' not in IIIII1I11I :
      OoO00 = False
      if 30 - 30: i1
     elif not ( webpwd == IIIII1I11I [ 'webpwd' ] ) :
      if 95 - 95: ooo000 / i1i1i1111I / i1I - IIiIIiIi11I1
      OoO00 = False
   if OoO00 :
    if 7 - 7: I1I / iI1iII1I1I1i % ooo000 / IiIIii11Ii
    if 18 - 18: I1I * IiIIii11Ii * I1I + i1iiIII111
    if 17 - 17: i1I
    if O0ooOoO0o0 . comm is None :
     if 8 - 8: Oo / iI1iII1I1I1i - Ooo0Ooo
     O0ooOoO0o0 . comm = wgConRPC ( )
    OoOOOOO = O0ooOoO0o0 . comm . getNewXid ( )
    if 22 - 22: oOo0O00 / I1Ii1I1 % IiI11Ii111
    ooO0O0OO = self . dealParams ( request , O0ooOoO0o0 )
    if 22 - 22: i1 % Ooo0Ooo . IIiIIiIi11I1 % i1I / IIiIIiIi11I1
    if 60 - 60: Ooo0Ooo . i1 * i1
    if 42 - 42: i1 % OooOoo % Iii1i % Ooo0Ooo
    if ooO0O0OO is None :
     OoO00 = False
    if OoO00 :
     if 6 - 6: IIiIIiIi11I1
     if O0ooOoO0o0 . comm is None :
      if 94 - 94: Ooo0Ooo . ooo000 % Oo - IIiIIiIi11I1 - i1
      O0ooOoO0o0 . comm = wgConRPC ( )
      if 11 - 11: Ooo0Ooo . OooOoo / oOo0O00 + i1i1i1111I / Iii1i
      if 62 - 62: I1Ii1I1 + iI1iII1I1I1i * i1I % iI1iII1I1I1i . OooOoo - ooo000
      if 24 - 24: iI1iII1I1I1i * Iii1i * i1i1i1111I
      if 50 - 50: I11iiIi11i1I + oOo0O00 . ooOOO - IiI11Ii111 * i1I % I1I
      if 88 - 88: IiI11Ii111
     O0ooOoO0o0 . lastCommandByte = bytes ( ooO0O0OO )
     O0ooOoO0o0 . comm . run ( O0ooOoO0o0 . lastCommandByte )
     if 43 - 43: I11iiIi11i1I . IiIIii11Ii * Oo . IiIIii11Ii - IiI11Ii111 - Ii
     if 47 - 47: oOO / i1i1i1111I * oOO
     if 91 - 91: i1iiIII111 / i1
     if 70 - 70: IIiIIiIi11I1
     O0ooOoO0o0 . tryMaxTimesCount = wgGlobal . commTimeout10ms
     II1 = deferLater ( reactor , 0.01 , lambda : request )
     II1 . addCallback ( self . _delayedRender )
     II1 . addErrback ( self . _responseFailed , II1 )
     if 95 - 95: I1I * i1 * IiIIii11Ii + I11iiIi11i1I + Ooo0Ooo
     if 36 - 36: i1i1i1111I
     request . notifyFinish ( ) . addErrback ( self . _responseFailed , II1 ,
 request )
     return NOT_DONE_YET
     if 48 - 48: IIiIIiIi11I1 - I11iiIi11i1I % Oo
   if OoO00 :
    if 61 - 61: oOO % iI1iII1I1I1i + IiIIii11Ii % i1i1i1111I * iI1iII1I1I1i / i1i1i1111I
    pass
   else :
    if 11 - 11: oOo0O00 / Oo . ooOOO / Oo
    if 90 - 90: OooOoo - I1I
    if 67 - 67: oOo0O00 . oOO - IIiIIiIi11I1 / Ooo0Ooo + Iii1i - oOo0O00
    if 25 - 25: Iii1i
    II1 = deferLater ( reactor , 0.01 , lambda : request )
    II1 . addCallback ( self . _responseError )
    return NOT_DONE_YET
    if 30 - 30: i1iiIII111 * i1I - i1iiIII111 + i1I - I11iiIi11i1I
    if 71 - 71: oOo0O00 - OooOoo % I1Ii1I1 + ooOOO
  except Exception as i1Ii :
   pass
   try :
    if 30 - 30: oOo0O00 + OooOoo . oOo0O00 + iI1iII1I1I1i
    mMonitorInfo . wglog ( "??????????????????? 1304 HTTPError" )
    if 22 - 22: oOO / I1Ii1I1 + OooOoo / i1 / Oo
    if 6 - 6: OooOoo % ooOOO - IiIIii11Ii
    if 24 - 24: Ii % i1iiIII111
    if 45 - 45: iI1iII1I1I1i + oOO
    mMonitorInfo . wglog ( i1Ii )
    if 21 - 21: Oo + ooo000 . OooOoo - i1iiIII111 - OooOoo
    if 1 - 1: I11iiIi11i1I % oOo0O00 + oOo0O00 - OooOoo % iI1iII1I1I1i % i1iiIII111
    if 89 - 89: IIiIIiIi11I1
    if 6 - 6: oOO * Oo
    if 40 - 40: ooo000
    if 80 - 80: IiIIii11Ii - i1i1i1111I
    O0ooOoO0o0 . errMessage = (
 { "jsonrpc" : "2.0" , "error" : { "code" : - 62700 , "message" : "Unknown reason render_POST" ,
 "ProblemSource" : "异常 请排查: 空格;禁用全角字符; 指令中参数值为数字的, 请按指令要求填写, 不要加引号变成字符串 (指令要求见webapi开发指南);" } ,
 "id" : None } )
    try :
     if 42 - 42: IiI11Ii111
     if 83 - 83: I11iiIi11i1I % i1
     if 99 - 99: Iii1i / oOO . iI1iII1I1I1i
     O0ooOoO0o0 . errMessage = (
 { "jsonrpc" : "2.0" , "error" : { "code" : - 62700 , "message" : i1Ii . args [ 0 ] ,
 "ProblemSource" : i1Ii . doc + " 请排查: 空格;禁用全角字符; 指令中参数值为数字的, 请按指令要求填写, 不要加引号变成字符串 (指令要求见webapi开发指南);" } ,
 "id" : None } )
     mMonitorInfo . wglog ( i1Ii . doc )
    except Exception as o00OOOo0 :
     pass
     pass
    II1 = deferLater ( reactor , 0.01 , lambda : request )
    II1 . addCallback ( self . _responseError )
    return NOT_DONE_YET
   except Exception as iI11 :
    if 87 - 87: I11iiIi11i1I . I1I - i1iiIII111 - IiI11Ii111 % Ii % IiIIii11Ii
    pass
    mMonitorInfo . wglog ( "1301" )
    mMonitorInfo . wglog ( iI11 )
    if 51 - 51: Ooo0Ooo * IiIIii11Ii
    if 50 - 50: oOo0O00 . IiIIii11Ii + oOo0O00
    if 58 - 58: I1I . iI1iII1I1I1i * Ooo0Ooo * oOo0O00 - I1Ii1I1
    if 94 - 94: Ooo0Ooo * i1I / i1i1i1111I % OooOoo
    if 27 - 27: I11iiIi11i1I - i1i1i1111I + i1I
 def render_GET ( self , request ) :
  if 97 - 97: Iii1i . ooOOO - I1Ii1I1 - oOO
  try :
   if not wgGlobal . checkwhitelist ( request . client . host ) :
    request . transport . abortConnection ( )
    return None
   if request . uri == b'/favicon.ico' and wgAppConfig . htmlIconExisted :
    if 60 - 60: OooOoo % I1Ii1I1 / oOo0O00 - IIiIIiIi11I1 % oOo0O00 . i1I
    if 39 - 39: iI1iII1I1I1i % Iii1i / OooOoo . ooOOO
    O00 = open ( 'favicon.ico' , 'rb' )
    OO00 = O00 . read ( )
    O00 . close ( )
    return OO00
    if 32 - 32: Oo
   if wgAppConfig . htmlDirExisted :
    if request . uri == b'/' :
     if 98 - 98: i1i1i1111I - IiIIii11Ii % i1I
     if 62 - 62: ooOOO - IIiIIiIi11I1 * Oo * I11iiIi11i1I + i1I
     O00 = open ( "./index.html" , 'rb' )
     OO00 = O00 . read ( )
     O00 . close ( )
     return OO00
     if 3 - 3: i1I / OooOoo . i1iiIII111
    else :
     if 60 - 60: IiIIii11Ii / Ii / IiIIii11Ii + IiIIii11Ii - oOo0O00 . oOo0O00
     O00 = open ( "./htmlZone" + bytes . decode ( request . uri ) , 'rb' )
     OO00 = O00 . read ( )
     O00 . close ( )
     return OO00
     if 68 - 68: I11iiIi11i1I . I1Ii1I1 / IiI11Ii111 . oOO / i1iiIII111 + oOo0O00
  except Exception as iI11 :
   if 35 - 35: IiIIii11Ii * oOO . IiIIii11Ii % Iii1i / I11iiIi11i1I / oOo0O00
   pass
   mMonitorInfo . wglog ( "1302" )
   mMonitorInfo . wglog ( iI11 )
   if 48 - 48: i1iiIII111 - Oo / OooOoo / I11iiIi11i1I
  return bytes ( "File Not Found" , encoding = 'utf8' )
  if 29 - 29: IiI11Ii111 % I11iiIi11i1I
 def render_OPTIONS ( self , request ) :
  OO00 = """wiegand.com 微耕门禁控制器"""
  request . responseHeaders . addRawHeader ( b"Access-Control-Allow-Origin" , b"*" )
  request . responseHeaders . addRawHeader ( b"Access-Control-Allow-Method" ,
 b"POST, GET, OPTIONS" )
  request . responseHeaders . addRawHeader ( b"Access-Control-Allow-Headers" , b"Content-Type" )
  return bytes ( OO00 , encoding = 'utf8' )
  if 69 - 69: Oo % iI1iII1I1I1i - Oo . Iii1i / IiIIii11Ii - oOo0O00
 def createNewQR ( self , cmd , wgCommStatusVal , cmdid ) :
  o00Oo0Oo0 = ""
  if 16 - 16: OooOoo / i1
  if 40 - 40: OooOoo / i1i1i1111I
  I1i1 = datetime . datetime . now ( )
  if o00Oo0Oo0 == "" and datetime . datetime . strptime ( cmd [ "EndDateTime" ] , "%Y-%m-%d %H:%M:%S" ) < I1i1 :
   o00Oo0Oo0 = "EndDateTime is out of date."
  if o00Oo0Oo0 == "" and datetime . datetime . strptime ( cmd [ "EndDateTime" ] , "%Y-%m-%d %H:%M:%S" ) > (
 I1i1 + datetime . timedelta ( days = 366 ) ) :
   o00Oo0Oo0 = "The validity period cannot exceed one year."
   if 55 - 55: i1i1i1111I . IIiIIiIi11I1 . Ii - Oo / I11iiIi11i1I . i1I
   if 8 - 8: ooOOO . i1i1i1111I . Iii1i + Oo
   if 16 - 16: i1I / I1Ii1I1 / IiIIii11Ii * i1i1i1111I . OooOoo
  Oo000o0 = b'\x77\x69\x65\x67\x61\x6e\x64\x32\x30\x31\x37\x30\x34\x32\x37\x57'
  if o00Oo0Oo0 == "" and "QRCodePassword" in cmd and len ( cmd [ 'QRCodePassword' ] ) > 0 :
   if 73 - 73: Oo
   Oo000o0 = bytes ( cmd [ 'QRCodePassword' ] , encoding = "utf8" )
   if len ( Oo000o0 ) > 16 or len ( Oo000o0 ) < 1 :
    o00Oo0Oo0 = 'QRCodePassword length must be not larger than 16'
   elif len ( Oo000o0 ) < 16 :
    iiIi1i1ii11II = [ 0x0 , 0x0 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ]
    IiiIIIi1iIiI = len ( Oo000o0 )
    iiIi1i1ii11II [ 0 : IiiIIIi1iIiI ] = Oo000o0 [ 0 : IiiIIIi1iIiI ]
    Oo000o0 = bytes ( iiIi1i1ii11II )
    if 16 - 16: I11iiIi11i1I . IIiIIiIi11I1 / oOo0O00 + oOO
  if o00Oo0Oo0 != "" :
   iIiIII1 = ( {
 "jsonrpc" : "2.0" ,
 "result" : {
 "success" : False ,
 "msg" : o00Oo0Oo0 ,
   "code" : 0 ,
 "CardNO" : cmd [ "CardNO" ] ,
 "EndDateTime" : cmd [ "EndDateTime" ]
 } ,
 "id" : cmdid
   } )
   return iIiIII1
   if 95 - 95: iI1iII1I1I1i * oOO / Ooo0Ooo
  OoO0O = CryptSM4 ( )
  OoO0O . set_key ( Oo000o0 , SM4_ENCRYPT )
  iI1iII111iii = [ 0 ] * 16
  iI1iII111iii [ 15 ] = 2
  if 51 - 51: i1I * I1Ii1I1 . IiIIii11Ii . I1I
  if 44 - 44: ooo000 % Oo
  if 30 - 30: IIiIIiIi11I1 * i1I + ooOOO % ooo000
  O0OO0OoOooOO = WGTools . getYMD ( I1i1 . year , I1i1 . month , I1i1 . day )
  oooo0ooO0ooO = 0
  if 'BeginDateTime' in cmd :
   o00oo0 = datetime . datetime . strptime ( cmd [ "BeginDateTime" ] , "%Y-%m-%d %H:%M:%S" )
   O0OO0OoOooOO = WGTools . getYMD ( o00oo0 . year , o00oo0 . month , o00oo0 . day )
   oooo0ooO0ooO = WGTools . getHMS ( o00oo0 . hour , o00oo0 . minute , o00oo0 . second )
  iI1iII111iii [ 8 ] = ( O0OO0OoOooOO & 0xff )
  iI1iII111iii [ 9 ] = ( ( O0OO0OoOooOO >> 8 ) & 0xff )
  iI1iII111iii [ 10 ] = ( ( oooo0ooO0ooO >> 8 ) & 0xff )
  iI1iII111iii [ 11 ] = ( oooo0ooO0ooO & 0xE0 )
  OO0OO = datetime . datetime . strptime ( cmd [ "EndDateTime" ] , "%Y-%m-%d %H:%M:%S" )
  if 65 - 65: i1iiIII111 % oOO % Iii1i
  O0OO0OoOooOO = WGTools . getYMD ( OO0OO . year , OO0OO . month , OO0OO . day )
  oooo0ooO0ooO = WGTools . getHMS ( OO0OO . hour , OO0OO . minute , OO0OO . second )
  iI1iII111iii [ 11 ] = ( iI1iII111iii [ 11 ] + ( ( oooo0ooO0ooO & 0xE0 ) >> 4 ) )
  iI1iII111iii [ 12 ] = ( O0OO0OoOooOO & 0xff )
  iI1iII111iii [ 13 ] = ( ( O0OO0OoOooOO >> 8 ) & 0xff )
  iI1iII111iii [ 14 ] = ( ( oooo0ooO0ooO >> 8 ) & 0xff )
  if ( oooo0ooO0ooO & 0xE0 ) == 0xE0 :
   iI1iII111iii [ 14 ] = iI1iII111iii [ 14 ] | 1
  OOOOo000 = cmd [ "CardNO" ]
  if OOOOo000 > 0 :
   iI1iII111iii [ 0 ] = ( OOOOo000 & 0xff )
   iI1iII111iii [ 1 ] = ( ( OOOOo000 >> 8 ) & 0xff )
   iI1iII111iii [ 2 ] = ( ( OOOOo000 >> 16 ) & 0xff )
   iI1iII111iii [ 3 ] = ( ( OOOOo000 >> 24 ) & 0xff )
   iI1iII111iii [ 4 ] = ( ( OOOOo000 >> 32 ) & 0xff )
   iI1iII111iii [ 5 ] = ( ( OOOOo000 >> 40 ) & 0xff )
   iI1iII111iii [ 6 ] = ( ( OOOOo000 >> 48 ) & 0xff )
   iI1iII111iii [ 7 ] = ( ( OOOOo000 >> 56 ) & 0xff )
   if 98 - 98: Ooo0Ooo
  IIIIIiii1 = OoO0O . crypt_ecb ( iI1iII111iii )
  OO00 = '' . join ( [ '%02X' % i for i in IIIIIiii1 ] )
  oOoO0OOo0 = (
 {
 "jsonrpc" : "2.0" ,
 "result" : {
 "success" : True ,
 "msg" : "run success OK" ,
 "code" : 1 ,
 "CardNO" : OOOOo000 ,
 "EndDateTime" : cmd [ "EndDateTime" ] ,
 "QRCodeInformation" : OO00
 } ,
 "id" : cmdid
  } )
  return oOoO0OOo0
  if 87 - 87: oOO * oOO * IIiIIiIi11I1 % IIiIIiIi11I1
  if 72 - 72: Ii % ooo000
 def dealvisitorInfo ( self , cmdid , param ) :
  if 34 - 34: ooo000 % IiIIii11Ii % i1iiIII111 + Ii
  if 4 - 4: OooOoo . IiIIii11Ii + i1I * i1iiIII111 . ooo000
  if 13 - 13: IiIIii11Ii + IiIIii11Ii - i1 . i1
  if 31 - 31: i1I + i1i1i1111I . Oo + I1Ii1I1 + oOO . i1iiIII111
  if wgGlobal . visitorDB is None :
   if 5 - 5: Ooo0Ooo * I11iiIi11i1I % ooOOO - Iii1i
   if 90 - 90: Iii1i % ooo000 + ooo000 % i1iiIII111
   wgGlobal . visitorDB = TinyDB ( 'vistors.json' )
   if 74 - 74: IIiIIiIi11I1
  if param [ 'method' ] == 'VisitorAdd' :
   return self . dealvisitorInfoAdd ( cmdid , param )
  if param [ 'method' ] == 'VisitorCancel' :
   return self . dealvisitorInfoDel ( cmdid , param )
  if param [ 'method' ] == 'VisitorClearAll' :
   return self . dealvisitorInfoClear ( cmdid , param )
  if param [ 'method' ] == 'VisitorConfiguration' :
   return self . dealvisitorInfoSetup ( cmdid , param )
   if 13 - 13: I1I * IIiIIiIi11I1 + i1iiIII111 % IiI11Ii111 / IiIIii11Ii + Ooo0Ooo
   if 26 - 26: i1i1i1111I * I1I % ooOOO + Ii
 def dealvisitorInfoAdd ( self , cmdid , param ) :
  if 39 - 39: i1 - i1i1i1111I % i1I * i1I . i1iiIII111
  if 35 - 35: i1I
  if 68 - 68: I1I - i1i1i1111I + oOo0O00 * I11iiIi11i1I
  i1iI = param [ 'params' ]
  i1OO0O0Oo00 = json . dumps ( i1iI , ensure_ascii = False )
  if 39 - 39: oOO * I1I + ooo000 - ooOOO
  I1II1I1I1I1I = ( json . JSONDecoder ( ) . decode ( i1OO0O0Oo00 ) ) [ 0 ]
  o00Oo0Oo0 = ""
  I1i1 = datetime . datetime . now ( )
  if o00Oo0Oo0 == "" and datetime . datetime . strptime ( I1II1I1I1I1I [ "End" ] , "%Y-%m-%d %H:%M:%S" ) < I1i1 :
   o00Oo0Oo0 = "EndDateTime is out of date."
  if o00Oo0Oo0 == "" and datetime . datetime . strptime ( I1II1I1I1I1I [ "End" ] , "%Y-%m-%d %H:%M:%S" ) > (
 I1i1 + datetime . timedelta ( days = 366 ) ) :
   o00Oo0Oo0 = "The validity period cannot exceed one year."
  if o00Oo0Oo0 != "" :
   iIiIII1 = ( {
 "jsonrpc" : "2.0" ,
 "result" : {
 "success" : False ,
 "msg" : o00Oo0Oo0 ,
   "code" : 0 ,
 } ,
 "id" : cmdid
   } )
   return iIiIII1
   if 80 - 80: oOO - Iii1i / I11iiIi11i1I * i1I / IIiIIiIi11I1
   if 28 - 28: iI1iII1I1I1i * oOO + Ooo0Ooo % Ii % I1I % IiIIii11Ii
   if 60 - 60: OooOoo / oOo0O00
   if 56 - 56: i1i1i1111I + I1I * ooOOO - oOo0O00
  I1iIiiiiiiII = wgGlobal . visitorDB
  O0oooOoo = Query ( )
  if 34 - 34: oOO * Ii / IIiIIiIi11I1
  iI1 = I1iIiiiiiiII . search (
 ( O0oooOoo [ "CardNO" ] == I1II1I1I1I1I [ "CardNO" ] ) & ( O0oooOoo [ "Begin" ] == I1II1I1I1I1I [ "Begin" ] ) & ( O0oooOoo [ "End" ] == I1II1I1I1I1I [ "End" ] ) )
  if 39 - 39: Ooo0Ooo
  if ( iI1 is not None ) and ( iI1 != [ ] ) :
   o00Oo0Oo0 = "VisitorExisted"
   iIiIII1 = ( {
 "jsonrpc" : "2.0" ,
 "result" : {
 "success" : False ,
 "msg" : o00Oo0Oo0 ,
   "code" : 0 ,
 } ,
 "id" : cmdid
   } )
   return iIiIII1
  wgGlobal . visitorDB . insert ( I1II1I1I1I1I )
  if not wgGlobal . visitorDBIsEnabled :
   wgGlobal . visitorDBIsEnabled = True
   if 47 - 47: i1i1i1111I * OooOoo - Oo / I11iiIi11i1I % I11iiIi11i1I . i1I
  OOOOo000 = I1II1I1I1I1I [ "CardNO" ]
  if 100 - 100: IIiIIiIi11I1 + i1 . Oo % i1iiIII111 + i1I
  if 95 - 95: i1 * I1I - Oo / I1Ii1I1
  oOoO0OOo0 = (
 {
 "jsonrpc" : "2.0" ,
 "result" : {
 "success" : True ,
 "msg" : "run success OK" ,
 "code" : 1 ,
 "CardNO" : OOOOo000 ,
 } ,
 "id" : cmdid
  } )
  return oOoO0OOo0
  if 28 - 28: Ooo0Ooo - i1I + Ii
 def dealvisitorInfoDel ( self , cmdid , param ) :
  i1iI = param [ 'params' ]
  i1OO0O0Oo00 = json . dumps ( i1iI , ensure_ascii = False )
  if 63 - 63: Oo + oOO + IIiIIiIi11I1 - i1 * ooOOO
  I1II1I1I1I1I = ( json . JSONDecoder ( ) . decode ( i1OO0O0Oo00 ) ) [ 0 ]
  I1iIiiiiiiII = wgGlobal . visitorDB
  O0oooOoo = Query ( )
  if 19 - 19: IiIIii11Ii - Iii1i + IiI11Ii111
  iI1 = I1iIiiiiiiII . search (
 ( O0oooOoo [ "CardNO" ] == I1II1I1I1I1I [ "CardNO" ] ) )
  if 5 - 5: Ii * i1 * oOO + oOo0O00 - IiIIii11Ii * Oo
  if not ( ( iI1 is not None ) and ( iI1 != [ ] ) ) :
   o00Oo0Oo0 = "VisitorNonexisted"
   iIiIII1 = ( {
 "jsonrpc" : "2.0" ,
 "result" : {
 "success" : False ,
 "msg" : o00Oo0Oo0 ,
   "code" : 0 ,
 } ,
 "id" : cmdid
   } )
   return iIiIII1
  wgGlobal . visitorDB . remove ( O0oooOoo [ "CardNO" ] == I1II1I1I1I1I [ "CardNO" ] )
  if 69 - 69: ooo000 - Iii1i
  if 51 - 51: i1i1i1111I + oOo0O00 / I1I
  if 21 - 21: i1iiIII111 * Ooo0Ooo * ooOOO . i1i1i1111I
  if 100 - 100: Ooo0Ooo - Ooo0Ooo + I1Ii1I1 . ooOOO
  oOoO0OOo0 = (
 {
 "jsonrpc" : "2.0" ,
 "result" : {
 "success" : True ,
 "msg" : "run success OK" ,
 "code" : 1 ,

  } ,
 "id" : cmdid
  } )
  return oOoO0OOo0
  if 65 - 65: IiIIii11Ii
 def dealvisitorInfoClear ( self , cmdid , param ) :
  I1iIiiiiiiII = wgGlobal . visitorDB
  if 54 - 54: oOO * i1iiIII111 * Iii1i - I1Ii1I1 . iI1iII1I1I1i
  if 83 - 83: ooo000 . I1I
  if 81 - 81: i1I + Oo . I1Ii1I1
  if 32 - 32: OooOoo * Ooo0Ooo % iI1iII1I1I1i + OooOoo - ooOOO
  if 23 - 23: i1iiIII111 % I1I + Ooo0Ooo . I1Ii1I1 + ooo000 - i1I
  if 29 - 29: Iii1i
  if 72 - 72: i1 % iI1iII1I1I1i . ooOOO / I1Ii1I1 * ooo000 . IiI11Ii111
  if 55 - 55: OooOoo + IiIIii11Ii . i1I / Iii1i . I11iiIi11i1I
  if 56 - 56: IIiIIiIi11I1 * i1 . I1I * I1I
  if 35 - 35: IIiIIiIi11I1 * OooOoo - Ooo0Ooo
  if 27 - 27: oOo0O00 / I1I * I1Ii1I1 - OooOoo - Iii1i
  if 38 - 38: IiI11Ii111 / i1 - IiIIii11Ii
  if 75 - 75: iI1iII1I1I1i * Iii1i . OooOoo - ooo000 + I1I * ooo000
  if 91 - 91: IiI11Ii111 * i1i1i1111I + oOO . Ii
  if 7 - 7: IIiIIiIi11I1 / IiI11Ii111 + IiI11Ii111
  if 91 - 91: Iii1i . I11iiIi11i1I + ooo000 % ooo000 + IiIIii11Ii * OooOoo
  if 72 - 72: i1I
  if 23 - 23: I11iiIi11i1I / i1iiIII111 - iI1iII1I1I1i
  I1iIiiiiiiII . truncate ( )
  if wgGlobal . visitorDBIsEnabled :
   wgGlobal . visitorDBIsEnabled = False
   if 17 - 17: i1iiIII111
   if 91 - 91: OooOoo - Oo + Ii + IIiIIiIi11I1 / ooOOO
   if 96 - 96: oOo0O00 - IiI11Ii111 + ooOOO
  oOoO0OOo0 = (
 {
 "jsonrpc" : "2.0" ,
 "result" : {
 "success" : True ,
 "msg" : "run success OK" ,
 "code" : 1 ,

  } ,
 "id" : cmdid
  } )
  return oOoO0OOo0
  if 67 - 67: I1Ii1I1 - IIiIIiIi11I1 + OooOoo
 def dealvisitorInfoSetup ( self , cmdid , param ) :
  i1iI = param [ 'params' ]
  i1OO0O0Oo00 = json . dumps ( i1iI , ensure_ascii = False )
  if 72 - 72: iI1iII1I1I1i * I1I . Ii / I1Ii1I1 / IIiIIiIi11I1 . ooOOO
  if 21 - 21: Ooo0Ooo - IIiIIiIi11I1 . iI1iII1I1I1i . oOO + iI1iII1I1I1i - IIiIIiIi11I1
  I1II1I1I1I1I = ( json . JSONDecoder ( ) . decode ( i1OO0O0Oo00 ) ) [ 0 ]
  I1iIiiiiiiII = wgGlobal . visitorDB
  O0oooOoo = Query ( )
  if 15 - 15: Oo / i1i1i1111I + oOo0O00 / I1Ii1I1 / I11iiIi11i1I * ooOOO
  iI1 = I1iIiiiiiiII . search (
 ( O0oooOoo [ "Description" ] == I1II1I1I1I1I [ "Description" ] ) )
  print ( iI1 )
  if not ( ( iI1 is not None ) and ( iI1 != [ ] ) ) :
   pass
  else :
   wgGlobal . visitorDB . remove ( O0oooOoo [ "Description" ] == I1II1I1I1I1I [ "Description" ] )
  wgGlobal . visitorDB . insert ( I1II1I1I1I1I )
  wgGlobal . visitorDBConfigOnlyOnce = 0
  if 'SwipeValidOnlyOnce' in I1II1I1I1I1I :
   wgGlobal . visitorDBConfigOnlyOnce = I1II1I1I1I1I [ "SwipeValidOnlyOnce" ]
   if 73 - 73: I1I % Iii1i % i1I % Ooo0Ooo / i1 . IIiIIiIi11I1
  print ( wgGlobal . visitorDB . all ( ) )
  if 87 - 87: i1iiIII111
  if 4 - 4: Oo * IiIIii11Ii - i1I
  if 14 - 14: Iii1i / iI1iII1I1I1i . IIiIIiIi11I1
  oOoO0OOo0 = (
 {
 "jsonrpc" : "2.0" ,
 "result" : {
 "success" : True ,
 "msg" : "run success OK" ,
 "code" : 1 ,

  } ,
 "id" : cmdid
  } )
  return oOoO0OOo0
  if 59 - 59: IiI11Ii111 + Iii1i * Ii + IiI11Ii111 * i1iiIII111 - i1I
 def dealexternfunc ( self , cmdid , param ) :
  i1iI = param [ 'params' ]
  i1OO0O0Oo00 = json . dumps ( i1iI , ensure_ascii = False )
  I1II1I1I1I1I = ( json . JSONDecoder ( ) . decode ( i1OO0O0Oo00 ) ) [ 0 ]
  if 'FunctionName' in I1II1I1I1I1I :
   oOoO0OOo0 = (
 {
 "jsonrpc" : "2.0" ,
 "result" : {
 "success" : True ,
 "msg" : "run success OK" ,
 "code" : 1 ,
 'FunctionName' : I1II1I1I1I1I [ 'FunctionName' ] ,
 } ,
 "id" : cmdid
   } )
   if I1II1I1I1I1I [ 'FunctionName' ] == 'EnableDebug' :
    wgAppConfig . allowprint = True
    wgAppConfig . wgrecordlogEnable = True
    wgGlobal . testModeDebugPrint = 1
    wgGlobal . allowprint = True
    return oOoO0OOo0
   if I1II1I1I1I1I [ 'FunctionName' ] == 'DisableDebug' :
    wgAppConfig . allowprint = False
    wgAppConfig . wgrecordlogEnable = False
    wgGlobal . testModeDebugPrint = 0
    wgGlobal . allowprint = False
    return oOoO0OOo0
   if I1II1I1I1I1I [ 'FunctionName' ] == 'OptimizePrivilege' :
    if "ControllerSN" in I1II1I1I1I1I :
     try :
      wgOptimizePrivilege . forceUpate = 1
      if type ( I1II1I1I1I1I [ "ControllerSN" ] ) is int :
       if 17 - 17: oOo0O00 . i1iiIII111
       wgOptimizePrivilege . qControllerEditPrivi . append ( I1II1I1I1I1I [ "ControllerSN" ] )
      else :
       for i11IIiI111iiIii1i in I1II1I1I1I1I [ "ControllerSN" ] :
        if 8 - 8: oOO . ooo000 % ooo000 . I1Ii1I1 + ooo000 / i1i1i1111I
        wgOptimizePrivilege . qControllerEditPrivi . append ( i11IIiI111iiIii1i )
      wgOptimizePrivilege . startWakeup ( )
     except Exception as iIII :
      print ( iIII )
      if 83 - 83: Oo / IIiIIiIi11I1 + oOo0O00 - IiI11Ii111 * IiIIii11Ii / Oo
      if 48 - 48: IIiIIiIi11I1 / ooo000 - ooOOO - IiI11Ii111 % Ooo0Ooo
      if 12 - 12: IiI11Ii111 + Ooo0Ooo / Ooo0Ooo * i1i1i1111I
      if 6 - 6: iI1iII1I1I1i + i1 * OooOoo * I11iiIi11i1I - I11iiIi11i1I
      if 11 - 11: Ooo0Ooo - IIiIIiIi11I1 . oOo0O00
      if 20 - 20: oOo0O00 * i1
      if 67 - 67: i1I + oOO . Ii . I11iiIi11i1I
      if 14 - 14: Ooo0Ooo - iI1iII1I1I1i . i1I * IiIIii11Ii + ooOOO
      if 75 - 75: I11iiIi11i1I
      if 3 - 3: iI1iII1I1I1i
      if 23 - 23: Ii - i1i1i1111I
    return oOoO0OOo0
   if I1II1I1I1I1I [ 'FunctionName' ] == 'Get1001RunningInformation' :
    O00O0O0 = mMonitorInfo . getAllControllerDSInfo ( )
    if O00O0O0 is None :
     O00O0O0 = [ ]
    else :
     O00O0O0 = json . loads ( O00O0O0 . decode ( "utf-8" ) )
    oOoO0OOo0 = (
 {
 "jsonrpc" : "2.0" ,
 "result" : {
 "success" : True ,
 "msg" : "run success OK" ,
 "code" : 1 ,
 'FunctionName' : I1II1I1I1I1I [ 'FunctionName' ] ,
 '1001StartupTime' : wgGlobal . startuptime ,
 "JoinedControllerSN" : O00O0O0
 } ,
 "id" : cmdid
    } )
    if 34 - 34: I1I / i1i1i1111I / IiI11Ii111
    if 34 - 34: Ooo0Ooo . Iii1i % ooo000 . Iii1i . IIiIIiIi11I1 / iI1iII1I1I1i
    if 89 - 89: IiI11Ii111 * IIiIIiIi11I1 * IiI11Ii111 + IiI11Ii111
    if 47 - 47: ooo000 * i1i1i1111I + OooOoo / I1I . Iii1i . I1I
    return oOoO0OOo0
   if I1II1I1I1I1I [ 'FunctionName' ] == 'SearchController' :
    mMonitorInfo . bSearchController = 1
    if 4 - 4: OooOoo - i1
    if 56 - 56: I1I % oOo0O00 . OooOoo - Ooo0Ooo - Oo . I1Ii1I1
    try :
     if mMonitorInfo . wgFrmADCT3000 :
      mMonitorInfo . wgFrmADCT3000 . checkNetChanged ( )
     for i11IIiI111iiIii1i in mMonitorInfo . arrwgControllerCenter2023 :
      if i11IIiI111iiIii1i . taskqueueWGControllerCenter2023 . empty ( ) :
       i11IIiI111iiIii1i . taskqueueWGControllerCenter2023 . put ( 1 )
    except Exception as i1Ii :
     pass
     mMonitorInfo . wglog ( "1303" )
     mMonitorInfo . wglog ( i1Ii )
    return oOoO0OOo0
    if 20 - 20: iI1iII1I1I1i * IIiIIiIi11I1 - iI1iII1I1I1i . i1 % oOo0O00 / i1I
    if 51 - 51: i1iiIII111
    if 2 - 2: Ooo0Ooo
    if 54 - 54: i1I * oOO % Ii + IIiIIiIi11I1
   if I1II1I1I1I1I [ 'FunctionName' ] == '软件重启' :
    mMonitorInfo . wglog ( "{} Restart..." . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) ) )
    O0000Oo0o0 = sys . executable
    os . execl ( O0000Oo0o0 , O0000Oo0o0 , * sys . argv )
    sys . exit ( )
    if 3 - 3: i1iiIII111 % i1i1i1111I % Ooo0Ooo + IIiIIiIi11I1
    if 15 - 15: IiIIii11Ii % Ooo0Ooo - I1Ii1I1 . oOo0O00
    if 93 - 93: IiIIii11Ii - iI1iII1I1I1i
    if 30 - 30: i1I / i1iiIII111 * iI1iII1I1I1i % oOo0O00 / ooo000
    if 54 - 54: IiIIii11Ii * I1Ii1I1 - I1I % i1i1i1111I + IIiIIiIi11I1 * OooOoo
    if 23 - 23: IiI11Ii111 / IIiIIiIi11I1
    if 13 - 13: oOo0O00 - I1I / Ii % Iii1i
    if 46 - 46: I1Ii1I1 + I11iiIi11i1I / Ii
    if 9 - 9: Oo - i1 % Oo
    if 72 - 72: ooOOO - i1iiIII111
    if 46 - 46: oOO
    if 35 - 35: I11iiIi11i1I * IiI11Ii111
    if 86 - 86: Ii
    if 57 - 57: Oo . IiI11Ii111 % oOO . Ii
    if 65 - 65: I1Ii1I1
    if 81 - 81: I1I
    if 47 - 47: oOo0O00 * iI1iII1I1I1i
    if 98 - 98: Oo - IiIIii11Ii / OooOoo + I1I . iI1iII1I1I1i
    if 54 - 54: i1
    if 61 - 61: I11iiIi11i1I + i1i1i1111I / ooOOO
    if 48 - 48: IiIIii11Ii - i1 * I11iiIi11i1I / i1 - Ooo0Ooo / Ooo0Ooo
    if 53 - 53: IiIIii11Ii % iI1iII1I1I1i . Iii1i / I11iiIi11i1I
  IiIi1iI1I = ( { "jsonrpc" : "2.0" ,
 "error" : { "code" : - 32700 ,
 "message" : "Parse error: Invalid Command Format" ,
 "version" : wgGlobal . softwareVersion } ,
 "id" : None } )
  return IiIi1iI1I
  if 9 - 9: i1iiIII111
  if 41 - 41: Ooo0Ooo / ooo000 . OooOoo . i1I
 def dealrunningInfo ( self , cmdid , param ) :
  if 8 - 8: I11iiIi11i1I * Ooo0Ooo + oOO - i1iiIII111 + Iii1i + ooOOO
  if 68 - 68: ooo000 / I1I - IiI11Ii111 % iI1iII1I1I1i % IiIIii11Ii
  if 84 - 84: oOo0O00 / Ii . i1iiIII111 % ooo000
  if 93 - 93: OooOoo * oOO % I1I + I11iiIi11i1I . oOo0O00 % I11iiIi11i1I
  if 44 - 44: Iii1i / oOO . ooOOO % oOo0O00 / Ooo0Ooo * I11iiIi11i1I
  if 15 - 15: IiIIii11Ii . I11iiIi11i1I + Oo + Oo . oOo0O00 - i1I
  if 95 - 95: iI1iII1I1I1i
  if 44 - 44: i1I * i1I
  if 92 - 92: oOO * i1 % oOo0O00 + i1I + OooOoo * ooo000
  if 67 - 67: Oo / I11iiIi11i1I + I1I % iI1iII1I1I1i + OooOoo . Ooo0Ooo
  if 53 - 53: i1i1i1111I
  if 8 - 8: IIiIIiIi11I1 / iI1iII1I1I1i / IiIIii11Ii . I11iiIi11i1I
  if 52 - 52: I11iiIi11i1I % ooOOO - IIiIIiIi11I1 % Ooo0Ooo * iI1iII1I1I1i
  import os
  oOoO0OOo0 = (
 {
 "jsonrpc" : "2.0" ,
 "result" : {
 "success" : True ,
 "msg" : "run success OK" ,
 "code" : 1 ,
 "MemmoryOccupied(MB)" : mMonitorInfo . getmem ( ) ,

  "MemmoryMax(MB)" : mMonitorInfo . memAllocMaxMB ,

  # Ooo0Ooo - OooOoo / OooOoo % iI1iII1I1I1i - I11iiIi11i1I / I11iiIi11i1I
  # I1I
  # Ii - I1Ii1I1 * IiIIii11Ii % Oo
  # Oo - IiIIii11Ii . oOo0O00 % I11iiIi11i1I . OooOoo
  # IiIIii11Ii
  # oOo0O00 + IIiIIiIi11I1 + Iii1i
  # i1I / Ooo0Ooo
  # oOo0O00
  # I1Ii1I1 / IIiIIiIi11I1 * Iii1i
  # oOO
  # Ii . IIiIIiIi11I1 - i1I
  } ,
 "id" : cmdid
  } )
  return oOoO0OOo0
  if 40 - 40: i1iiIII111 - IIiIIiIi11I1 - IiI11Ii111 * OooOoo / I11iiIi11i1I
  if 82 - 82: iI1iII1I1I1i - i1iiIII111 / IiI11Ii111 . IiI11Ii111
  if 53 - 53: ooo000 / oOO + iI1iII1I1I1i . ooOOO
  if 83 - 83: I1Ii1I1
  if 91 - 91: i1I
  if 81 - 81: oOO + Oo * oOO * I1I . oOO % i1I
  if 97 - 97: i1I
  if 67 - 67: I11iiIi11i1I - Iii1i
  if 16 - 16: I1Ii1I1 % ooOOO . i1 / i1I * i1i1i1111I - oOO
  if 78 - 78: i1I - IIiIIiIi11I1 . Iii1i
  if 44 - 44: Ooo0Ooo / I11iiIi11i1I . ooo000 + ooOOO
  if 12 - 12: Oo
  if 70 - 70: OooOoo + I1Ii1I1
  if 33 - 33: OooOoo
  if 40 - 40: I1Ii1I1 * IiI11Ii111 . I1Ii1I1 + Iii1i
  if 92 - 92: oOo0O00
  if 50 - 50: i1iiIII111
webpwd = None
webServerPort = 0
autoCompressStartTimeFullsame = 0
httpsKey = ""
httpsCert = ""
if 19 - 19: ooOOO + Oo - I1I . i1
if 97 - 97: i1 % I11iiIi11i1I - ooo000 % ooOOO . Ii
cp = configparser . ConfigParser ( allow_no_value = True )
cp . read ( wgGlobal . wgcloudpath1001configfileName , encoding = "utf-8-sig" )
if cp . has_section ( 'wgconf' ) :
 config = cp . items ( "wgconf" )
 if 41 - 41: Ooo0Ooo % IIiIIiIi11I1 . Ooo0Ooo . i1
 if cp . has_option ( 'wgconf' , 'cloudserverIP' ) :
  wgGlobal . dataserverIP = cp [ 'wgconf' ] [ 'cloudserverIP' ]
 if cp . has_option ( 'wgconf' , 'cloudserverPort' ) :
  wgGlobal . dataserverPort = int ( cp [ 'wgconf' ] [ 'cloudserverPort' ] )
  if 3 - 3: i1I % Oo * i1
  if 98 - 98: OooOoo * i1I + iI1iII1I1I1i - I11iiIi11i1I . I1I
 if cp . has_option ( 'wgconf' , 'httpsKey' ) :
  httpsKey = cp [ 'wgconf' ] [ 'httpsKey' ]
 if cp . has_option ( 'wgconf' , 'httpsCert' ) :
  httpsCert = cp [ 'wgconf' ] [ 'httpsCert' ]
 if cp . has_option ( 'wgconf' , 'webServerPort' ) :
  webServerPort = int ( cp [ 'wgconf' ] [ 'webServerPort' ] )
 if cp . has_option ( 'wgconf' , 'autoCompressStartTimeFullsame' ) :
  autoCompressStartTimeFullsame = cp [ 'wgconf' ] [ 'autoCompressStartTimeFullsame' ]
  if 19 - 19: I1Ii1I1 % oOO / Ooo0Ooo
 if cp . has_option ( 'wgconf' , 'webpwd' ) :
  webpwd = cp [ 'wgconf' ] [ 'webpwd' ]
 if cp . has_option ( 'wgconf' , 'commTimeout10ms' ) :
  wgGlobal . commTimeout10ms = int ( cp [ 'wgconf' ] [ 'commTimeout10ms' ] )
# dd678faae9ac167bc83abf78e5cb2f3f0688d3a3
