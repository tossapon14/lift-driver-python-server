import collections
import re
if 82 - 82: Iii1i
from flask_wtf . csrf import CSRFError , generate_csrf
if 87 - 87: Ii % i1i1i1111I . Oo / OooOoo * I1Ii1I1 - I1I
import binascii
import http
import json
import threading
import time
from collections import deque
from datetime import datetime
if 81 - 81: i1 + ooOOO / oOo0O00 * i1iiIII111 * IiIIii11Ii
from flask import Blueprint , render_template , request , g
from sqlalchemy import text
from exts import db
from decorators import login_required
from models . iccard import *
from vwAppConfig import WGTools
from vwAppConfigParam import vwAppConfigParam
import vwAppConfig
if 84 - 84: ooo000 - Ooo0Ooo + iI1iII1I1I1i . IIiIIiIi11I1
__all__ = [
 "bp" ,
 "checkConnectedSingle" ,

# "check_network_address",
"console_getcsrf" ,

"getNewSwipeUserInfo" ,
 "getswipeSelected" ,
 "getswipeSingle" ,
 "web_console_searchcontroller" ,
 "web_console_monitorInfo" ,
 "web_console_swipe_list" ,
 "web_console_adjusttime" ,
 "web_console_checkcontroller" ,
 "web_console_remoteopendoor" ,
 "web_console_swipe_getselected" ,
 "web_edit_netconfigure" ,
 "WGControllerCenter2023" ,
 "web_edit_wifinetconfigure" ,

 "sendByHttp" ,
 "sendByHttpWithMsg" ,

# I11iiIi11i1I % oOO
# i1I . i1I1
# I11iiIi11i1I + i1I1
]
if 55 - 55: I1I % oOo0O00
bp = Blueprint ( 'wgcomm_console' , __name__ , url_prefix = '/' )
if 52 - 52: IiIIii11Ii * I11iiIi11i1I - Oo - i1 / i1iiIII111 . Iii1i
if 76 - 76: i1I / Iii1i / Ii . i1i1i1111I / Ii
class WGControllerCenter2023 :
 def __init__ ( self ) :
  if 43 - 43: I11iiIi11i1I
  if 31 - 31: IIiIIiIi11I1 * oOO / OooOoo
  if 93 - 93: IIiIIiIi11I1 % IIiIIiIi11I1 / I1I - Oo . Ooo0Ooo
  self . getswipeSNOK = [ ]
  self . getswipeSNFailed = [ ]
  self . getswipeSN = [ ]
  self . getswipeSNRecordNum = [ ]
  if 46 - 46: iI1iII1I1I1i - Ii * Oo * Ii
  self . getswipeSNConnectedOK = [ ]
  self . getswipeIdConnectedOK = [ ]
  if 52 - 52: Oo + I1I / oOO / OooOoo - I1Ii1I1 - ooOOO
  if 60 - 60: iI1iII1I1I1i . oOO
  if 13 - 13: oOO
  if 2 - 2: i1
  self . arrswipe = None
  self . arrswipe = deque ( )
  self . recvsn = [ ]
  if 22 - 22: IIiIIiIi11I1 - ooo000 / I1Ii1I1 . ooo000
  if 1 - 1: iI1iII1I1I1i + Ooo0Ooo + oOO * IIiIIiIi11I1
  self . doorIDOperateAll = [ ]
  self . doorIDOperateOK = [ ]
  self . doorIDOperateFailed = [ ]
  self . doorIDOperateInfo = [ ]
  if 20 - 20: I1I + Ii
  if 75 - 75: Ii % i1iiIII111 * Ii . IIiIIiIi11I1 % I11iiIi11i1I % I1Ii1I1
  if 8 - 8: I1Ii1I1 . i1I1 . i1 . Oo - i1I
  if 32 - 32: Ii % i1i1i1111I % i1I - I11iiIi11i1I % i1iiIII111
  if 34 - 34: i1iiIII111 * i1
  if 34 - 34: oOo0O00 / i1iiIII111 - Iii1i . iI1iII1I1I1i
  if 80 - 80: i1i1i1111I . I1I % ooOOO % IiIIii11Ii / i1i1i1111I
  if 32 - 32: I1Ii1I1 + oOO - oOo0O00
  if 79 - 79: Iii1i % oOO * Oo + ooOOO / Oo . oOO
@ bp . route ( '/console_swipe_list' , methods = [ 'GET' , 'POST' ] )
@ login_required
def web_console_swipe_list ( ) :
 if 20 - 20: i1I1 + i1iiIII111 / I1I
 if 88 - 88: I11iiIi11i1I + ooOOO - i1i1i1111I . Ooo0Ooo * Ii + Iii1i
 if 43 - 43: ooOOO * I1Ii1I1
 if 95 - 95: Ooo0Ooo % Iii1i % i1i1i1111I . OooOoo
 if 70 - 70: IiIIii11Ii
 if 75 - 75: Ooo0Ooo / Ii / IiIIii11Ii + IiIIii11Ii . I1I
 if 88 - 88: Oo * IiIIii11Ii
 if 100 - 100: i1I1 - OooOoo * I1Ii1I1 / Ooo0Ooo / Iii1i
 if 23 - 23: Ooo0Ooo + i1 * I1Ii1I1 + Oo * Ii - IIiIIiIi11I1
 if 29 - 29: IiIIii11Ii - oOo0O00
 if 30 - 30: I1I . ooo000
 if 43 - 43: ooOOO . I11iiIi11i1I + ooo000
 if 87 - 87: Iii1i + ooOOO . i1I / Ii + Oo
 if 77 - 77: i1iiIII111 + i1I1 - Oo % ooo000
 if 74 - 74: Ii + Ooo0Ooo
 if 1 - 1: I1I % Ooo0Ooo + i1iiIII111 . i1iiIII111 % Oo
 if 93 - 93: oOo0O00 % Ooo0Ooo * i1iiIII111
 if 52 - 52: oOO + I1I / ooo000 - I1Ii1I1 * i1I % oOo0O00
 if 52 - 52: oOo0O00 . I1I + i1I - i1iiIII111 % iI1iII1I1I1i
 Oo0O0o0oO000 = db . session . query ( TBDoor . f_DoorID , TBDoor . f_DoorName , TBDoor . f_DoorNO , TBController . f_ControllerSN ,
 ) . join ( TBController , TBController . f_ControllerID == TBDoor . f_ControllerID ) . order_by (
 TBDoor . f_DoorName )
 o0Ooo = Oo0O0o0oO000 . all ( )
 if 19 - 19: Ii
 if 32 - 32: i1i1i1111I % Ooo0Ooo - i1I * I1I
 if 92 - 92: IIiIIiIi11I1 - i1 - Iii1i / Ooo0Ooo . I1Ii1I1 / I11iiIi11i1I
 if 60 - 60: oOO
 if 32 - 32: iI1iII1I1I1i
 if 18 - 18: I11iiIi11i1I * i1I1 % iI1iII1I1I1i + i1I1
 O0OO = {

 "objlistDoor" : o0Ooo ,
 "deleteUrl" : "/user_del" ,
 "losecardUrl" : "/user_losecard"
 }
 return render_template ( "wgcomm/console-getswipe.html" , ** O0OO )
 if 34 - 34: ooOOO * I11iiIi11i1I
 if 63 - 63: ooOOO / i1i1i1111I - oOo0O00 * ooOOO / i1iiIII111 + oOO
@ bp . route ( '/console_checkcontroller' , methods = [ 'POST' ] )
@ login_required
def web_console_checkcontroller ( ) :
 iiI1 = vwAppConfig . parseInt ( request . form . get ( "sn" ) )
 iII = vwAppConfig . parseInt ( request . form . get ( "doorno" ) )
 OooOO00o = request . form . get ( "doorname" )
 OO = [ 0 ] * 1024
 O00000oO = [ 0 ] * 1024
 IIiII11I = (
 '20' , '58' , 'B4' , '94' , '820000FFFFFFFF01' , '820000FFFFFFFF02' , '820000FFFFFFFF03' , '820000FFFFFFFF04' )
 if 93 - 93: OooOoo - i1I1
 I11ii1IiIii = 0
 if 34 - 34: I1I + i1iiIII111 - ooo000 + ooOOO
 if 97 - 97: i1i1i1111I + Iii1i - oOO * Ii
 if 45 - 45: i1i1i1111I * Ii
 if 97 - 97: i1
 if 26 - 26: i1I1
 if 20 - 20: IIiIIiIi11I1 / Oo
 if 73 - 73: ooOOO - IiIIii11Ii
 if 22 - 22: Oo % oOo0O00 / i1I . oOo0O00 . i1I
 if 87 - 87: I1I - i1I . i1 * Oo
 if 90 - 90: i1I1 * i1I . Ii
 if 45 - 45: IiIIii11Ii - I11iiIi11i1I . i1iiIII111 * Ooo0Ooo . IIiIIiIi11I1
 if 14 - 14: iI1iII1I1I1i + OooOoo * I1Ii1I1 - I11iiIi11i1I
 if 84 - 84: oOO % iI1iII1I1I1i - Ooo0Ooo
 if 94 - 94: i1iiIII111 + i1i1i1111I / iI1iII1I1I1i + iI1iII1I1I1i / i1I
 if 79 - 79: i1iiIII111 - IIiIIiIi11I1 . I1Ii1I1 + I1I - ooOOO + i1iiIII111
 if 36 - 36: ooOOO * Iii1i % I1I % i1 . Ooo0Ooo
 if 63 - 63: IIiIIiIi11I1 / IIiIIiIi11I1 * Iii1i - oOo0O00 . i1
 if 52 - 52: oOo0O00 / i1I * IIiIIiIi11I1 + I11iiIi11i1I % Ooo0Ooo + oOO
 if 43 - 43: iI1iII1I1I1i * oOo0O00 + ooOOO
 if 30 - 30: I1I
 if 41 - 41: oOO
 if 98 - 98: I1I / IIiIIiIi11I1 / i1I + i1I1 % Oo + I1I
 if 38 - 38: I1Ii1I1 + oOo0O00
 if 2 - 2: OooOoo % Ii + oOO . OooOoo + IIiIIiIi11I1 * Oo
 if 2 - 2: IIiIIiIi11I1 + iI1iII1I1I1i - I1Ii1I1 + ooOOO . IIiIIiIi11I1
 if 15 - 15: ooo000
 if 63 - 63: i1I
 i1Ii = {
 "jsonrpc" : "2.0" ,
 "method" : "Primit64ByteCommand" ,
 "params" : [ { 'ControllerSN' : iiI1 ,
 'CommandPacket' : WGTools . getarrStringWithsplitDou ( IIiII11I )
 } ] ,
 "id" : "1005"
 }
 iI111i1III = sendByHttpWithMsg ( i1Ii )
 if vwAppConfig . successIsTrue ( iI111i1III ) :
  if 39 - 39: oOo0O00 - i1I1 % i1I1 . Oo * I1I
  if 81 - 81: i1i1i1111I + I1Ii1I1
  iiiiII11II = iI111i1III [ "ReturnPacket" ]
  O00000oO = bytearray ( binascii . unhexlify ( iiiiII11II . replace ( " " , "" ) ) )
  if 5 - 5: oOo0O00 + iI1iII1I1I1i
 else :
  vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 "{}-Check Controllers" . format ( OooOO00o ) ,
 "Communication Failed-2" ) )
  return "Communication Failed -2"
 if O00000oO [ 1 ] == 0x20 :
  i111iI = O00000oO [ 0 : 64 ]
  if 15 - 15: OooOoo / OooOoo + Ii . oOo0O00 / i1I1
  OO0 = (
 "255.255.255.255" , 60000 )
  if 39 - 39: ooOOO - oOO % iI1iII1I1I1i - i1I1 . Ooo0Ooo . i1iiIII111
  if 78 - 78: i1i1i1111I . i1I / i1I
  if 3 - 3: i1I + I1Ii1I1 . I11iiIi11i1I - iI1iII1I1I1i * I1Ii1I1 + i1I
  if 56 - 56: i1i1i1111I - IiIIii11Ii - i1iiIII111 - Oo + i1iiIII111 / Ooo0Ooo
  OO0oOoOOOoO0 = "OnLine"
  if O00000oO [ 64 * ( 4 + iII - 1 ) + 9 ] == 1 :
   OO0oOoOOOoO0 = 'NormalOpen'
  if O00000oO [ 64 * ( 4 + iII - 1 ) + 9 ] == 2 :
   OO0oOoOOOoO0 = 'NormalClosed'
  Iii1I1I1 = O00000oO [ 64 * ( 4 + iII - 1 ) + 10 ]
  try :
   oO0oO = "20{0:0>2X}-{1:0>2X}-{2:0>2X} {3:0>2X}:{4:0>2X}:{5:0>2X}" . format ( i111iI [ 51 ] , i111iI [ 52 ] , i111iI [ 53 ] ,
 i111iI [ 37 ] , i111iI [ 38 ] , i111iI [ 39 ] )
   Oo0 = datetime . strptime ( oO0oO , "%Y-%m-%d %H:%M:%S" )
  except Exception as i1i1Ii :
   Oo0 = datetime . strptime ( "2000-01-19 19:19:19" ,
 "%Y-%m-%d %H:%M:%S" )
   if 29 - 29: iI1iII1I1I1i
  i1I11IIII = 0
  if 32 - 32: OooOoo % I1I - I11iiIi11i1I % OooOoo
  II1IiI1I = ( 200 * 1024 )
  o0OOO00OO = WGTools . getLongByByte ( O00000oO , 64 * 2 + 8 , 4 )
  oo0OoOoO0O0OO = WGTools . getLongByByte ( O00000oO , 8 , 4 )
  if ( ( o0OOO00OO == 0 ) or (
 oo0OoOoO0O0OO >= ( o0OOO00OO + II1IiI1I - 4096 / 16 - 1 ) )
 or ( oo0OoOoO0O0OO < o0OOO00OO ) ) :
   if oo0OoOoO0O0OO > 0 :
    if oo0OoOoO0O0OO >= II1IiI1I :
     i1I11IIII = II1IiI1I - 4096 / 16 + (
 oo0OoOoO0O0OO % ( 4096 / 16 ) )
    else :
     i1I11IIII = oo0OoOoO0O0OO
   else :
    pass
  else :
   i1I11IIII = oo0OoOoO0O0OO - o0OOO00OO
  if i1I11IIII < 0 :
   i1I11IIII = 0
  oO0oO = "{0:0>2X}{1:0>2X}-{2:0>2X}-{3:0>2X}" . format ( O00000oO [ 64 * 3 + 28 ] ,
 O00000oO [ 64 * 3 + 29 ] , O00000oO [ 64 * 3 + 30 ] ,
 O00000oO [ 64 * 3 + 31 ] )
  Iioo0Oo0oO0 = "{0:0>2X}" . format ( O00000oO [ 64 * 3 + 20 ] )
  for iII11I1iI in range ( 5 ) :
   Iioo0Oo0oO0 += "-{0:0>2X}" . format ( O00000oO [ 64 * 3 + 21 + iII11I1iI ] )
   if 87 - 87: i1iiIII111 - IIiIIiIi11I1 * Ii % i1i1i1111I % i1
  ooOo00oOo0Ooo = "V{}.{}[{}]" . format ( O00000oO [ 64 * 3 + 26 ] - ( O00000oO [ 64 * 3 + 26 ] >> 4 ) * 6 ,
 O00000oO [ 64 * 3 + 27 ] - ( O00000oO [ 64 * 3 + 27 ] >> 4 ) * 6 ,
 oO0oO )
  if 42 - 42: oOo0O00
  if 46 - 46: OooOoo - I11iiIi11i1I / Ooo0Ooo
  ii1I = "{}.{}.{}.{}" . format ( O00000oO [ 64 * 3 + 8 ] , O00000oO [ 64 * 3 + 9 ] , O00000oO [ 64 * 3 + 10 ] ,
 O00000oO [ 64 * 3 + 11 ] )
  if ii1I in ( "192.168.0.0" , "192.168.168.0" , "0.0.0.0" ) :
   ii1I = ""
   if 80 - 80: IIiIIiIi11I1 / OooOoo % iI1iII1I1I1i / ooOOO * ooOOO - Iii1i
  O0ooOO0O0O0O = ( {
 "Door Name" : OooOO00o ,
  "Door Status" : 'Closed' if i111iI [ 28 + iII - 1 ] == 0 else 'Open' ,

  "DoorControlMode" : OO0oOoOOOoO0 ,
  "OpenDelay(seconds)" : Iii1I1I1 ,
  "ControllersSN" : iiI1 ,
  "IP" : ii1I ,
  "--Records" : i1I11IIII ,
  "--Privilege" : WGTools . getLongByByte ( O00000oO , 64 + 8 , 4 ) ,

  "--Time" : Oo0 . strftime ( "%Y-%m-%d %H:%M:%S" ) ,
  "--Driver Version" : ooOo00oOo0Ooo ,
  "--MAC" : Iioo0Oo0oO0
  } )
  OOOoo = ''
  OO0Oo0OOo00 = ''
  if 100 - 100: i1I1 . IIiIIiIi11I1 * i1 + IiIIii11Ii % I1I / i1I1
  if 33 - 33: OooOoo * Oo * Ii * iI1iII1I1I1i + i1I . IiIIii11Ii
  if 94 - 94: oOo0O00 . i1iiIII111
  OOOoo += "{}:\t{}\r\n" . format ( "Door Name" , OooOO00o )
  OO0Oo0OOo00 += "{}-" . format ( OooOO00o )
  OOOoo += "{}:\t{}\r\n" . format ( "Door Status" , 'Closed' if i111iI [ 28 + iII - 1 ] == 0 else 'Open' )
  OO0Oo0OOo00 += "{}-" . format ( 'Closed' if i111iI [ 28 + iII - 1 ] == 0 else 'Open' )
  OOOoo += "{}:\t{}\r\n" . format ( "DoorControlMode" , OO0oOoOOOoO0 )
  OO0Oo0OOo00 += "{}-" . format ( OO0oOoOOOoO0 )
  OOOoo += "{}:\t{}\r\n" . format ( "OpenDelay(seconds)" , Iii1I1I1 )
  OO0Oo0OOo00 += "{}-" . format ( Iii1I1I1 )
  OOOoo += "{}:\t{}\r\n" . format ( "ControllersSN" , iiI1 )
  OO0Oo0OOo00 += "{}-" . format ( iiI1 )
  OOOoo += "{}:\t{}\r\n" . format ( "IP" , ii1I )
  OO0Oo0OOo00 += "{}-" . format ( ii1I )
  OOOoo += "{}:\t{}\r\n" . format ( "--Records" , int ( i1I11IIII ) )
  OO0Oo0OOo00 += "{}-" . format ( int ( i1I11IIII ) )
  OOOoo += "{}:\t{}\r\n" . format ( "--Privilege" , WGTools . getLongByByte ( O00000oO , 64 + 8 , 4 ) )
  OO0Oo0OOo00 += "{}-" . format ( WGTools . getLongByByte ( O00000oO , 64 + 8 , 4 ) )
  OOOoo += "{}:\t{}\r\n" . format ( "--Time" , Oo0 . strftime ( "%Y-%m-%d %H:%M:%S" ) )
  OO0Oo0OOo00 += "{}-" . format ( Oo0 . strftime ( "%Y-%m-%d %H:%M:%S" ) )
  OOOoo += "{}:\t{}\r\n" . format ( "Driver Version" , ooOo00oOo0Ooo )
  OO0Oo0OOo00 += "{}-" . format ( ooOo00oOo0Ooo )
  OOOoo += "{}:\t{}\r\n" . format ( "--MAC" , Iioo0Oo0oO0 )
  OO0Oo0OOo00 += "{}-" . format ( Iioo0Oo0oO0 )
  vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 "{}-Check Controllers" . format ( OooOO00o ) ,
 OOOoo ) )
  return OOOoo
 vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 "{}-Check Controllers" . format ( OooOO00o ) , "Communication Failed-1" ) )
 return "Communication Failed-1"
 if 96 - 96: I1I / oOO / I11iiIi11i1I + I11iiIi11i1I
 if 35 - 35: IIiIIiIi11I1 + oOo0O00
 if 96 - 96: iI1iII1I1I1i . OooOoo . i1
def OOo ( sn , strCommCommand , xid ) :
 oO000O0O0 = 0x37
 if type ( strCommCommand ) is str :
  ooOo00O0o0o0 = bytearray ( binascii . unhexlify ( strCommCommand . replace ( " " , "" ) ) )
 else :
  ooOo00O0o0o0 = bytearray ( binascii . unhexlify ( strCommCommand ) )
  if 60 - 60: Ooo0Ooo + OooOoo . Ii . IIiIIiIi11I1 + Oo . i1
 if ( len ( ooOo00O0o0o0 ) < 64 ) :
  if 69 - 69: iI1iII1I1I1i - IiIIii11Ii
  o0oO0OOo = [ 0 ] * 64
  for oOoOo0O00 in range ( 0 , len ( ooOo00O0o0o0 ) ) :
   o0oO0OOo [ oOoOo0O00 ] = ooOo00O0o0o0 [ oOoOo0O00 ]
  ooOo00O0o0o0 = o0oO0OOo
 ooOo00O0o0o0 [ 0 ] = oO000O0O0
 vwAppConfig . longToByte ( sn , ooOo00O0o0o0 , 4 , 4 )
 vwAppConfig . longToByte ( xid , ooOo00O0o0o0 , 40 , 4 )
 return ooOo00O0o0o0
 if 46 - 46: ooo000
 if 36 - 36: iI1iII1I1I1i . i1i1i1111I
@ bp . route ( '/console_adjusttime' , methods = [ 'POST' ] )
@ login_required
def web_console_adjusttime ( ) :
 iiI1 = vwAppConfig . parseInt ( request . form . get ( "sn" ) )
 iI = request . form . get ( "doorname" )
 i1Ii = ( {
 "jsonrpc" : "2.0" ,
 "method" : "AdjustTime" ,
 "params" : [ { "ControllerSN" : iiI1 } ] ,
 "id" : 1002
 } )
 iI111i1III = sendByHttp ( i1Ii )
 if iI111i1III == "OK" :
  vwAppConfig . vwlog ( '{}--{}' . format ( g . user . f_OperatorName ,
 "{}-Adjust Time Successfully" . format ( iI ) ) )
  return "{}-Adjust Time Successfully" . format ( iI )
 else :
  vwAppConfig . vwlog ( '{}--{}' . format ( g . user . f_OperatorName ,
 "{}-Adjust Time Failed" . format ( iI ) ) )
  return "{}-Adjust Time Failed" . format ( iI )
  if 32 - 32: I1I % i1i1i1111I
  if 98 - 98: i1I / i1 / OooOoo + Iii1i % ooOOO
@ bp . route ( '/console_remoteopendoor' , methods = [ 'POST' ] )
@ login_required
def web_console_remoteopendoor ( ) :
 iiI1 = vwAppConfig . parseInt ( request . form . get ( "sn" ) )
 iI = request . form . get ( "doorname" )
 iIii1iiiIi = vwAppConfig . parseInt ( request . form . get ( "doorno" ) )
 i1Ii = ( {
 "jsonrpc" : "2.0" ,
 "method" : "RemoteOpenDoor" ,
 "params" : [ { "ControllerSN" : iiI1 , "DoorNO" : iIii1iiiIi } ] ,
 "id" : 1002
 } )
 iI111i1III = sendByHttp ( i1Ii )
 if iI111i1III == "OK" :
  vwAppConfig . vwlog ( '{}--{}' . format ( g . user . f_OperatorName , "{}-Remote Open Successfully" . format ( iI )
 ) )
  return "{}-Remote Open Successfully" . format ( iI )
 else :
  vwAppConfig . vwlog ( '{}--{}' . format ( g . user . f_OperatorName , "{}-Remote Open Failed" . format ( iI )
 ) )
  return "{}-Remote Open Failed" . format ( iI )
  if 76 - 76: I1Ii1I1 . Ii + OooOoo
  if 95 - 95: Oo % i1i1i1111I * iI1iII1I1I1i - IiIIii11Ii
def sendByHttpWithMsg ( arrinfo , timeoutSec = 3 ) :
 Ii1i111II1 = None
 try :
  iII1iI1Ii = vwAppConfigParam . server1001_ip
  IiiiI11111I = vwAppConfigParam . server1001_webport
  O00Oo0o00 = http . client . HTTPConnection ( host = iII1iI1Ii , port = IiiiI11111I , timeout = 3 )
  if 99 - 99: I1I * iI1iII1I1I1i - Ooo0Ooo / iI1iII1I1I1i + ooo000
  oOO0OOo = bytes ( json . dumps ( arrinfo , sort_keys = False , indent = 4 ) , encoding = 'utf8' )
  if 88 - 88: i1i1i1111I . i1i1i1111I . Oo - IiIIii11Ii
  if 17 - 17: i1I . oOO % Oo + IiIIii11Ii - Ooo0Ooo
  IIIi11ii1Ii = { "Content-type" : "application/json" , "Accept" : "application/json" }
  O00Oo0o00 . timeout = timeoutSec
  if 14 - 14: IiIIii11Ii % ooOOO . i1I
  O00Oo0o00 . request ( "POST" , iII1iI1Ii , oOO0OOo , IIIi11ii1Ii )
  I11111i111 = O00Oo0o00 . getresponse ( )
  if 35 - 35: I1Ii1I1
  OOooo00 = I11111i111 . read ( )
  if 52 - 52: OooOoo
  if 95 - 95: i1i1i1111I . I11iiIi11i1I * ooo000 / iI1iII1I1I1i - I1Ii1I1 + IiIIii11Ii
  if 40 - 40: i1I + i1i1i1111I % OooOoo . i1I1 / i1i1i1111I . ooOOO
  O00Oo0o00 . close ( )
  try :
   if 57 - 57: IIiIIiIi11I1 - iI1iII1I1I1i % ooOOO - I11iiIi11i1I / IiIIii11Ii . Ooo0Ooo
   if 15 - 15: i1I * I11iiIi11i1I - oOo0O00
   if 6 - 6: i1I1 - Ii
   if 1 - 1: I1I + OooOoo
   OooO0Oo = json . loads ( OOooo00 . decode ( "utf-8" ) )
   Ii1i111II1 = OooO0Oo [ 'result' ]
   if 17 - 17: i1 % oOO % IiIIii11Ii * i1i1i1111I
   if 51 - 51: Ooo0Ooo . iI1iII1I1I1i . i1iiIII111 . Ooo0Ooo % ooo000 % Ooo0Ooo
   if 38 - 38: ooo000
   if 3 - 3: i1I1 / IiIIii11Ii - i1i1i1111I
   if 56 - 56: i1
  except Exception as i1i1Ii :
   if 56 - 56: I11iiIi11i1I - ooo000 . i1iiIII111 + i1iiIII111 / I1Ii1I1
   if 10 - 10: Oo * I11iiIi11i1I % IiIIii11Ii / OooOoo + i1
   if 14 - 14: I1I + I1Ii1I1
   vwAppConfig . wglog ( i1i1Ii )
   Ii1i111II1 = None
   return Ii1i111II1
   if 78 - 78: i1i1i1111I * I1Ii1I1
   if 99 - 99: iI1iII1I1I1i - i1I % i1I - i1I1 * i1iiIII111 + OooOoo
  return Ii1i111II1
 except Exception as i1i1Ii :
  pass
  print ( i1i1Ii )
  if 57 - 57: IIiIIiIi11I1
  if 57 - 57: ooOOO + Ii % I11iiIi11i1I + oOo0O00 . iI1iII1I1I1i - Ii
 return None
 if 8 - 8: i1i1i1111I + i1i1i1111I * i1I1
 if 77 - 77: iI1iII1I1I1i - oOO % Ii * i1I - I1I
 if 42 - 42: I11iiIi11i1I - Ii / Oo - i1i1i1111I + I11iiIi11i1I
 if 83 - 83: i1 . iI1iII1I1I1i
 if 57 - 57: i1I1 % IiIIii11Ii / oOo0O00 + Ooo0Ooo - i1iiIII111
 if 87 - 87: i1iiIII111 . i1iiIII111 . oOO . ooo000 * oOo0O00
 if 33 - 33: i1I1 * i1iiIII111 / i1I . OooOoo * oOo0O00 + ooo000
 if 17 - 17: i1i1i1111I * oOO + i1iiIII111 - I11iiIi11i1I / i1i1i1111I
 if 83 - 83: I11iiIi11i1I - Iii1i + oOo0O00 + I1I / IIiIIiIi11I1 + I1I
 if 29 - 29: i1i1i1111I / oOo0O00
 if 13 - 13: I11iiIi11i1I % i1iiIII111 . OooOoo % ooo000 % OooOoo
 if 21 - 21: i1I1 * I1Ii1I1
 if 93 - 93: Ooo0Ooo . i1 + i1I1 - oOo0O00
 if 97 - 97: i1 - i1 % IIiIIiIi11I1 + IiIIii11Ii / i1I * iI1iII1I1I1i
 if 60 - 60: I11iiIi11i1I - Ooo0Ooo % I1Ii1I1
 if 26 - 26: ooOOO / IIiIIiIi11I1 . oOO + I11iiIi11i1I . Oo
 if 37 - 37: I1Ii1I1
 if 35 - 35: OooOoo % i1i1i1111I - iI1iII1I1I1i / IiIIii11Ii
 if 4 - 4: ooo000 . IiIIii11Ii % ooo000 / i1i1i1111I
 if 48 - 48: i1iiIII111 . Oo
 if 92 - 92: OooOoo + Ii / IIiIIiIi11I1 + OooOoo * IIiIIiIi11I1 * iI1iII1I1I1i
 if 79 - 79: i1i1i1111I
 if 3 - 3: OooOoo / i1I1 % I11iiIi11i1I
 if 55 - 55: oOo0O00
 if 31 - 31: Ii . Ooo0Ooo / i1I1
 if 59 - 59: Oo
 if 64 - 64: Iii1i % I11iiIi11i1I * i1 % OooOoo * oOo0O00
 if 55 - 55: i1I1
 if 46 - 46: Ooo0Ooo % I1Ii1I1
 if 86 - 86: I11iiIi11i1I . i1i1i1111I + oOO % I11iiIi11i1I % Iii1i % ooo000
def sendByHttp ( arrinfo , timeoutSec = 3 ) :
 Ii1i111II1 = None
 try :
  iII1iI1Ii = vwAppConfigParam . server1001_ip
  IiiiI11111I = vwAppConfigParam . server1001_webport
  O00Oo0o00 = http . client . HTTPConnection ( host = iII1iI1Ii , port = IiiiI11111I , timeout = 3 )
  if 61 - 61: ooo000
  oOO0OOo = bytes ( json . dumps ( arrinfo , sort_keys = False , indent = 4 ) , encoding = 'utf8' )
  if 48 - 48: Iii1i * i1i1i1111I + IiIIii11Ii
  if 31 - 31: Oo * i1iiIII111 % Ii / oOO + I1Ii1I1 + iI1iII1I1I1i
  IIIi11ii1Ii = { "Content-type" : "application/json" , "Accept" : "application/json" }
  O00Oo0o00 . timeout = timeoutSec
  if 90 - 90: I1Ii1I1 * i1i1i1111I / iI1iII1I1I1i * Ii
  O00Oo0o00 . request ( "POST" , iII1iI1Ii , oOO0OOo , IIIi11ii1Ii )
  I11111i111 = O00Oo0o00 . getresponse ( )
  if 38 - 38: I1I . Ii
  OOooo00 = I11111i111 . read ( )
  if 41 - 41: ooo000 % IIiIIiIi11I1 % ooOOO
  if 5 - 5: oOo0O00 / Ii + i1iiIII111 * Oo + Ooo0Ooo + ooo000
  if 96 - 96: i1iiIII111 - IIiIIiIi11I1 / IIiIIiIi11I1 * IiIIii11Ii
  O00Oo0o00 . close ( )
  try :
   if 67 - 67: Ooo0Ooo . Ooo0Ooo . i1I1
   if 24 - 24: i1iiIII111 + i1i1i1111I . oOo0O00 + iI1iII1I1I1i + i1I1
   OooO0Oo = json . loads ( OOooo00 . decode ( "utf-8" ) )
   if 92 - 92: iI1iII1I1I1i / iI1iII1I1I1i + IiIIii11Ii . i1I1
   if OooO0Oo [ 'result' ] [ 'success' ] :
    Ii1i111II1 = "OK"
   else :
    Ii1i111II1 = OooO0Oo [ 'result' ] [ 'msg' ]
    if 56 - 56: Ii * ooo000 . IiIIii11Ii
  except :
   if 66 - 66: I1Ii1I1 * OooOoo . iI1iII1I1I1i % OooOoo . i1 . IiIIii11Ii
   if 47 - 47: Ii % OooOoo % iI1iII1I1I1i * IiIIii11Ii
   if 48 - 48: i1I . I11iiIi11i1I / ooo000 + i1iiIII111
   Ii1i111II1 = None
   return Ii1i111II1
   if 84 - 84: Oo / I1Ii1I1 . IIiIIiIi11I1
   if 67 - 67: Oo % ooOOO + iI1iII1I1I1i * I1I
  return Ii1i111II1
 except Exception as i1i1Ii :
  pass
  print ( i1i1Ii )
  if 79 - 79: IIiIIiIi11I1 * Oo / OooOoo
  if 10 - 10: iI1iII1I1I1i / i1iiIII111 . IiIIii11Ii * i1i1i1111I
 return None
 if 71 - 71: oOo0O00 + I1Ii1I1 / I11iiIi11i1I + Oo / I1I
 if 18 - 18: Iii1i - IiIIii11Ii
 if 71 - 71: iI1iII1I1I1i + OooOoo % i1i1i1111I % oOo0O00 . ooo000
 if 92 - 92: I11iiIi11i1I - Ooo0Ooo - i1i1i1111I % i1iiIII111 / i1i1i1111I * iI1iII1I1I1i
 if 60 - 60: IiIIii11Ii % oOO / i1I * OooOoo / I11iiIi11i1I - Ii
 if 16 - 16: oOo0O00 / I1Ii1I1 / i1 + I11iiIi11i1I + oOo0O00
 if 11 - 11: oOO / OooOoo + oOo0O00
 if 79 - 79: I11iiIi11i1I . I1Ii1I1 * i1I % I1Ii1I1 / i1I1
 if 93 - 93: i1I + Iii1i . Ii . i1I * ooOOO
 if 84 - 84: Ooo0Ooo % i1I1
 if 82 - 82: IIiIIiIi11I1
 if 81 - 81: oOo0O00 + i1 - ooo000 * iI1iII1I1I1i + i1i1i1111I
 if 89 - 89: I1Ii1I1
 if 57 - 57: iI1iII1I1I1i - i1iiIII111 / OooOoo % i1iiIII111
 if 92 - 92: IiIIii11Ii * OooOoo - IiIIii11Ii
 if 66 - 66: i1iiIII111 . iI1iII1I1I1i / ooOOO . i1 - OooOoo
 if 13 - 13: oOo0O00
@ bp . route ( '/console_swipe_getselected' , methods = [ 'POST' ] )
@ login_required
def web_console_swipe_getselected ( ) :
 if 50 - 50: i1 - i1iiIII111 / i1iiIII111 % I1Ii1I1 / IIiIIiIi11I1
 OOooO0 = request . form . get ( "selecteddoor" )
 if 59 - 59: i1I / IiIIii11Ii
 if len ( OOooO0 ) == 0 :
  return "OK"
  if 7 - 7: oOo0O00
 OOooO0 = OOooO0 . split ( "," )
 OOooO0 = [ int ( x ) for x in OOooO0 ]
 OOooO0 . sort ( )
 iI111i1III = getswipeSelected ( OOooO0 )
 vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 "{}-DownloadSwipe" . format ( "" ) , iI111i1III ) )
 if 64 - 64: IIiIIiIi11I1 * oOO + Oo . OooOoo - ooOOO
 print ( "门数={}" . format ( len ( OOooO0 ) ) )
 if 94 - 94: IiIIii11Ii - ooo000 . Ii
 return iI111i1III
 if 73 - 73: IiIIii11Ii / oOo0O00 % ooo000 . iI1iII1I1I1i % oOO
 if 36 - 36: i1I1 * OooOoo . ooo000 . i1iiIII111 + oOO
 if 47 - 47: i1I1 / I11iiIi11i1I
 if 52 - 52: Ii . OooOoo . i1iiIII111 * I11iiIi11i1I - iI1iII1I1I1i
 if 20 - 20: OooOoo % i1I1 + I1Ii1I1 + i1I1 - oOo0O00
 if 76 - 76: I11iiIi11i1I % IIiIIiIi11I1 % i1I
 if 39 - 39: IiIIii11Ii . Oo + i1I - oOo0O00
 if 93 - 93: Iii1i * IIiIIiIi11I1 % i1I + i1 % Ii * i1I
 if 62 - 62: i1I1 % ooo000
 if 19 - 19: Ii / Oo % Iii1i / i1iiIII111 - OooOoo - Ooo0Ooo
 if 89 - 89: I11iiIi11i1I - i1I1
 if 61 - 61: Ii * OooOoo * I1I % i1iiIII111 % IIiIIiIi11I1 * I11iiIi11i1I
def getswipeSelected ( doorDst ) :
 print ( "getswipeSelected" )
 OO0O = WGControllerCenter2023 ( )
 if 70 - 70: ooOOO * IIiIIiIi11I1 % I1I
 IIiII1i11I = ""
 for O00OOo0 in doorDst :
  IIiII1i11I += str ( O00OOo0 ) + ","
 IIiII1i11I += '0'
 if 87 - 87: ooo000 - OooOoo + Ii + i1i1i1111I + IiIIii11Ii
 if 57 - 57: IIiIIiIi11I1 + I1I / ooOOO % ooOOO % Oo / i1I1
 if 95 - 95: i1 / I11iiIi11i1I . i1 / Oo . Ooo0Ooo
 if 43 - 43: Oo - OooOoo * oOO . Ooo0Ooo / IIiIIiIi11I1 * IIiIIiIi11I1
 if 84 - 84: i1iiIII111 + oOo0O00
 if 83 - 83: i1i1i1111I
 if 84 - 84: oOO / Ii * Ooo0Ooo / Ii / ooo000
 if 64 - 64: oOo0O00 * Ii
 if 2 - 2: i1I1 % i1iiIII111 . oOo0O00
 if 59 - 59: I11iiIi11i1I % OooOoo - iI1iII1I1I1i % I1I + i1iiIII111 . I1Ii1I1
 if 94 - 94: ooOOO * I1Ii1I1 * i1iiIII111 . oOo0O00
 if 73 - 73: I1Ii1I1 / ooo000 % I11iiIi11i1I - i1i1i1111I + Oo - I1Ii1I1
 if 18 - 18: i1 + ooOOO . i1 - iI1iII1I1I1i
 Oo0O0o0oO000 = db . session . query ( TBController . f_ControllerID , TBController . f_ControllerSN , TBDoor . f_DoorNO ,
 TBDoor . f_DoorID ) . join ( TBDoor ,
 TBDoor . f_ControllerID == TBController . f_ControllerID )
 O000oO = Oo0O0o0oO000 . all ( )
 o0 = dict ( )
 for O00OOo0 in O000oO :
  iiI1 = O00OOo0 . f_ControllerSN
  iII = O00OOo0 . f_DoorNO
  o0 [ iiI1 * 10 + iII ] = O00OOo0 . f_DoorID
  if iiI1 not in OO0O . getswipeSN :
   if O00OOo0 . f_DoorID in doorDst :
    IiI111 = O00OOo0 . f_ControllerID
    OO0O . getswipeSN . append ( iiI1 )
    oOO0oooOoO00 = threading . Thread ( target = checkConnectedSingle , args = ( iiI1 , IiI111 , OO0O ) )
    oOO0oooOoO00 . start ( )
 O0O00oo00o0O0 = time . time ( )
 while time . time ( ) < O0O00oo00o0O0 + 10 :
  if len ( OO0O . getswipeSNConnectedOK ) + len ( OO0O . getswipeSNFailed ) == len ( OO0O . getswipeSN ) :
   break
  time . sleep ( 0.1 )
 print ( "getswipeSNConnectedOK" )
 print ( OO0O . getswipeSNConnectedOK )
 ooo00o00ooO = 0
 if 67 - 67: I1I . i1I * i1i1i1111I - I11iiIi11i1I
 if 58 - 58: iI1iII1I1I1i
 if 17 - 17: iI1iII1I1I1i - Ii % iI1iII1I1I1i % oOo0O00 * Iii1i
 O0 = dict ( )
 if len ( OO0O . getswipeSNConnectedOK ) > 0 :
  for iII11I1iI in range ( len ( OO0O . getswipeSNConnectedOK ) ) :
   IiI111 = OO0O . getswipeIdConnectedOK [ iII11I1iI ]
   iiI1 = OO0O . getswipeSNConnectedOK [ iII11I1iI ]
   oOO0oooOoO00 = threading . Thread ( target = getswipeSingle , args = ( iiI1 , IiI111 , OO0O ) )
   oOO0oooOoO00 . start ( )
   if 28 - 28: Ii . IiIIii11Ii - i1i1i1111I * Ii % i1i1i1111I
   if 61 - 61: oOo0O00
   if 53 - 53: Ooo0Ooo / IiIIii11Ii
   if 49 - 49: ooo000 - oOO . IiIIii11Ii / Oo
   if 23 - 23: I11iiIi11i1I - i1 / Iii1i . iI1iII1I1I1i + oOO
  OoOOo = TBConsumer . query . filter ( TBConsumer . f_CardNO is not None ) . all ( )
  for O00OOo0 in OoOOo :
   O0 [ O00OOo0 . f_CardNO ] = O00OOo0 . f_ConsumerID
   if 36 - 36: Oo * Ii
 oooo0 = time . time ( ) + vwAppConfigParam . uploadpri_timeout_second + ( ooo00o00ooO / 1000 ) * 2
 while time . time ( ) < oooo0 :
  if len ( OO0O . recvsn ) > 0 :
   OO0O . recvsn . clear ( )
   if 5 - 5: Ii % Ii / iI1iII1I1I1i - i1
   i1IiOOo00 = time . time ( ) + vwAppConfigParam . uploadpri_timeout_second
   if i1IiOOo00 > oooo0 :
    oooo0 = i1IiOOo00
  if len ( OO0O . arrswipe ) == 0 :
   if len ( OO0O . getswipeSNOK ) + len ( OO0O . getswipeSNFailed ) == len ( OO0O . getswipeSN ) :
    break
   time . sleep ( 0.1 )
  while len ( OO0O . arrswipe ) > 0 :
   if 29 - 29: ooOOO + oOO . I1Ii1I1 % Ooo0Ooo
   O00OOo0 = OO0O . arrswipe . pop ( )
   o00O0O0 ( O00OOo0 [ 'sn' ] , O00OOo0 [ 'arrRecords' ] , O0 , o0 )
   if 54 - 54: oOo0O00 / I1Ii1I1 - IIiIIiIi11I1 % i1
   if 29 - 29: OooOoo * Ii - oOO
 O0oOoOoO0o = [ ]
 O00 = [ ]
 iI111i = [ ]
 i111iIiIIii = [ ]
 for iIi111iIi1III in doorDst :
  IIiII1i11I += str ( iIi111iIi1III ) + ","
  for O00OOo0 in O000oO :
   iiI1 = O00OOo0 . f_ControllerSN
   if 60 - 60: IiIIii11Ii * ooOOO + I11iiIi11i1I + iI1iII1I1I1i - Oo
   if 93 - 93: I1I + i1iiIII111 + Ii - i1I
   if iIi111iIi1III == O00OOo0 . f_DoorID :
    iIOoOo = - 1
    try :
     iIOoOo = OO0O . getswipeSNOK . index ( iiI1 )
    except :
     iIOoOo = - 1
     if 49 - 49: IIiIIiIi11I1 / i1iiIII111 % IIiIIiIi11I1 + IIiIIiIi11I1 * iI1iII1I1I1i
    if iIOoOo >= 0 :
     O0oOoOoO0o . append ( iIi111iIi1III )
     O00 . append ( OO0O . getswipeSNRecordNum [ iIOoOo ] )
    else :
     try :
      iIOoOo = OO0O . getswipeSNConnectedOK . index ( iiI1 )
     except :
      iIOoOo = - 1
     if iIOoOo < 0 :
      iI111i . append ( iIi111iIi1III )
     else :
      i111iIiIIii . append ( iIi111iIi1III )
      if 22 - 22: I1Ii1I1 + oOO / I1Ii1I1 - Ii % Ii % i1i1i1111I
 return { "doorID_OK" : O0oOoOoO0o , "doorID_GetSwipeNum" : O00 ,
 "doorID_NotConnected" : iI111i , "doorID_Fail" : i111iIiIIii }
 if 86 - 86: Iii1i
 if 53 - 53: i1 * i1i1i1111I
 if 91 - 91: I1I . I11iiIi11i1I
def checkConnectedSingle ( sn , conid , wgcondata ) :
 i1Ii = ( {
 "jsonrpc" : "2.0" ,
 "method" : "QueryControllerStatus" ,
 "params" : [ { "ControllerSN" : sn } ] ,
 "id" : 1002
 } )
 if sendByHttp ( i1Ii ) == "OK" :
  wgcondata . getswipeSNConnectedOK . append ( sn )
  wgcondata . getswipeIdConnectedOK . append ( conid )
 else :
  wgcondata . getswipeSNFailed . append ( sn )
  if 59 - 59: i1I1 . i1I1 * IIiIIiIi11I1
  if 85 - 85: Iii1i . oOO % Iii1i - Iii1i
  if 68 - 68: oOO + Iii1i + Ooo0Ooo % Oo / I11iiIi11i1I . OooOoo
  if 31 - 31: I11iiIi11i1I % ooOOO
  if 46 - 46: i1i1i1111I - ooo000 + iI1iII1I1I1i
  if 73 - 73: i1 * oOo0O00
def getswipeSingle ( sn , conid , wgcondata ) :
 vwAppConfig . wglog ( "getswipeSingle  sn={} conid={}  start" . format ( sn , conid ) )
 if 88 - 88: Ii
 II1Ii1i1 = 10
 if 22 - 22: IIiIIiIi11I1
 if 56 - 56: i1I + I11iiIi11i1I . i1 . i1I / ooOOO - Ii
 if 10 - 10: oOO + Ii % i1iiIII111 / I1I . OooOoo % ooo000
 if 10 - 10: i1I / i1I / ooo000
 if 87 - 87: ooo000 + OooOoo * i1i1i1111I * IiIIii11Ii % Ii
 if 13 - 13: i1i1i1111I / i1I1 + i1I1 % ooo000
 if 100 - 100: ooOOO . IIiIIiIi11I1 - i1
 if 46 - 46: Ooo0Ooo - i1I / ooo000 * i1I1 . oOo0O00
 if 32 - 32: i1i1i1111I . OooOoo + OooOoo - ooo000 * IiIIii11Ii + Oo
 if 12 - 12: oOo0O00
 if 57 - 57: Oo + i1i1i1111I / I1Ii1I1
 if 56 - 56: oOO % Ooo0Ooo % Iii1i . i1i1i1111I
 if 46 - 46: i1I1 . i1iiIII111 % Iii1i - Ooo0Ooo + ooo000
 if 100 - 100: oOO
 if 32 - 32: I1Ii1I1 % ooo000 * OooOoo / oOo0O00 + ooOOO
 ooO = 1000
 OOoOOo = 300000 / ooO
 oooOoOO0O = 1
 OO00oOO = 0
 IiIII11 = False
 oOOOOo0 = 0
 i1i1I1iII1iI = 0
 oOoO0o0OOoO0 = - 1
 O00O0oO000 = - 1
 II1Ii1i1 = 6000
 i11Ii = - 1
 IIiiiIi = [ ]
 III1111 = 0
 II = 0
 while oooOoOO0O < OOoOOo :
  oooOoOO0O = oooOoOO0O + 1
  Iii1iIII = ( {
 "jsonrpc" : "2.0" ,
 "method" : "DownloadSwipe" ,
 "params" : [
 {
 "ControllerSN" : sn ,
 "RecordNumberAtEveryTime" : 1000 ,
 "GotRecordLastIndex" : i11Ii
 }
 ] ,
 "id" : 3001
 } )
  oOOOoO00OO = sendByHttpWithMsg ( Iii1iIII , II1Ii1i1 )
  if 9 - 9: Oo . i1iiIII111 . Oo
  if len ( oOOOoO00OO ) == 0 :
   II += 1
   print ( "{}Communication Failed --{}" . format ( sn , II ) )
   if II < 3 :
    continue
    if 87 - 87: i1 * I11iiIi11i1I
   break
  else :
   II = 0
   if 23 - 23: i1iiIII111 / Ooo0Ooo % i1 - I1Ii1I1 - I1Ii1I1
   if vwAppConfig . successIsTrue ( oOOOoO00OO ) :
    O0IIIi1iiI1i1 = oOOOoO00OO
    iIiIiI1 = vwAppConfig . parseInt ( O0IIIi1iiI1i1 [ "GetSwipeNumber" ] )
    OO0O0oOOO0o = 0
    if iIiIiI1 > 0 :
     oOOOOo0 = vwAppConfig . parseInt ( O0IIIi1iiI1i1 [ "LastSwipeIndex" ] )
     if oOoO0o0OOoO0 >= oOOOOo0 :
      oOOOOo0 = O00O0oO000
      if 87 - 87: i1I1 + i1i1i1111I % OooOoo * Oo + oOo0O00 / Oo
      if 24 - 24: OooOoo * ooo000 % Ooo0Ooo
      if 77 - 77: ooo000 % Ooo0Ooo
      vwAppConfig . wglog ( "DownloadSwipe Finished..." )
      IiIII11 = True
      break
     OO00oOO += iIiIiI1
     if 24 - 24: oOO * I1Ii1I1 * I1Ii1I1 % IIiIIiIi11I1
     if 37 - 37: i1iiIII111 / iI1iII1I1I1i
     IIiiiIi . extend ( O0IIIi1iiI1i1 [ "RecordInformation" ] )
     wgcondata . recvsn . append ( sn )
     print ( "sn={}, bFinished={}, newestIndex={}" . format ( sn , IiIII11 , oOOOOo0 ) )
     if 80 - 80: IiIIii11Ii
     OO0O0oOOO0o = O0IIIi1iiI1i1 [ "RecordInformation" ] [ len ( O0IIIi1iiI1i1 [ "RecordInformation" ] ) - 1 ] [ "CardNO" ]
     O00O0oO000 = O0IIIi1iiI1i1 [ "RecordInformation" ] [ len ( O0IIIi1iiI1i1 [ "RecordInformation" ] ) - 1 ] [ "RecordIndex" ]
     if 2 - 2: I1I / oOO - IIiIIiIi11I1 % Ooo0Ooo
     if 88 - 88: iI1iII1I1I1i - I1Ii1I1 - i1I . Iii1i
     if 98 - 98: Ii + ooOOO
     if 29 - 29: I1Ii1I1 + i1I - IIiIIiIi11I1 * I11iiIi11i1I % Oo
    if iIiIiI1 < ooO :
     if iIiIiI1 > 0 :
      III1111 += 1
      if III1111 > 5 :
       vwAppConfig . wglog ( "DownloadSwipe Finished5..." )
       IiIII11 = True
       break
      vwAppConfig . wglog ( "cntLessthangetNumOneTime={}" . format ( III1111 ) )
      i11Ii = oOOOOo0 + 2
      if 74 - 74: ooOOO
      if 100 - 100: oOO + iI1iII1I1I1i . I1I % Oo - i1
      if oOoO0o0OOoO0 == - 1 :
       oOoO0o0OOoO0 = oOOOOo0
       if 39 - 39: iI1iII1I1I1i
     else :
      vwAppConfig . wglog ( "DownloadSwipe Finished..." )
      if 34 - 34: iI1iII1I1I1i . i1 . I1I
      if 95 - 95: IiIIii11Ii * i1I1 * Ooo0Ooo * i1I1 / OooOoo
      if 27 - 27: i1I . IiIIii11Ii
      IiIII11 = True
      break
    else :
     III1111 = 0
     i11Ii = oOOOOo0
     if oOoO0o0OOoO0 == - 1 :
      oOoO0o0OOoO0 = oOOOOo0
      if 69 - 69: oOO % i1iiIII111 / oOo0O00
   else :
    vwAppConfig . wglog ( oOOOoO00OO )
    vwAppConfig . wglog ( "DownloadSwipe  Failed ..." )
    if 38 - 38: I11iiIi11i1I + Oo * Ooo0Ooo / ooOOO . OooOoo
    if 90 - 90: OooOoo / i1iiIII111
    break
    if 32 - 32: IIiIIiIi11I1 - i1I / ooOOO * Ooo0Ooo * iI1iII1I1I1i - i1i1i1111I
    if 82 - 82: ooo000
 print ( "bFinished={}, newestIndex={}" . format ( IiIII11 , oOOOOo0 ) )
 if IiIII11 :
  if oOOOOo0 > 0 :
   O00OOo0 = ( { "sn" : sn , "arrRecords" : IIiiiIi } )
   wgcondata . arrswipe . append ( O00OOo0 )
   if 66 - 66: IiIIii11Ii + IIiIIiIi11I1 - i1I + i1i1i1111I . iI1iII1I1I1i * IiIIii11Ii
   Iii1iIII = ( {
 "jsonrpc" : "2.0" ,
 "method" : "ConfirmGotSwipe" ,
 "params" : [
 {
 "ControllerSN" : sn ,
 "LastSwipeIndex" : oOOOOo0
 }
 ] ,
 "id" : 3002
 } )
   oOOOoO00OO = sendByHttpWithMsg ( Iii1iIII , II1Ii1i1 )
   if 9 - 9: I1I - I1I - ooOOO - oOo0O00 + i1iiIII111
   if len ( oOOOoO00OO ) == 0 :
    if 71 - 71: i1I / i1iiIII111 - Ii * Oo . iI1iII1I1I1i
    print ( "Communication Failed " )
    wgcondata . getswipeSNFailed . append ( sn )
    return " Failed "
   else :
    wgcondata . getswipeSNOK . append ( sn )
    wgcondata . getswipeSNRecordNum . append ( len ( IIiiiIi ) )
    return "OK"
  wgcondata . getswipeSNOK . append ( sn )
  wgcondata . getswipeSNRecordNum . append ( 0 )
  return "OK"
 else :
  wgcondata . getswipeSNFailed . append ( sn )
  return " Failed "
  if 3 - 3: I1Ii1I1
  if 57 - 57: Ooo0Ooo . OooOoo / oOo0O00 * I1Ii1I1
  if 36 - 36: IiIIii11Ii
  if 33 - 33: IiIIii11Ii
  if 86 - 86: Ii / oOo0O00 - i1 * i1i1i1111I - Oo * Iii1i
  if 28 - 28: OooOoo . i1 % iI1iII1I1I1i % Iii1i
  if 2 - 2: Oo + OooOoo - i1i1i1111I - ooo000 / Oo . Oo
  if 41 - 41: OooOoo + OooOoo - OooOoo
  if 9 - 9: Iii1i % I1Ii1I1 % IiIIii11Ii - I1I * OooOoo
  if 53 - 53: iI1iII1I1I1i * i1i1i1111I / OooOoo . i1I . ooo000
def o00O0O0 ( sn , infolist , usersByCardNO , doorcontollersBySNDoor ) :
 if 45 - 45: OooOoo + ooOOO / i1i1i1111I * i1
 if 71 - 71: i1I1 % Iii1i + oOo0O00 * I11iiIi11i1I / i1I1
 if 66 - 66: ooo000 * oOo0O00
 if 83 - 83: i1
 if 64 - 64: i1 . i1I1 - I11iiIi11i1I . Iii1i
 if 47 - 47: ooo000 / Ooo0Ooo % IiIIii11Ii
 if len ( infolist ) :
  if 70 - 70: IIiIIiIi11I1 / Iii1i . i1i1i1111I % ooOOO . Ii / Ii
  if 51 - 51: I11iiIi11i1I + Ooo0Ooo - ooo000 * oOO . oOO
  if 79 - 79: i1i1i1111I + oOo0O00
  if 11 - 11: OooOoo / i1iiIII111 % i1I - i1i1i1111I * oOo0O00
  if 90 - 90: i1 * i1 . Ooo0Ooo . Oo
  if 59 - 59: Ii % I1Ii1I1 + Iii1i . OooOoo * Iii1i
  I111IiI = False
  for iII11I1iI in range ( len ( infolist ) ) :
   iI111i1III = infolist [ iII11I1iI ]
   if 17 - 17: Oo + i1iiIII111 . ooOOO - i1i1i1111I % i1I + i1i1i1111I
   OOoO0oOoOo = iI111i1III [ 'DoorNO' ]
   if 74 - 74: Oo * I11iiIi11i1I / Ii . i1 . IIiIIiIi11I1 . IiIIii11Ii
   oo00 = doorcontollersBySNDoor . get ( sn * 10 + OOoO0oOoOo )
   if 95 - 95: i1 - i1 + i1iiIII111 - i1i1i1111I + IiIIii11Ii % Oo
   if oo00 is not None :
    i1iIi = OOoO0oOoOo
    OOo0Oo = time . strftime ( '%Y-%m-%d %H:%M:%S' )
    o0O00o , OOo00oooOoo , oo0O00O , iiIIii1Iii = 0 , 0 , 0 , 0
    III1i1i1i1Ii1 , IiiIIII11III = 0 , 0
    if 35 - 35: I1I . OooOoo
    if 100 - 100: OooOoo . I1Ii1I1 . iI1iII1I1I1i - Ooo0Ooo + Oo
    oOOOooo0O = 0
    if 91 - 91: Ii % i1iiIII111 / i1i1i1111I / i1 * ooo000 + I11iiIi11i1I
    if 7 - 7: ooOOO + Iii1i / iI1iII1I1I1i - oOO % Oo / iI1iII1I1I1i
    OOo0Oo = iI111i1III [ 'Time' ]
    if 14 - 14: Iii1i . Ii
    III1i1i1i1Ii1 = sn
    iiIIii1Iii = 1
    iII11 = oo00
    if 83 - 83: i1I
    IiiIIII11III = iI111i1III [ "RecordIndex" ]
    oo = iI111i1III [ "Description" ]
    if iI111i1III [ 'RecordType' ] == 1 :
     o0O00o = iI111i1III [ 'CardNO' ]
     if 26 - 26: OooOoo - i1iiIII111 . Ii . Ii - i1I / Ooo0Ooo
     OOoooOOOo = ""
     iIII1IiiIIiI = ""
     i1iI1II1II11 = ""
     if 42 - 42: I1Ii1I1 + i1iiIII111 . i1 % Iii1i
     o0O0oooo0 = usersByCardNO . get ( iI111i1III [ 'CardNO' ] )
     if o0O0oooo0 is not None :
      OOo00oooOoo = o0O0oooo0
      if 31 - 31: Ii % i1I / ooo000
      if 46 - 46: i1 / i1I
      if 41 - 41: IiIIii11Ii * Iii1i % IiIIii11Ii * i1I % i1I / I1I
      if 64 - 64: I1Ii1I1 + Ii - Ii . i1I1 / i1
      if 3 - 3: Iii1i - i1I1 + OooOoo / I1Ii1I1 + i1iiIII111
     if iI111i1III [ 'Valid' ] == 'Pass' :
      oo0O00O = 1
     if iI111i1III [ 'InExit' ] == "Exit" :
      iiIIii1Iii = 2
      if 8 - 8: OooOoo
      if 76 - 76: Oo / IiIIii11Ii % IiIIii11Ii . ooo000 * Oo % i1iiIII111
      if 39 - 39: I1Ii1I1 / Ooo0Ooo * IIiIIiIi11I1
      if 84 - 84: oOO / i1I1 * IiIIii11Ii
      if 29 - 29: I1Ii1I1 % oOo0O00 - oOo0O00 * I1Ii1I1 / Iii1i * i1I
    elif iI111i1III [ 'RecordType' ] == 2 :
     oo0O00O = 1
     if 'CardNO' in iI111i1III . keys ( ) :
      o0O00o = iI111i1III [ 'CardNO' ]
      oo = "{}, CardNO={}" . format ( oo , o0O00o )
      if 51 - 51: I1Ii1I1 . i1iiIII111 % i1 % i1I * Oo
      OOoooOOOo = ""
      iIII1IiiIIiI = ""
      i1iI1II1II11 = ""
      if 64 - 64: i1i1i1111I + i1
      o0O0oooo0 = usersByCardNO . get ( iI111i1III [ 'CardNO' ] )
      if o0O0oooo0 is not None :
       OOo00oooOoo = o0O0oooo0
       if 45 - 45: i1i1i1111I / i1iiIII111 * iI1iII1I1I1i
     else :
      oo0O00O = 1
      if 2 - 2: i1 / i1i1i1111I * IiIIii11Ii
      if 33 - 33: Iii1i
    elif iI111i1III [ 'RecordType' ] == 3 :
     pass
     if 7 - 7: Ooo0Ooo - Ooo0Ooo / ooo000 - IiIIii11Ii
     if 70 - 70: IIiIIiIi11I1 . i1 % iI1iII1I1I1i / i1i1i1111I
     if 5 - 5: i1iiIII111 . Oo + i1i1i1111I
    else :
     o0O00o = - 1
    if o0O00o >= 0 :
     if 44 - 44: I1Ii1I1 - i1i1i1111I
     if 71 - 71: i1iiIII111
     if 77 - 77: Iii1i - I1Ii1I1 - Ooo0Ooo % Ii / Oo
     if 43 - 43: Ooo0Ooo / oOO
     if 93 - 93: ooOOO % oOo0O00 * i1 + Ii . i1I - oOO
     if 63 - 63: IiIIii11Ii . Iii1i
     OOo0Oo = vwAppConfig . getDateTimeFromStr ( OOo0Oo )
     o000Oo = TDSwiperecord2022 ( f_ReadDate = OOo0Oo , f_CardNO = o0O00o , f_ConsumerID = OOo00oooOoo ,
 f_Character = oo0O00O , f_DoorID = iII11 , f_InOut = iiIIii1Iii ,
 f_Desc = oo , f_ControllerSN = III1i1i1i1Ii1 , f_DoorNO = i1iIi ,
 f_RecordFlashLoc = IiiIIII11III , f_ExtValue = oOOOooo0O )
     db . session . add ( o000Oo )
     if 13 - 13: I1I
     I111IiI = True
     if 22 - 22: i1i1i1111I + Oo - ooo000 + IIiIIiIi11I1 - ooOOO * i1i1i1111I
     if 83 - 83: I1Ii1I1 - ooo000 + I1Ii1I1 + Ii - ooOOO
     if 57 - 57: i1 + i1I + OooOoo . Oo
     if 11 - 11: oOO + i1I - oOO / ooo000 . Ooo0Ooo % oOO
  if I111IiI :
   oOoO0o000 = db . session . commit ( )
   if 74 - 74: OooOoo % iI1iII1I1I1i . I1Ii1I1 / I1I / Ii / Ooo0Ooo
   if 11 - 11: I1I - OooOoo * ooOOO % i1i1i1111I + ooo000 . oOO
   if 51 - 51: ooOOO + iI1iII1I1I1i % i1I1 . I11iiIi11i1I % Ooo0Ooo
   if 15 - 15: OooOoo / i1I % Oo % Oo
   if 73 - 73: oOo0O00
   if 69 - 69: ooOOO - IIiIIiIi11I1 - i1I
@ bp . route ( '/console_searchcontroller' , methods = [ 'POST' ] )
@ login_required
def web_console_searchcontroller ( ) :
 if 78 - 78: I1Ii1I1 . ooo000 + i1I1 / i1I1
 oO0oo0OO = vwAppConfig . parseInt ( request . form . get ( "controllersn" ) )
 iiI1 = oO0oo0OO
 print ( iiI1 )
 if 48 - 48: i1iiIII111
 if 39 - 39: IIiIIiIi11I1 + Oo * i1
 IIiII11I = ( '20' , '58' , 'B4' , '94' , '820000FFFFFFFF01' , '820000FFFFFFFF02' , '820000FFFFFFFF03' , '820000FFFFFFFF04' ,
 'F40000FFFFFFFF55aaaa5592000000000000000000000000000000000000000000000000000000020000200000000000000000000000000000000000000000' ,
 '92' )
 if 18 - 18: iI1iII1I1I1i * ooOOO + Ooo0Ooo
 i1Ii = {
 "jsonrpc" : "2.0" ,
 "method" : "Primit64ByteCommand" ,
 "params" : [ { 'ControllerSN' : iiI1 ,
 'CommandPacket' : WGTools . getarrStringWithsplitDou ( IIiII11I )
 } ] ,
 "id" : "1005"
 }
 iI111i1III = sendByHttpWithMsg ( i1Ii )
 if vwAppConfig . successIsTrue ( iI111i1III ) :
  if 78 - 78: I1I . I1I - IIiIIiIi11I1 - IiIIii11Ii % I11iiIi11i1I . I1Ii1I1
  if 9 - 9: I11iiIi11i1I * OooOoo - I11iiIi11i1I
  iiiiII11II = iI111i1III [ "ReturnPacket" ]
  O00000oO = bytearray ( binascii . unhexlify ( iiiiII11II . replace ( " " , "" ) ) )
  if 73 - 73: I1Ii1I1
 else :
  vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 "{}-Check Controllers" . format ( iiI1 ) ,
 "Communication Failed -2" ) )
  return "Communication Failed -2"
 if O00000oO [ 1 ] == 0x20 :
  i111iI = O00000oO [ 0 : 64 ]
  if 25 - 25: i1 . Ii
  OO0 = (
 "255.255.255.255" , 60000 )
  if 59 - 59: IiIIii11Ii
  oO0oO = "{0:0>2X}{1:0>2X}-{2:0>2X}-{3:0>2X}" . format ( O00000oO [ 64 * 3 + 28 ] ,
 O00000oO [ 64 * 3 + 29 ] , O00000oO [ 64 * 3 + 30 ] ,
 O00000oO [ 64 * 3 + 31 ] )
  Iioo0Oo0oO0 = "{0:0>2X}" . format ( O00000oO [ 64 * 3 + 20 ] )
  for iII11I1iI in range ( 5 ) :
   Iioo0Oo0oO0 += "-{0:0>2X}" . format ( O00000oO [ 64 * 3 + 21 + iII11I1iI ] )
   if 91 - 91: IiIIii11Ii + iI1iII1I1I1i
  ooOo00oOo0Ooo = "V{}.{}[{}]" . format ( O00000oO [ 64 * 3 + 26 ] - ( O00000oO [ 64 * 3 + 26 ] >> 4 ) * 6 ,
 O00000oO [ 64 * 3 + 27 ] - ( O00000oO [ 64 * 3 + 27 ] >> 4 ) * 6 ,
 oO0oO )
  oooOO0OoO00O = ( O00000oO [ 64 * 3 + 26 ] << 8 ) + O00000oO [ 64 * 3 + 27 ]
  o00oOo = O00000oO [
 64 * 3 + 26 ]
  if 50 - 50: I1Ii1I1
  if 74 - 74: i1 / I1I
  if 35 - 35: I11iiIi11i1I - Iii1i . OooOoo - I1Ii1I1 * Iii1i % i1
  i111iI = O00000oO [ 64 * 3 : 64 * 3 + 64 ]
  iiI1 = "{0:d}" . format ( WGTools . getLongByByte ( i111iI , 4 , 4 ) )
  ii1I = "{0:d}.{1:d}.{2:d}.{3:d}" . format ( i111iI [ 8 ] , i111iI [ 9 ] , i111iI [ 10 ] , i111iI [ 11 ] )
  O00OOOOOOoOO0 = "{0:d}.{1:d}.{2:d}.{3:d}" . format ( i111iI [ 12 ] , i111iI [ 13 ] , i111iI [ 14 ] , i111iI [ 15 ] )
  o0O0oOoO = "{0:d}.{1:d}.{2:d}.{3:d}" . format ( i111iI [ 12 + 4 ] , i111iI [ 13 + 4 ] , i111iI [ 14 + 4 ] , i111iI [ 15 + 4 ] )
  if 36 - 36: ooOOO + oOo0O00 + OooOoo / i1 % i1I1 . ooo000
  if 85 - 85: OooOoo * Iii1i * IIiIIiIi11I1
  if 38 - 38: ooo000 - Ii - i1I
  Iioo0Oo0oO0 = "{0:0>2X}-{1:0>2X}-{2:0>2X}-{3:0>2X}-{4:0>2X}-{5:0>2X}" . format ( i111iI [ 20 ] , i111iI [ 21 ] ,
 i111iI [ 22 ] , i111iI [ 23 ] ,
 i111iI [ 24 ] , i111iI [ 25 ] )
  if 91 - 91: i1iiIII111 / i1 * oOO * IIiIIiIi11I1 * IiIIii11Ii
  if 65 - 65: oOO / oOo0O00 / Oo
  if 61 - 61: ooOOO * oOO
  IiiIi1IIIII1 = "V{0:d}.{1:d}[{2:0>2X}{3:0>2X}-{4:0>2X}-{5:0>2X}]" . format ( ( i111iI [ 26 ] & 0xf ) + ( i111iI [ 26 ] >> 4 ) * 10 ,
 ( i111iI [ 27 ] & 0xf ) + (
 ( i111iI [ 27 ] >> 4 ) * 10 ) , i111iI [ 28 ] ,
 i111iI [ 29 ] , i111iI [ 30 ] ,
 i111iI [ 31 ] )
  OOoI1i1I = "Static IP"
  if O00000oO [ 8 * 64 + 14 ] == 0xa5 :
   OOoI1i1I = "DHCP"
   if 68 - 68: Ii - OooOoo / I1I
  i111iI = O00000oO [ 9 * 64 : 10 * 64 ]
  OOoO0ooOO0o = "{0:d}.{1:d}.{2:d}.{3:d}" . format ( i111iI [ 8 ] , i111iI [ 9 ] , i111iI [ 10 ] , i111iI [ 11 ] )
  oO = i111iI [ 12 ] + ( i111iI [ 13 ] << 8 )
  o0oO = "{0:d}.{1:d}.{2:d}.{3:d}" . format ( i111iI [ 16 + 8 ] , i111iI [ 16 + 9 ] , i111iI [ 16 + 10 ] , i111iI [ 16 + 11 ] )
  iI1IIIIIii1 = i111iI [ 16 + 12 ] + ( i111iI [ 16 + 13 ] << 8 )
  O0ooOO0O0O0O = collections . OrderedDict ( )
  if 26 - 26: Iii1i + I11iiIi11i1I + Iii1i / Iii1i * i1 * i1
  if 89 - 89: OooOoo + ooo000 . I11iiIi11i1I
  O0ooOO0O0O0O = ( {

  # I1Ii1I1 + Ii . oOo0O00 + I11iiIi11i1I - i1I1
  # Ooo0Ooo + OooOoo * IIiIIiIi11I1 + I1I + I1Ii1I1
  # i1 . OooOoo / Iii1i / i1I
  # Oo / Ii + ooOOO - i1I1 % Ii
  "SN" : iiI1 ,
  "IP Mode" : OOoI1i1I ,
 "IP" : ii1I ,
  "Netmask" : O00OOOOOOoOO0 ,
 "Gateway" : o0O0oOoO ,
 "MAC" : Iioo0Oo0oO0 ,
  "Driver Version" : ooOo00oOo0Ooo ,
  # Oo . Iii1i * Oo . iI1iII1I1I1i - ooo000
  # oOO
  # OooOoo - Iii1i / oOo0O00
  # Oo * I11iiIi11i1I * i1I1 + i1I1
  # Ooo0Ooo / I11iiIi11i1I . i1I1 * oOo0O00 . Oo . IIiIIiIi11I1
  # I1I % ooOOO
  # IiIIii11Ii / Ooo0Ooo * I1Ii1I1 + oOO . IIiIIiIi11I1
  # IIiIIiIi11I1 * i1iiIII111
  } )
  if 31 - 31: Iii1i
  if OOoO0ooOO0o != "0.0.0.0" :
   O0ooOO0O0O0O [ 'UDP DataServer' ] = "{0:s}:{1:d}" . format ( OOoO0ooOO0o , oO )
  if o0oO != "0.0.0.0" :
   O0ooOO0O0O0O [ 'TCP DataServer' ] = "{0:s}:{1:d}" . format ( o0oO , iI1IIIIIii1 )
  i1Iii1i11iI = O00000oO [ 50 ] & 0x20
  if i1Iii1i11iI > 0 :
   O0ooOO0O0O0O [ 'Wi-Fi' ] = "Extended"
  OOOoo = ''
  OO0Oo0OOo00 = ''
  if 83 - 83: oOo0O00 - ooOOO
  if 60 - 60: Oo
  if 23 - 23: oOo0O00
  if 47 - 47: Ooo0Ooo + Oo * Ii . OooOoo . I1Ii1I1 * i1iiIII111
  if 46 - 46: ooOOO % i1i1i1111I * i1iiIII111 + I1Ii1I1
  OOOoo += "{}:\t{}<br>" . format ( "SN" , iiI1 )
  OO0Oo0OOo00 += "{}-" . format ( iiI1 )
  OOOoo += "{}:\t{}<br>" . format ( "IP Mode" , OOoI1i1I )
  OO0Oo0OOo00 += "{}-" . format ( OOoI1i1I )
  OOOoo += "{}:\t{}<br>" . format ( "IP" , ii1I )
  OO0Oo0OOo00 += "{}-" . format ( ii1I )
  OOOoo += "{}:\t{}<br>" . format ( "Netmask" , O00OOOOOOoOO0 )
  OO0Oo0OOo00 += "{}-" . format ( O00OOOOOOoOO0 )
  OOOoo += "{}:\t{}<br>" . format ( "Gateway" , o0O0oOoO )
  OO0Oo0OOo00 += "{}-" . format ( o0O0oOoO )
  OOOoo += "{}:\t{}<br>" . format ( "MAC" , Iioo0Oo0oO0 )
  OO0Oo0OOo00 += "{}-" . format ( Iioo0Oo0oO0 )
  OOOoo += "{}:\t{}<br>" . format ( "Driver Version" , ooOo00oOo0Ooo )
  OO0Oo0OOo00 += "{}-" . format ( ooOo00oOo0Ooo )
  if OOoO0ooOO0o != "0.0.0.0" :
   if 15 - 15: iI1iII1I1I1i - ooo000 + IIiIIiIi11I1 * Ooo0Ooo
   OOOoo += "{}:\t{}<br>" . format ( "UDP DataServer" ,
 "{0:s}:{1:d}" . format ( OOoO0ooOO0o , oO ) )
   OO0Oo0OOo00 += "{}-" . format ( "{0:s}:{1:d}" . format ( OOoO0ooOO0o , oO ) )
  if o0oO != "0.0.0.0" :
   if 84 - 84: OooOoo . Ii
   OOOoo += "{}:\t{}<br>" . format ( "TCP DataServer" , "{0:s}:{1:d}" . format ( o0oO , iI1IIIIIii1 ) )
   OO0Oo0OOo00 += "{}-" . format ( "{0:s}:{1:d}" . format ( o0oO , iI1IIIIIii1 ) )
  if i1Iii1i11iI > 0 :
   O0ooOO0O0O0O [ 'Wi-Fi' ] = "Extended"
   OOOoo += "{}:\t{}<br>" . format ( "Wi-Fi" , "Extended" )
   OO0Oo0OOo00 += "{}-" . format ( "Wi-FiExtended" )
   if 21 - 21: Ooo0Ooo
  vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 "{}-Check Controllers" . format ( iiI1 ) , OOOoo ) )
  if 76 - 76: iI1iII1I1I1i % i1I1 / IiIIii11Ii - i1I1
  return OOOoo
 vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 "{}-Check Controllers" . format ( iiI1 ) ,
 "Communication Failed-1" ) )
 return ""
 if 4 - 4: OooOoo * IIiIIiIi11I1 - Ooo0Ooo . Ii - ooOOO . i1iiIII111
 if 2 - 2: I11iiIi11i1I * i1I * i1I * i1iiIII111 / I11iiIi11i1I % i1I1
 if 13 - 13: i1 * IiIIii11Ii - ooo000 * OooOoo
@ bp . errorhandler ( CSRFError )
def ii1IIiiIIiII ( e ) :
 return "The session is expired or invalid, please return to the prev page or refresh and try again!"
 if 7 - 7: oOO / ooo000 * i1 - iI1iII1I1I1i . iI1iII1I1I1i
 if 74 - 74: IIiIIiIi11I1 . i1iiIII111 - IIiIIiIi11I1 . Iii1i
@ bp . route ( '/console_monitorInfo' , methods = [ 'POST' ] )
@ login_required
def web_console_monitorInfo ( ) :
 Ii11ii11 = request . form . get ( "swipeinfo" )
 if 82 - 82: oOO % iI1iII1I1I1i / i1iiIII111
 iI111i1III = getNewSwipeUserInfo ( json . loads ( Ii11ii11 ) )
 if iI111i1III != '' :
  return iI111i1III [ 'infoDetailMore' ]
 return iI111i1III
 if 47 - 47: i1
 if 59 - 59: i1I1 % IIiIIiIi11I1 % IiIIii11Ii
@ bp . route ( '/console_getcsrf' , methods = [ 'Get' , 'POST' ] )
@ login_required
def console_getcsrf ( ) :
 iI111i1III = generate_csrf ( )
 if iI111i1III != '' :
  if 92 - 92: Oo . i1 * i1iiIII111 . IiIIii11Ii
  return 'csrf_{}' . format ( iI111i1III )
 return iI111i1III
 if 82 - 82: I11iiIi11i1I % Oo + Ii
 if 22 - 22: Ooo0Ooo / ooOOO . I1I % I1I
class IIi1I ( object ) :
 Rec0Info = 0
 Rec1Pass = 1
 Rec2NoPass = 2
 Rec3Warn = 3
 Rec4Falt = 4
 if 14 - 14: i1I . iI1iII1I1I1i . i1I - I11iiIi11i1I
 if 18 - 18: I11iiIi11i1I . Ii * Ooo0Ooo % i1I
def getNewSwipeUserInfo ( infolist ) :
 if len ( infolist ) :
  if 62 - 62: i1I / OooOoo / ooo000 . i1I1 * i1I1
  if 42 - 42: Ooo0Ooo - i1 % ooo000 + oOo0O00 + iI1iII1I1I1i
  if 18 - 18: i1I1 - I11iiIi11i1I
  if 39 - 39: i1iiIII111 % oOO * I1I * I1I / oOo0O00 % IiIIii11Ii
  if 87 - 87: I1Ii1I1 * I11iiIi11i1I
  if 70 - 70: i1iiIII111 * Oo * oOO + i1I - Ooo0Ooo % oOO
  I111IiI = False
  OO0Oo0OOo00 = ''
  OOOoo = ''
  O0iii1iiIi = IIi1I . Rec0Info
  for iII11I1iI in range ( len ( infolist ) ) :
   iI111i1III = infolist [ iII11I1iI ]
   iiI1 = iI111i1III [ 'SN' ]
   if iiI1 == 0 :
    continue
   OOoO0oOoOo = iI111i1III [ 'DoorNO' ]
   if 37 - 37: OooOoo + oOo0O00 . oOO / IiIIii11Ii . Oo - i1I1
   if 87 - 87: i1 % oOO * i1 - oOo0O00 % Ii * ooo000
   Oo0O0o0oO000 = db . session . query ( TBDoor . f_DoorName , TBController . f_ControllerSN ) . join ( TBDoor ,
 TBDoor . f_ControllerID == TBController . f_ControllerID ) . filter (
 TBController . f_ControllerSN == iiI1 ) . filter ( TBDoor . f_DoorNO == OOoO0oOoOo )
   O000oO = Oo0O0o0oO000 . first ( )
   oo00 = 0
   if O000oO is not None :
    OooOO00o = O000oO [ 0 ]
   else :
    OooOO00o = None
    if 50 - 50: i1iiIII111 * Ii % ooOOO . I1I
   if OooOO00o is not None :
    i1iIi = OOoO0oOoOo
    OOo0Oo = time . strftime ( '%Y-%m-%d %H:%M:%S' )
    o0O00o , OOo00oooOoo , oo0O00O , iiIIii1Iii = 0 , 0 , 0 , 0
    III1i1i1i1Ii1 , IiiIIII11III = 0 , 0
    if 80 - 80: IiIIii11Ii / oOO % i1I1 * I1I
    if 100 - 100: oOo0O00 / I1Ii1I1 - i1i1i1111I * I1Ii1I1 / I11iiIi11i1I * Oo
    oOOOooo0O = 0
    if 49 - 49: Ooo0Ooo
    if 36 - 36: OooOoo + i1I / Iii1i + iI1iII1I1I1i + OooOoo
    OOo0Oo = iI111i1III [ 'Time' ]
    III1i1i1i1Ii1 = iiI1
    iiIIii1Iii = 1
    iII11 = oo00
    if 6 - 6: i1I1 + Ii
    IiiIIII11III = iI111i1III [ "RecordIndex" ]
    oo = iI111i1III [ "Description" ]
    if iI111i1III [ 'RecordType' ] == 1 :
     o0O00o = iI111i1III [ 'CardNO' ]
     if 100 - 100: oOo0O00 % i1I - IiIIii11Ii % i1iiIII111 . i1 % I1Ii1I1
     OOoooOOOo = ""
     iIII1IiiIIiI = ""
     i1iI1II1II11 = ""
     if 67 - 67: I11iiIi11i1I
     if 21 - 21: oOO % i1i1i1111I - i1 + I1I
     o0O0oooo0 = db . session . query ( TBConsumer . f_ConsumerID , TBConsumer . f_ConsumerNO ,
 TBConsumer . f_ConsumerName ,
 TBConsumer . f_CardNO , TBGroup . f_GroupName ) . join ( TBGroup ,
 TBConsumer . f_GroupID == TBGroup . f_GroupID ,
 isouter = True ) . filter (
 TBConsumer . f_CardNO == iI111i1III [ 'CardNO' ] ) . first ( )
     if 85 - 85: IiIIii11Ii + I1I + i1I1
     if o0O0oooo0 is not None :
      OOo00oooOoo = o0O0oooo0 [ 0 ]
      OOoooOOOo = o0O0oooo0 [ 1 ]
      iIII1IiiIIiI = o0O0oooo0 [ 2 ]
      i1iI1II1II11 = o0O0oooo0 [ 3 ] if o0O0oooo0 [ 3 ] is not None else ""
     OO0Oo0OOo00 = "{}-{}-{}-{}-{}-{}-{}-{}" . format (
 iI111i1III [ 'CardNO' ] , OOoooOOOo , iIII1IiiIIiI , i1iI1II1II11 , iI111i1III [ 'Time' ] , OooOO00o , iI111i1III [ 'InExit' ] ,
 iI111i1III [ 'Description' ]
 )
     OOOoo = "CardNO:\t{}\r\n" . format ( iI111i1III [ 'CardNO' ] ) + "User ID:\t{}\r\n" . format (
 OOoooOOOo ) + "Name:\t{}\r\n" . format ( iIII1IiiIIiI ) + "Department:\t{}\r\n" . format (
 i1iI1II1II11 ) + "Time:\t{}\r\n" . format ( iI111i1III [ 'Time' ] ) + "Addr:\t{}-{}\r\n" . format ( OooOO00o , iI111i1III [
 'InExit' ] ) + "Status:\t{}" . format ( iI111i1III [ 'Description' ] )
     if iI111i1III [ 'Valid' ] == 'Pass' :
      oo0O00O = 1
      O0iii1iiIi = IIi1I . Rec1Pass
     else :
      O0iii1iiIi = IIi1I . Rec2NoPass
     if iI111i1III [ 'InExit' ] == "Exit" :
      iiIIii1Iii = 2
      if 68 - 68: Iii1i % IiIIii11Ii . i1 - i1I1
      if 80 - 80: i1iiIII111 . ooo000
      if 15 - 15: oOO + oOo0O00 * I11iiIi11i1I . IiIIii11Ii
      if 66 - 66: IIiIIiIi11I1 - oOo0O00 . I1I * I11iiIi11i1I + i1i1i1111I
      if 13 - 13: oOO % Iii1i
      if 81 - 81: I1I
    elif iI111i1III [ 'RecordType' ] == 2 :
     oo0O00O = 1
     if 'CardNO' in iI111i1III . keys ( ) :
      o0O00o = iI111i1III [ 'CardNO' ]
      if 86 - 86: Ooo0Ooo / I1I . Ooo0Ooo % i1i1i1111I * OooOoo * Iii1i
      if 59 - 59: Ii + i1i1i1111I . I1Ii1I1 . oOO + i1I . i1
      if 34 - 34: iI1iII1I1I1i - ooo000 * i1iiIII111 - Iii1i
      if 50 - 50: oOO . i1I1 . i1I . i1i1i1111I . I11iiIi11i1I + Oo
      if 38 - 38: i1I1 + oOo0O00 . ooo000 - Iii1i - I1Ii1I1 - oOO
      if 29 - 29: ooo000 * oOO
      if 38 - 38: oOo0O00 / IiIIii11Ii * oOO . OooOoo % Ii . Iii1i
      o0O0oooo0 = db . session . query ( TBConsumer . f_ConsumerID , TBConsumer . f_ConsumerNO ,
 TBConsumer . f_ConsumerName ,
 TBConsumer . f_CardNO , TBGroup . f_GroupName ) . join ( TBGroup ,
 TBConsumer . f_GroupID == TBGroup . f_GroupID ,
 isouter = True ) . filter (
 TBConsumer . f_CardNO == iI111i1III [ 'CardNO' ] ) . first ( )
      if 74 - 74: oOO - i1i1i1111I % I1I + IiIIii11Ii * I1I
      if o0O0oooo0 is not None :
       OOoooOOOo = o0O0oooo0 [ 1 ]
       iIII1IiiIIiI = o0O0oooo0 [ 2 ]
       i1iI1II1II11 = o0O0oooo0 [ 3 ] if o0O0oooo0 [ 3 ] is not None else ""
       OO0Oo0OOo00 = "{}-{}-{}-{}-{}-{}-{}" . format ( iI111i1III [ 'CardNO' ] , OOoooOOOo , iIII1IiiIIiI , i1iI1II1II11 ,
 iI111i1III [ 'Time' ] , OooOO00o , iI111i1III [ 'Description' ] )
       OOOoo = "CardNO:\t{}\r\n" . format ( iI111i1III [ 'CardNO' ] ) + "User ID:\t{}\r\n" . format (
 OOoooOOOo ) + "Name:\t{}\r\n" . format ( iIII1IiiIIiI ) + "Department:\t{}\r\n" . format (
 i1iI1II1II11 ) + "Time:\t{}\r\n" . format ( iI111i1III [ 'Time' ] ) + "Addr:\t{}\r\n" . format (
 OooOO00o ) + "Status:\t{}" . format ( iI111i1III [ 'Description' ] )
      else :
       if 53 - 53: OooOoo % I1Ii1I1 / i1I1 / I1I + I1Ii1I1 . i1I
       if 7 - 7: oOO - oOo0O00 . i1i1i1111I * Oo + I1I
       OO0Oo0OOo00 = "{}-{}-{}" . format ( iI111i1III [ 'Time' ] , OooOO00o , iI111i1III [ 'Description' ] )
       OOOoo = "Time:\t{}\r\n" . format ( iI111i1III [ 'Time' ] ) + "Addr:\t{}\r\n" . format (
 OooOO00o ) + "Status:\t{}" . format ( iI111i1III [ 'Description' ] )
       if 93 - 93: i1iiIII111 - OooOoo + i1 * oOo0O00 . i1I1
     else :
      OO0Oo0OOo00 = "{}-{}-{}" . format ( iI111i1III [ 'Time' ] , OooOO00o , iI111i1III [ 'Description' ] )
      OOOoo = "Time:\t{}\r\n" . format ( iI111i1III [ 'Time' ] ) + "Addr:\t{}\r\n" . format (
 OooOO00o ) + "Status:\t{}" . format ( iI111i1III [ 'Description' ] )
     O0iii1iiIi = IIi1I . Rec3Warn
     if 9 - 9: IIiIIiIi11I1 + iI1iII1I1I1i
     if 43 - 43: oOo0O00 * i1I * i1I / IiIIii11Ii % i1iiIII111
    elif iI111i1III [ 'RecordType' ] == 3 :
     O0iii1iiIi = IIi1I . Rec4Falt
     OO0Oo0OOo00 = "{}-{}-{}" . format ( iI111i1III [ 'Time' ] , OooOO00o , iI111i1III [ 'Description' ] )
     OOOoo = "Time:\t{}\r\n" . format ( iI111i1III [ 'Time' ] ) + "Addr:\t{}\r\n" . format (
 OooOO00o ) + "Status:\t{}" . format ( iI111i1III [ 'Description' ] )
     if 55 - 55: i1iiIII111 . i1
     if 29 - 29: Ooo0Ooo * IiIIii11Ii + i1iiIII111 / iI1iII1I1I1i - IiIIii11Ii - oOo0O00
     if 63 - 63: I1Ii1I1 . i1I1 * ooOOO . oOO / I1I
    else :
     o0O00o = - 1
  if OO0Oo0OOo00 != '' :
   return { "infoSimple" : OO0Oo0OOo00 , "infoDetailMore" : OOOoo , "recordtype" : O0iii1iiIi }
  return ''
  if 34 - 34: i1i1i1111I * i1i1i1111I * I11iiIi11i1I . Iii1i * i1I % ooo000
  if 99 - 99: Ii / ooOOO % oOO % OooOoo - IiIIii11Ii
  if 51 - 51: oOo0O00 % OooOoo
  if 60 - 60: i1i1i1111I % IiIIii11Ii - Iii1i % i1 * i1I1
  if 88 - 88: OooOoo % iI1iII1I1I1i
  if 21 - 21: i1I % OooOoo
  if 95 - 95: IiIIii11Ii - i1 . i1 - ooOOO . i1 + Ii
  if 86 - 86: IiIIii11Ii % ooo000
  if 61 - 61: Ii . i1iiIII111 * I11iiIi11i1I . ooOOO
  if 95 - 95: oOO % I1Ii1I1 % ooo000
  if 84 - 84: i1I + i1i1i1111I * ooOOO % ooo000
def IIII1i1 ( address ) :
 if not address :
  return False
  if 18 - 18: i1 / I11iiIi11i1I . ooOOO * I1I
 iI11 = "^((2[0-4]\d|25[0-5]|[01]?\d\d?)\.){3}(2[0-4]\d|25[0-5]|[01]?\d\d?)$"
 if not re . match ( iI11 , address ) :
  return False
 return True
 if 16 - 16: Ooo0Ooo / Oo + IIiIIiIi11I1 - I1I - I1Ii1I1 % Ooo0Ooo
 if 3 - 3: OooOoo . i1I
def i1i1iiiIi1I1 ( address ) :
 if not address :
  return False
  if 73 - 73: oOo0O00 . I1I . i1I1 - IIiIIiIi11I1 - i1 / Ooo0Ooo
 iI11 = "^((2[0-4]\d|25[0-5]|[01]?\d\d?)\.){3}(2[0-4]\d|25[0-5]|[01]?\d\d?)$"
 if not re . match ( iI11 , address ) :
  return False
 i11Ii11II11 = address . split ( '.' )
 iIiiii11 = bin ( int ( i11Ii11II11 [ 0 ] ) ) . replace ( '0b' , '' )
 oooO00o00oo = bin ( int ( i11Ii11II11 [ 1 ] ) ) . replace ( '0b' , '' )
 o0o00O0OOo0 = bin ( int ( i11Ii11II11 [ 2 ] ) ) . replace ( '0b' , '' )
 oOO0000oO = bin ( int ( i11Ii11II11 [ 3 ] ) ) . replace ( '0b' , '' )
 IiiI11IIi = "{0}{1}{2}{3}" . format ( iIiiii11 , oooO00o00oo , o0o00O0OOo0 , oOO0000oO )
 if IiiI11IIi . find ( '01' ) != - 1 :
  return False
 return True
 if 1 - 1: Iii1i * I11iiIi11i1I % I11iiIi11i1I . ooo000 . I1I * i1iiIII111
 if 53 - 53: OooOoo . i1I - ooOOO
 if 34 - 34: i1I - i1I1 + ooo000 + Ooo0Ooo / oOO
def o00OOO0 ( address ) :
 Oo0o0oO0ooo0O = 0
 i11Ii11II11 = address . split ( '.' )
 oO0o = False
 for i1IiiIiIi in i11Ii11II11 :
  I111I11i = bin ( int ( i1IiiIiIi ) ) . replace ( '0b' , '' )
  for Iii11Iii1 in I111I11i :
   if int ( Iii11Iii1 ) == 1 :
    Oo0o0oO0ooo0O += 1
   if int ( Iii11Iii1 ) == 0 :
    oO0o = True
    break
  if oO0o :
   break
 return Oo0o0oO0ooo0O
 if 66 - 66: i1 * I1Ii1I1 % Ii * i1 + Iii1i
 if 21 - 21: ooOOO
 if 100 - 100: ooo000 + i1I - I11iiIi11i1I / Iii1i
@ bp . route ( '/edit_netconfigure' , methods = [ 'POST' ] )
@ login_required
def web_edit_netconfigure ( ) :
 if 95 - 95: i1i1i1111I . oOo0O00 % oOO * IiIIii11Ii % ooOOO + i1
 if 78 - 78: ooo000 - i1I
 if 1 - 1: Ooo0Ooo / Oo % oOO
 if 10 - 10: i1iiIII111 + I11iiIi11i1I . oOO + ooOOO % iI1iII1I1I1i
 if 49 - 49: i1 - iI1iII1I1I1i + iI1iII1I1I1i * Iii1i % IIiIIiIi11I1
 if 15 - 15: ooo000 . i1 * i1
 if 41 - 41: I11iiIi11i1I + Iii1i % ooOOO * i1
 if 37 - 37: ooo000
 if 87 - 87: i1i1i1111I + I1Ii1I1 % i1iiIII111 - I1I + ooOOO % I1Ii1I1
 if 96 - 96: IIiIIiIi11I1 / I1I * i1 / I1I + I1I / i1
 if 80 - 80: Oo / i1i1i1111I . IIiIIiIi11I1
 if 79 - 79: oOO
 iI111i1III = "OK"
 if 6 - 6: i1I1 + IIiIIiIi11I1 + ooOOO % IIiIIiIi11I1
 III1i1i1i1Ii1 = request . form . get ( "f_ControllerSN" )
 Ii1ii1II = request . form . get ( "f_MAC" )
 I1iIi11I = request . form . get ( "f_DHCP" )
 o0IiII1Ii1IiI = request . form . get ( "f_IP" )
 OoOOoO0 = request . form . get ( "f_MASK" )
 OOOo0o00 = request . form . get ( "f_Gateway" )
 if 30 - 30: ooOOO
 Iii1iIii = request . form . get ( "f_UdpServerIP" )
 O000 = request . form . get ( "f_UdpServerPort" )
 OO00oO = request . form . get ( "f_TcpServerIP" )
 ii = request . form . get ( "f_TcpServerPort" )
 if I1iIi11I == '0' :
  if not IIII1i1 ( o0IiII1Ii1IiI ) :
   iI111i1III = ( "IP {} " + " invalid. please input valid value" . format ( o0IiII1Ii1IiI ) )
   return iI111i1III
  if not ( i1i1iiiIi1I1 ( OoOOoO0 ) and o00OOO0 ( OoOOoO0 ) < 32 ) :
   iI111i1III = "Netmask {}  " + " invalid. please input valid value" . format ( OoOOoO0 )
   return iI111i1III
  if not IIII1i1 ( OOOo0o00 ) :
   iI111i1III = "Gateway {}   invalid. please input valid value" . format ( OOOo0o00 )
   return iI111i1III
 if Iii1iIii != "" :
  if not IIII1i1 ( Iii1iIii ) :
   iI111i1III = "UDP DataServerIP {}  invalid. please input valid value" . format ( Iii1iIii )
   return iI111i1III
  if vwAppConfig . parseInt ( O000 ) <= 0 :
   iI111i1III = "UDP DataServer端口 {}  invalid. please input valid value" . format ( O000 )
   return iI111i1III
 if OO00oO != "" :
  if not IIII1i1 ( OO00oO ) :
   iI111i1III = "TCP DataServerIP {}  invalid. please input valid value" . format ( OO00oO )
   return iI111i1III
  if vwAppConfig . parseInt ( ii ) <= 0 :
   iI111i1III = "TCP DataServer端口 {}  invalid. please input valid value" . format ( ii )
   return iI111i1III
 vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 "Edit Controller Net Configuration {} -- Start" . format ( III1i1i1i1Ii1 ) ,
 request . form ) )
 if 33 - 33: Oo * i1iiIII111 - IiIIii11Ii + IiIIii11Ii
 if 72 - 72: IiIIii11Ii + Ooo0Ooo . IiIIii11Ii . i1I1 * I1I
 if 74 - 74: oOO * oOo0O00 / i1iiIII111 + I11iiIi11i1I * IIiIIiIi11I1
 if 100 - 100: i1i1i1111I - i1I1 - iI1iII1I1I1i + OooOoo * i1iiIII111 / Ooo0Ooo
 if 81 - 81: ooo000 % i1i1i1111I . i1iiIII111 / i1iiIII111 / i1iiIII111
 if 84 - 84: ooOOO * ooo000 % ooOOO
 if 57 - 57: i1I * iI1iII1I1I1i % Ooo0Ooo
 if 22 - 22: OooOoo . i1
 if 85 - 85: i1i1i1111I * I1Ii1I1 / ooo000
 IIiII11I = (
 '20' , '58' , 'B4' , '94' , '820000FFFFFFFF01' , '820000FFFFFFFF02' , '820000FFFFFFFF03' , '820000FFFFFFFF04' )
 IIiII11I = ( '20' , '58' , 'B4' , '94' , '820000FFFFFFFF01' , '820000FFFFFFFF02' , '820000FFFFFFFF03' , '820000FFFFFFFF04' ,
 'F40000FFFFFFFF55aaaa5592000000000000000000000000000000000000000000000000000000020000200000000000000000000000000000000000000000' ,
 '92' )
 iI1 = 'F20000FFFFFFFF55aaaa559a0a5' . ljust ( 126 , '0' )
 iI1 = 'F20000FFFFFFFF55aaaa559a0a500000000000000000000000000000000000000000000000000020000200000000000000000000000000000000000000000' ,
 if 7 - 7: ooo000
 if 68 - 68: Oo
 o0O = "900000FFFFFFFF"
 o0OO0 = Iii1iIii
 iiii1IIII1 = O000
 O00o = 30
 if len ( o0OO0 ) == 0 :
  o0OO0 = "0.0.0.0"
  iiii1IIII1 = "0"
 if len ( iiii1IIII1 ) == 0 :
  iiii1IIII1 = '61005'
 O000OOO0oo = o0OO0 . split ( "." )
 for O00OOo0 in O000OOO0oo :
  o0O += WGTools . getHexString1Byte ( int ( O00OOo0 ) )
 o0O += WGTools . getHexString2Byte ( int ( iiii1IIII1 ) )
 o0O += WGTools . getHexString1Byte ( int ( O00o ) )
 o0O += "00"
 o0O += "00"
 o0O += "01"
 o0O += "000000000000"
 o0O += ""
 if 57 - 57: Ooo0Ooo + OooOoo + oOo0O00
 o0OO0 = OO00oO
 iiii1IIII1 = ii
 O00o = 30
 if len ( o0OO0 ) == 0 :
  o0OO0 = "0.0.0.0"
  iiii1IIII1 = "0"
 if len ( iiii1IIII1 ) == 0 :
  iiii1IIII1 = '61005'
 O000OOO0oo = o0OO0 . split ( "." )
 for O00OOo0 in O000OOO0oo :
  o0O += WGTools . getHexString1Byte ( int ( O00OOo0 ) )
 o0O += WGTools . getHexString2Byte ( int ( iiii1IIII1 ) )
 o0O += "00"
 o0O += "00"
 o0O += "01"
 iiIII1i1II = "F20000FFFFFFFF55AAAA559A01A5" . ljust ( 126 , '0' )
 oO0oo0Oo = "F20000FFFFFFFF55AAAA55FFFFFF"
 if 53 - 53: ooo000 - I1Ii1I1 / ooo000 * i1 - ooOOO
 if 11 - 11: i1 * i1I1 % ooOOO * oOo0O00
 if 84 - 84: ooOOO % I1I - I1Ii1I1 . oOo0O00 / iI1iII1I1I1i . i1I1
 if 58 - 58: i1I1 * I1I - i1iiIII111
 if 3 - 3: oOO . Iii1i
 IIiII11I = ( o0O . ljust ( 126 , '0' ) , iiIII1i1II . ljust ( 126 , '0' ) )
 iiI1 = vwAppConfig . parseInt ( III1i1i1i1Ii1 )
 i1Ii = {
 "jsonrpc" : "2.0" ,
 "method" : "Primit64ByteCommand" ,
 "params" : [ { 'ControllerSN' : iiI1 ,
 'CommandPacket' : WGTools . getarrStringWithsplitDou ( IIiII11I )
 } ] ,
 "id" : "1005"
 }
 iIi1I1 = sendByHttpWithMsg ( i1Ii )
 if vwAppConfig . successIsTrue ( iIi1I1 ) :
  if 2 - 2: OooOoo . Iii1i
  if 64 - 64: Ooo0Ooo + oOo0O00
  iiiiII11II = iIi1I1 [ "ReturnPacket" ]
  if 64 - 64: Ii - i1i1i1111I + OooOoo
  if I1iIi11I == '0' :
   o0O = "960000FFFFFFFF"
   O000OOO0oo = o0IiII1Ii1IiI . split ( "." )
   for O00OOo0 in O000OOO0oo :
    o0O += WGTools . getHexString1Byte ( int ( O00OOo0 ) )
   Ii1IiiII = OoOOoO0 . split ( "." )
   for O00OOo0 in Ii1IiiII :
    o0O += WGTools . getHexString1Byte ( int ( O00OOo0 ) )
   iiIIi1iiI1i11 = OOOo0o00 . split ( "." )
   for O00OOo0 in iiIIi1iiI1i11 :
    o0O += WGTools . getHexString1Byte ( int ( O00OOo0 ) )
   o0O += "55aaaa55"
  else :
   if 27 - 27: oOo0O00 - I1Ii1I1 + Ii * oOO
   o0O = "960000FFFFFFFF00000000000000000000000055AAAA55"
  iiIII1i1II = "F20000FFFFFFFF55AAAA55FFFFFF"
  IIiII11I = ( o0O . ljust ( 126 , '0' ) , iiIII1i1II . ljust ( 126 , '0' ) )
  i1Ii = {
 "jsonrpc" : "2.0" ,
 "method" : "Primit64ByteCommand" ,
 "params" : [ { 'ControllerSN' : iiI1 ,
 'CommandPacket' : WGTools . getarrStringWithsplitDou ( IIiII11I )
 } ] ,
 "id" : "1005"
 }
  iIi1I1 = sendByHttpWithMsg ( i1Ii , 1 )
  if 67 - 67: ooOOO
 else :
  return "Communication Failed -2"
 vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 "Edit Controller Net Configuration {}" . format ( III1i1i1i1Ii1 ) ,
 iI111i1III ) )
 return iI111i1III
 if 62 - 62: I1I + Ii + I1I * i1 . Ooo0Ooo * i1iiIII111
 if 2 - 2: i1I + Oo
@ bp . route ( '/edit_wifinetconfigure' , methods = [ 'POST' ] )
@ login_required
def web_edit_wifinetconfigure ( ) :
 if 51 - 51: Ii . i1I
 if 89 - 89: i1I1 * IiIIii11Ii / i1 . I1Ii1I1
 if 64 - 64: i1I1
 if 44 - 44: Ii . OooOoo + oOO * OooOoo . i1 - i1iiIII111
 if 72 - 72: iI1iII1I1I1i + I1I * ooo000 . OooOoo + Ii + IIiIIiIi11I1
 iI111i1III = "OK"
 if 91 - 91: oOo0O00 % IIiIIiIi11I1 % i1I / I1Ii1I1
 III1i1i1i1Ii1 = request . form . get ( "f_Wi_Fi_ControllerSN" )
 OOO00oo0oOOO0 = request . form . get ( "f_Wi_Fi_Name" )
 O0o0 = request . form . get ( "f_Wi_Fi_Password" )
 OO00oO = request . form . get ( "f_Wi_Fi_TcpServerIP" )
 ii = request . form . get ( "f_Wi_Fi_TcpServerPort" )
 Iii1iIii = request . form . get ( "f_Wi_Fi_UdpServerIP" )
 O000 = request . form . get ( "f_Wi_Fi_UdpServerPort" )
 if 47 - 47: i1iiIII111 / i1i1i1111I * oOO * I1I - I11iiIi11i1I
 if 88 - 88: OooOoo % oOo0O00 % Ooo0Ooo + i1iiIII111
 if Iii1iIii != "" :
  if not IIII1i1 ( Iii1iIii ) :
   iI111i1III = "UDP DataServerIP {}  invalid. please input valid value" . format ( Iii1iIii )
   return iI111i1III
  if vwAppConfig . parseInt ( O000 ) <= 0 :
   iI111i1III = "UDP DataServer端口 {}  invalid. please input valid value" . format ( O000 )
   return iI111i1III
   if 15 - 15: I11iiIi11i1I
   if 85 - 85: Ii
   if 17 - 17: I1I . Oo
 if OO00oO != "" :
  if not IIII1i1 ( OO00oO ) :
   iI111i1III = "TCP DataServerIP {}  invalid. please input valid value" . format ( OO00oO )
   return iI111i1III
  if vwAppConfig . parseInt ( ii ) <= 0 :
   iI111i1III = "TCP DataServer端口 {}  invalid. please input valid value" . format ( ii )
   return iI111i1III
 else :
  iI111i1III = "请输入TCP DataServerIP" . format ( "" )
  return iI111i1III
  if 63 - 63: Ii . i1I
 vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 "Wi-Fi Configuration {} -- Start" . format ( III1i1i1i1Ii1 ) ,
 request . form ) )
 if 83 - 83: IIiIIiIi11I1 * i1I1 % i1I * ooOOO
 o0O = "900000FFFFFFFF"
 o0OO0 = Iii1iIii
 iiii1IIII1 = O000
 O00o = 30
 if len ( o0OO0 ) == 0 :
  o0OO0 = "0.0.0.0"
  iiii1IIII1 = "0"
 if len ( iiii1IIII1 ) == 0 :
  iiii1IIII1 = '61005'
 O000OOO0oo = o0OO0 . split ( "." )
 for O00OOo0 in O000OOO0oo :
  o0O += WGTools . getHexString1Byte ( int ( O00OOo0 ) )
 o0O += WGTools . getHexString2Byte ( int ( iiii1IIII1 ) )
 o0O += WGTools . getHexString1Byte ( int ( O00o ) )
 o0O += "00"
 o0O += "00"
 o0O += "01"
 o0O += "000000000000"
 o0O += ""
 if 7 - 7: i1I1 / i1i1i1111I * Iii1i
 o0OO0 = OO00oO
 iiii1IIII1 = ii
 O00o = 30
 if len ( o0OO0 ) == 0 :
  o0OO0 = "0.0.0.0"
  iiii1IIII1 = "0"
 if len ( iiii1IIII1 ) == 0 :
  iiii1IIII1 = '61005'
 O000OOO0oo = o0OO0 . split ( "." )
 for O00OOo0 in O000OOO0oo :
  o0O += WGTools . getHexString1Byte ( int ( O00OOo0 ) )
 o0O += WGTools . getHexString2Byte ( int ( iiii1IIII1 ) )
 o0O += "00"
 o0O += "00"
 o0O += "01"
 if 27 - 27: i1i1i1111I - Ii - oOO + Ooo0Ooo * Ii + i1I1
 iiIII1i1II = "F20000FFFFFFFF55AAAA559A01A5" . ljust ( 126 , '0' )
 oO0oo0Oo = "F20000FFFFFFFF55AAAA55FFFFFF"
 iiIII1i1II = "F80000FFFFFFFFAA5555AA"
 ooOoo0oo0o0Oo = OOO00oo0oOOO0 . encode ( 'utf-8' )
 I11ii1IiIii = 0
 for O00OOo0 in ooOoo0oo0o0Oo :
  iiIII1i1II += WGTools . getHexString1Byte ( int ( O00OOo0 ) )
  I11ii1IiIii = I11ii1IiIii + 1
  if I11ii1IiIii == 28 :
   break
 iiIII1i1II = iiIII1i1II . ljust ( 43 * 2 , '0' )
 i1i111I1i11 = O0o0 . encode ( 'utf-8' )
 I11ii1IiIii = 0
 for O00OOo0 in i1i111I1i11 :
  iiIII1i1II += WGTools . getHexString1Byte ( int ( O00OOo0 ) )
  I11ii1IiIii = I11ii1IiIii + 1
  if I11ii1IiIii == 16 :
   break
 iiIII1i1II = iiIII1i1II . ljust ( 59 * 2 , '0' )
 if len ( ooOoo0oo0o0Oo ) > 28 :
  for O00OOo0 in ooOoo0oo0o0Oo :
   if I11ii1IiIii >= 28 :
    iiIII1i1II += WGTools . getHexString1Byte ( int ( O00OOo0 ) )
   I11ii1IiIii = I11ii1IiIii + 1
   if I11ii1IiIii == 32 :
    break
 iiIII1i1II = iiIII1i1II . ljust ( 63 * 2 , '0' )
 if 46 - 46: Ooo0Ooo - I1Ii1I1 . oOO / I11iiIi11i1I - I1Ii1I1 + oOO
 if 77 - 77: i1iiIII111 + i1iiIII111 % Ooo0Ooo + Ooo0Ooo
 if 93 - 93: i1 % oOO % I1I
 if 49 - 49: ooOOO * iI1iII1I1I1i + ooo000 - Ii . oOo0O00
 if 77 - 77: I11iiIi11i1I
 if 18 - 18: oOo0O00 . I1I / i1iiIII111
 if 3 - 3: oOO + oOO % i1I % Oo / iI1iII1I1I1i . IiIIii11Ii
 iiI1 = vwAppConfig . parseInt ( III1i1i1i1Ii1 )
 i1Ii = {
 "jsonrpc" : "2.0" ,
 "method" : "Primit64ByteCommand" ,
 "params" : [ { 'ControllerSN' : iiI1 ,
 'CommandPacket' : '17{}' . format ( o0O . ljust ( 126 , '0' ) ) ,
 } ] ,
 "id" : "1005"
 }
 iIi1I1 = sendByHttpWithMsg ( i1Ii )
 if vwAppConfig . successIsTrue ( iIi1I1 ) :
  iI1iiI = "F20000FFFFFFFF55AAAA55FFFFFF"
  IIiII11I = ( iiIII1i1II . ljust ( 126 , '0' ) , iI1iiI . ljust ( 126 , '0' ) )
  if 39 - 39: i1I
  i1Ii = {
 "jsonrpc" : "2.0" ,
 "method" : "Primit64ByteCommand" ,
 "params" : [ { 'ControllerSN' : iiI1 ,
 'CommandPacket' : WGTools . getarrStringWithsplitDou ( IIiII11I )
 } ] ,
 "id" : "1005"
 }
  iIi1I1 = sendByHttpWithMsg ( i1Ii , 1 )
  if 52 - 52: i1i1i1111I / i1iiIII111 * I1Ii1I1 - i1I - Oo
 else :
  return "Communication Failed -2"
 vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 "Wi-Fi Configuration {}" . format ( III1i1i1i1Ii1 ) , iI111i1III ) )
 return iI111i1III
 if 77 - 77: Ii + i1I * i1i1i1111I - i1iiIII111 . Ooo0Ooo + Ooo0Ooo
 if 16 - 16: i1I1 * Iii1i
 if 82 - 82: Ii - I11iiIi11i1I + i1iiIII111 . i1I % i1iiIII111 / I11iiIi11i1I
 if 90 - 90: Ii / ooo000
 if 58 - 58: I11iiIi11i1I % i1 . oOo0O00 - OooOoo - OooOoo
 if 44 - 44: IIiIIiIi11I1
 if 74 - 74: oOO . ooOOO - ooo000 . Ooo0Ooo % OooOoo * OooOoo
 if 62 - 62: IIiIIiIi11I1 / i1I - oOO / I11iiIi11i1I % i1
 if 32 - 32: ooOOO
 if 100 - 100: i1I + Oo . Ooo0Ooo * Ooo0Ooo
 if 47 - 47: i1iiIII111 / i1I1 + Iii1i
 if 99 - 99: IiIIii11Ii / iI1iII1I1I1i % i1I1
 if 19 - 19: i1 . IiIIii11Ii / i1i1i1111I / Oo
 if 95 - 95: i1
 if 80 - 80: Iii1i + i1iiIII111
 if 89 - 89: oOo0O00
 if 58 - 58: i1iiIII111 . oOO / I1I / oOO
 if 67 - 67: IIiIIiIi11I1 % OooOoo % Iii1i
 if 49 - 49: I11iiIi11i1I * ooOOO . Ii / I1I + i1I1
 if 35 - 35: iI1iII1I1I1i
 if 84 - 84: i1i1i1111I
 if 50 - 50: IiIIii11Ii + Iii1i . ooo000 + ooo000 / Oo % i1iiIII111
 if 63 - 63: i1i1i1111I % I1I / iI1iII1I1I1i % Iii1i % Ii
# dd678faae9ac167bc83abf78e5cb2f3f0688d3a3
