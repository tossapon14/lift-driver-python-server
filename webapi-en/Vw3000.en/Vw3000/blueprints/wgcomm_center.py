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
if 84 - 84: ooo000 - Ooo0Ooo + iI1iII1I1I1i . IIiIIiIi11I1
from blueprints . wgcomm_console import WGControllerCenter2023 , sendByHttp , sendByHttpWithMsg
from exts import db
from decorators import login_required
from models . iccard import *
from vwAppConfig import WGTools
from vwAppConfigParam import vwAppConfigParam
import vwAppConfig
if 98 - 98: I11iiIi11i1I % oOO
__all__ = [
 "bp" ,
 "web_console_center_list" ,
 "opendoorSingle" ,
 "web_console_checkcontroller_getselected" ,
 "web_console_remoteopendoor_getselected" ,

# i1I . i1I1
]
if 22 - 22: i1I1 % I1I - oOO
bp = Blueprint ( 'wgcomm_center' , __name__ , url_prefix = '/' )
if 97 - 97: I1I * oOo0O00 * IiIIii11Ii - I11iiIi11i1I - Oo - i1
if 29 - 29: i1iiIII111
if 3 - 3: i1 % i1 % i1i1i1111I . Ii * i1
@ bp . route ( '/console_center' , methods = [ 'GET' , 'POST' ] )
@ login_required
def web_console_center_list ( ) :
 ii1iI1I = db . session . query ( TBDoor . f_DoorID , TBDoor . f_DoorName , TBDoor . f_DoorNO , TBController . f_ControllerSN ,
 ) . join ( TBController , TBController . f_ControllerID == TBDoor . f_ControllerID ) . order_by (
 TBDoor . f_DoorName )
 i11IiIIiii1II = ii1iI1I . all ( )
 if 55 - 55: Ii - Oo * ooo000 . i1iiIII111
 if 14 - 14: I1I / oOO
 if 58 - 58: I1Ii1I1 - ooOOO
 if 60 - 60: iI1iII1I1I1i . oOO
 if 13 - 13: oOO
 if 2 - 2: i1
 IIiIiiIiI = {

 "objlistDoor" : i11IiIIiii1II ,
 "deleteUrl" : "/user_del" ,
 "losecardUrl" : "/user_losecard"
 }
 return render_template ( "wgcomm/console-center.html" , ** IIiIiiIiI )
 if 34 - 34: Ooo0Ooo + oOO * IIiIIiIi11I1 * OooOoo
 if 25 - 25: Ii / oOO % Ii
 if 96 - 96: Ii . IIiIIiIi11I1 % I11iiIi11i1I
def iiii1i1iIi ( doorDst , op ) :
 if 73 - 73: i1I1 % Ii
 I111IIi11IiI = WGControllerCenter2023 ( )
 if 51 - 51: oOo0O00 * iI1iII1I1I1i
 oO = ""
 for ii1IiIiiII in doorDst :
  oO += str ( ii1IiIiiII ) + ","
 oO += '0'
 if 21 - 21: oOo0O00 % I11iiIi11i1I % oOO . oOo0O00
 ii1iI1I = db . session . query ( TBController . f_ControllerID , TBController . f_ControllerSN , TBDoor . f_DoorNO ,
 TBDoor . f_DoorID ) . join ( TBDoor ,
 TBDoor . f_ControllerID == TBController . f_ControllerID )
 iii11i = ii1iI1I . all ( )
 Oo0Oo00O0OO = dict ( )
 for ii1IiIiiII in iii11i :
  iIIiiIi1Ii1I = ii1IiIiiII . f_ControllerSN
  oo0 = ii1IiIiiII . f_DoorNO
  Oo0Oo00O0OO [ iIIiiIi1Ii1I * 10 + oo0 ] = ii1IiIiiII . f_DoorID
  if ii1IiIiiII . f_DoorID not in I111IIi11IiI . doorIDOperateAll :
   if ii1IiIiiII . f_DoorID in doorDst :
    i11iIii = ii1IiIiiII . f_DoorID
    I111IIi11IiI . doorIDOperateAll . append ( ii1IiIiiII . f_DoorID )
    OO = threading . Thread ( target = op , args = ( iIIiiIi1Ii1I , oo0 , i11iIii , I111IIi11IiI ) )
    OO . start ( )
 iiI1I11iiiiI = time . time ( )
 while time . time ( ) < iiI1I11iiiiI + 10 :
  if len ( I111IIi11IiI . doorIDOperateOK ) + len ( I111IIi11IiI . doorIDOperateFailed ) == len ( I111IIi11IiI . doorIDOperateAll ) :
   break
  time . sleep ( 0.1 )
  if 4 - 4: i1iiIII111 * Ooo0Ooo
 print ( I111IIi11IiI . getswipeSNConnectedOK )
 return { "doorID_OK" : I111IIi11IiI . doorIDOperateOK , "doorID_Fail" : I111IIi11IiI . doorIDOperateFailed , "doorID_Info" : I111IIi11IiI . doorIDOperateInfo }
 if 86 - 86: ooOOO / Oo / Ii - i1 - iI1iII1I1I1i / IiIIii11Ii
 if 40 - 40: Iii1i / I1I
 if 52 - 52: i1i1i1111I + IiIIii11Ii + I11iiIi11i1I
 if 52 - 52: i1iiIII111 % Oo . I1Ii1I1 + ooOOO % Oo . i1I1
@ bp . route ( '/console_remoteopendoor_getselected' , methods = [ 'POST' ] )
@ login_required
def web_console_remoteopendoor_getselected ( ) :
 if 56 - 56: i1iiIII111 * i1I1 - I11iiIi11i1I
 IiIi1Ii1111 = request . form . get ( "selecteddoor" )
 if 95 - 95: I1I * Ooo0Ooo + i1iiIII111 . i1iiIII111 % Oo * oOo0O00
 if len ( IiIi1Ii1111 ) == 0 :
  return "OK"
  if 65 - 65: Ooo0Ooo * ooo000 + oOo0O00
 IiIi1Ii1111 = IiIi1Ii1111 . split ( "," )
 IiIi1Ii1111 = [ int ( x ) for x in IiIi1Ii1111 ]
 IiIi1Ii1111 . sort ( )
 i1I11i11 = iiii1i1iIi ( IiIi1Ii1111 , opendoorSingle )
 vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 "{}-远程Open门" . format ( "" ) , i1I11i11 ) )
 if 39 - 39: Iii1i % oOo0O00 + Ooo0Ooo / i1I
 print ( "门数={}" . format ( len ( IiIi1Ii1111 ) ) )
 if 78 - 78: iI1iII1I1I1i + iI1iII1I1I1i - I1I * IIiIIiIi11I1 % I1Ii1I1 * i1i1i1111I
 return i1I11i11
 if 37 - 37: i1I1 * i1i1i1111I + oOo0O00 / I1I / OooOoo
 if 4 - 4: i1
def oO00o00OO ( doorDst ) :
 print ( "console_checkcontroller_getselected" )
 if 52 - 52: Iii1i / Oo
def opendoorSingle ( sn , doorno , conid , wgcondata ) :
 o00O = ( {
 "jsonrpc" : "2.0" ,
 "method" : "RemoteOpenDoor" ,
 "params" : [ { "ControllerSN" : sn , "DoorNO" : doorno } ] ,
 "id" : 1002
 } )
 if sendByHttp ( o00O ) == "OK" :
  if 7 - 7: Oo / OooOoo - I11iiIi11i1I - i1I1 % i1iiIII111
  wgcondata . doorIDOperateOK . append ( conid )
 else :
  wgcondata . doorIDOperateFailed . append ( conid )
  if 97 - 97: I11iiIi11i1I % oOO - I1Ii1I1 - IIiIIiIi11I1
  if 58 - 58: ooOOO / IIiIIiIi11I1 % i1
@ bp . route ( '/console_adjusttime_getselected' , methods = [ 'POST' ] )
@ login_required
def O0O ( ) :
 if 31 - 31: i1iiIII111 + i1i1i1111I % OooOoo
 IiIi1Ii1111 = request . form . get ( "selecteddoor" )
 if 20 - 20: OooOoo - I1I
 if len ( IiIi1Ii1111 ) == 0 :
  return "OK"
  if 9 - 9: i1iiIII111 - iI1iII1I1I1i % Ii - I1I
 IiIi1Ii1111 = IiIi1Ii1111 . split ( "," )
 IiIi1Ii1111 = [ int ( x ) for x in IiIi1Ii1111 ]
 IiIi1Ii1111 . sort ( )
 i1I11i11 = iiii1i1iIi ( IiIi1Ii1111 , O0o0OOoOOOO )
 vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 "{}-校准Time" . format ( "" ) , i1I11i11 ) )
 if 69 - 69: oOO * i1 % i1 - Ooo0Ooo + Iii1i - ooo000
 print ( "门数={}" . format ( len ( IiIi1Ii1111 ) ) )
 if 44 - 44: ooo000 * I1Ii1I1 * OooOoo - oOO % ooo000 . i1I
 return i1I11i11
 if 73 - 73: i1i1i1111I . Ooo0Ooo * iI1iII1I1I1i / Ii / ooo000 + i1iiIII111
def O0o0OOoOOOO ( sn , doorno , conid , wgcondata ) :
 if 28 - 28: i1iiIII111 + ooOOO - ooOOO - i1i1i1111I
 if 61 - 61: oOO
 if 7 - 7: i1i1i1111I / Ii * Iii1i
 if 32 - 32: i1I1 . OooOoo
 if 31 - 31: Oo - i1I
 if 28 - 28: ooOOO * I1Ii1I1 + i1I1 % Oo
 o00O = ( {
 "jsonrpc" : "2.0" ,
 "method" : "AdjustTime" ,
 "params" : [ { "ControllerSN" : sn } ] ,
 "id" : 1002
 } )
 if sendByHttp ( o00O ) == "OK" :
  if 100 - 100: Oo + i1I
  wgcondata . doorIDOperateOK . append ( conid )
 else :
  wgcondata . doorIDOperateFailed . append ( conid )
  if 4 - 4: ooo000 % I1I - i1i1i1111I
  if 76 - 76: i1 * oOo0O00 . i1I1 * i1I . IiIIii11Ii . oOO
  if 55 - 55: i1i1i1111I + i1iiIII111 % Ooo0Ooo . Oo - IiIIii11Ii - iI1iII1I1I1i
@ bp . route ( '/console_checkcontroller_getselected' , methods = [ 'POST' ] )
@ login_required
def web_console_checkcontroller_getselected ( ) :
 if 91 - 91: I1Ii1I1 - I11iiIi11i1I
 IiIi1Ii1111 = request . form . get ( "selecteddoor" )
 if 84 - 84: oOO % iI1iII1I1I1i - Ooo0Ooo
 if len ( IiIi1Ii1111 ) == 0 :
  return "OK"
  if 94 - 94: i1iiIII111 + i1i1i1111I / iI1iII1I1I1i + iI1iII1I1I1i / i1I
 IiIi1Ii1111 = IiIi1Ii1111 . split ( "," )
 IiIi1Ii1111 = [ int ( x ) for x in IiIi1Ii1111 ]
 IiIi1Ii1111 . sort ( )
 i1I11i11 = iiii1i1iIi ( IiIi1Ii1111 , OOooOOOO00O )
 vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 "{}-Check" . format ( "" ) , i1I11i11 ) )
 if 72 - 72: I11iiIi11i1I
 print ( "门数={}" . format ( len ( IiIi1Ii1111 ) ) )
 if 25 - 25: i1
 return i1I11i11
 if 93 - 93: oOO - IIiIIiIi11I1 / IIiIIiIi11I1 * iI1iII1I1I1i
def OOooOOOO00O ( sn , doorno , conid , wgcondata ) :
 if 3 - 3: oOo0O00
 if 29 - 29: i1 * i1I + IIiIIiIi11I1 + oOO
 if 68 - 68: oOO - IiIIii11Ii + iI1iII1I1I1i
 if 35 - 35: i1 + I1I . i1iiIII111
 if 16 - 16: I1Ii1I1 % I1I / IIiIIiIi11I1 * i1I + i1I1 % oOo0O00
 if 13 - 13: i1 + IiIIii11Ii
 if 23 - 23: oOO . ooOOO / Ii
 if 7 - 7: OooOoo + IIiIIiIi11I1 * Iii1i . oOo0O00 % IIiIIiIi11I1
 if 62 - 62: I1Ii1I1 + ooOOO . Oo - i1i1i1111I
 if 52 - 52: i1I . Ii * OooOoo / i1I
 if 39 - 39: i1
 if 16 - 16: i1I1 - i1I1 % I11iiIi11i1I / iI1iII1I1I1i - iI1iII1I1I1i
 if 39 - 39: oOo0O00 - i1I1 % i1I1 . Oo * I1I
 if 81 - 81: i1i1i1111I + I1Ii1I1
 if 31 - 31: i1i1i1111I % I1Ii1I1
 if 1 - 1: i1I1 - oOo0O00 - i1 . oOo0O00
 if 91 - 91: iI1iII1I1I1i * i1 . ooOOO
 if 81 - 81: I1I * Oo - i1 % OooOoo * ooOOO
 if 19 - 19: Ii
 if 22 - 22: i1I % iI1iII1I1I1i + Oo
 oo0 = doorno
 if 60 - 60: ooo000 + I11iiIi11i1I + IIiIIiIi11I1 % i1i1i1111I - Ii % Ooo0Ooo
 OoiI1iiI11IIi1 = [ 0 ] * 1024
 OOO = [ 0 ] * 1024
 O0ooOO0 = (
 '20' , '58' , 'B4' , '94' , '820000FFFFFFFF01' , '820000FFFFFFFF02' , '820000FFFFFFFF03' , '820000FFFFFFFF04' )
 if 64 - 64: ooo000 * Ii % iI1iII1I1I1i
 IIiI1i = 0
 if 85 - 85: Ooo0Ooo - I1I . IiIIii11Ii % IIiIIiIi11I1 % iI1iII1I1I1i
 o00O = {
 "jsonrpc" : "2.0" ,
 "method" : "Primit64ByteCommand" ,
 "params" : [ { 'ControllerSN' : sn ,
 'CommandPacket' : WGTools . getarrStringWithsplitDou ( O0ooOO0 )
 } ] ,
 "id" : "1005"
 }
 i1I11i11 = sendByHttpWithMsg ( o00O )
 if vwAppConfig . successIsTrue ( i1I11i11 ) :
  if 98 - 98: I1I
  if 35 - 35: oOo0O00 / IIiIIiIi11I1 - Iii1i . i1I1 * i1
  Ii1IiiiIi1 = i1I11i11 [ "ReturnPacket" ]
  OOO = bytearray ( binascii . unhexlify ( Ii1IiiiIi1 . replace ( " " , "" ) ) )
  if 20 - 20: oOo0O00 * ooOOO % IIiIIiIi11I1 - IIiIIiIi11I1
 else :
  if 32 - 32: OooOoo % I1I - I11iiIi11i1I % OooOoo
  if 9 - 9: i1iiIII111 - ooOOO % Iii1i
  if 37 - 37: i1I + IIiIIiIi11I1 % iI1iII1I1I1i / IIiIIiIi11I1 % i1iiIII111 + oOO
  if 98 - 98: iI1iII1I1I1i - I1I + i1 * ooo000 % i1
  wgcondata . doorIDOperateFailed . append ( conid )
  return
 if OOO [ 1 ] == 0x20 :
  o0O0OO0 = OOO [ 0 : 64 ]
  if 84 - 84: Ii - OooOoo
  oo0Oo0oO0 = (
 "255.255.255.255" , 60000 )
  if 20 - 20: IIiIIiIi11I1
  if 34 - 34: ooo000 % i1i1i1111I * i1iiIII111
  if 87 - 87: i1iiIII111 - IIiIIiIi11I1 * Ii % i1i1i1111I % i1
  if 81 - 81: i1 + i1i1i1111I * Oo - Oo * I1Ii1I1 - oOo0O00
  iiIIIIi = "OnLine"
  if OOO [ 64 * ( 4 + oo0 - 1 ) + 9 ] == 1 :
   iiIIIIi = 'NormalOpen'
  if OOO [ 64 * ( 4 + oo0 - 1 ) + 9 ] == 2 :
   iiIIIIi = 'NormalClosed'
  I1iiii1I11i = OOO [ 64 * ( 4 + oo0 - 1 ) + 10 ]
  try :
   oO0OO = "20{0:0>2X}-{1:0>2X}-{2:0>2X} {3:0>2X}:{4:0>2X}:{5:0>2X}" . format ( o0O0OO0 [ 51 ] , o0O0OO0 [ 52 ] , o0O0OO0 [ 53 ] ,
 o0O0OO0 [ 37 ] , o0O0OO0 [ 38 ] , o0O0OO0 [ 39 ] )
   oO00ooOO0 = datetime . strptime ( oO0OO , "%Y-%m-%d %H:%M:%S" )
  except Exception as OOOOoOOooO0O0 :
   oO00ooOO0 = datetime . strptime ( "2000-01-19 19:19:19" ,
 "%Y-%m-%d %H:%M:%S" )
   if 38 - 38: Iii1i + ooo000 * Iii1i + Ii % IIiIIiIi11I1 % oOo0O00
  I1i1I = 0
  if 87 - 87: OooOoo * Oo * Ii * iI1iII1I1I1i + i1I . IiIIii11Ii
  iI1Iii = ( 200 * 1024 )
  I1IiIII1Ii = WGTools . getLongByByte ( OOO , 64 * 2 + 8 , 4 )
  oo00 = WGTools . getLongByByte ( OOO , 8 , 4 )
  if ( ( I1IiIII1Ii == 0 ) or (
 oo00 >= ( I1IiIII1Ii + iI1Iii - 4096 / 16 - 1 ) )
 or ( oo00 < I1IiIII1Ii ) ) :
   if oo00 > 0 :
    if oo00 >= iI1Iii :
     I1i1I = iI1Iii - 4096 / 16 + (
 oo00 % ( 4096 / 16 ) )
    else :
     I1i1I = oo00
   else :
    pass
  else :
   I1i1I = oo00 - I1IiIII1Ii
  if I1i1I < 0 :
   I1i1I = 0
  oO0OO = "{0:0>2X}{1:0>2X}-{2:0>2X}-{3:0>2X}" . format ( OOO [ 64 * 3 + 28 ] ,
 OOO [ 64 * 3 + 29 ] , OOO [ 64 * 3 + 30 ] ,
 OOO [ 64 * 3 + 31 ] )
  OOo = "{0:0>2X}" . format ( OOO [ 64 * 3 + 20 ] )
  for oO000O0O0 in range ( 5 ) :
   OOo += "-{0:0>2X}" . format ( OOO [ 64 * 3 + 21 + oO000O0O0 ] )
   if 48 - 48: i1
  o0O0o0o0O0O = "V{}.{}[{}]" . format ( OOO [ 64 * 3 + 26 ] - ( OOO [ 64 * 3 + 26 ] >> 4 ) * 6 ,
 OOO [ 64 * 3 + 27 ] - ( OOO [ 64 * 3 + 27 ] >> 4 ) * 6 ,
 oO0OO )
  if 84 - 84: OooOoo . Ii . IIiIIiIi11I1 + Oo
  if 13 - 13: OooOoo % ooo000
  O000O000oO0o = "{}.{}.{}.{}" . format ( OOO [ 64 * 3 + 8 ] , OOO [ 64 * 3 + 9 ] , OOO [ 64 * 3 + 10 ] ,
 OOO [ 64 * 3 + 11 ] )
  if O000O000oO0o in ( "192.168.0.0" , "192.168.168.0" , "0.0.0.0" ) :
   O000O000oO0o = ""
   if 63 - 63: ooOOO - IiIIii11Ii . iI1iII1I1I1i / i1 - IiIIii11Ii
   if 13 - 13: oOO + IiIIii11Ii * ooo000 . I1I + iI1iII1I1I1i . i1i1i1111I
   if 85 - 85: i1I1 * Iii1i
   if 7 - 7: OooOoo / I1I % i1i1i1111I
   if 98 - 98: i1I / i1 / OooOoo + Iii1i % ooOOO
   if 19 - 19: ooOOO % I1Ii1I1
   if 15 - 15: OooOoo . IiIIii11Ii . i1I / Iii1i + ooOOO / Ii
   if 17 - 17: I11iiIi11i1I - i1i1i1111I . iI1iII1I1I1i - I11iiIi11i1I + Oo % iI1iII1I1I1i
   if 65 - 65: Ii % I11iiIi11i1I
   if 39 - 39: Iii1i * IIiIIiIi11I1 . Ooo0Ooo - Oo
   if 63 - 63: i1i1i1111I - i1iiIII111 . OooOoo % OooOoo . i1I1 + i1I
   if 71 - 71: ooo000 + I11iiIi11i1I % iI1iII1I1I1i + i1I1 % Oo - Oo
   if 84 - 84: I1I % iI1iII1I1I1i - Ooo0Ooo / iI1iII1I1I1i + Ooo0Ooo - Oo
   if 41 - 41: ooOOO + OooOoo + IIiIIiIi11I1 * i1i1i1111I
   if 12 - 12: i1i1i1111I
   if 56 - 56: IiIIii11Ii
  i11I1iII1I1 = ''
  IIIi11ii1Ii = ''
  if 14 - 14: IiIIii11Ii % ooOOO . i1I
  if 29 - 29: i1I1 % oOO % i1I1 . ooOOO
  if 4 - 4: oOo0O00 + i1iiIII111
  if 45 - 45: I1Ii1I1
  if 19 - 19: ooo000 * OooOoo . Iii1i * I11iiIi11i1I . I1I
  if 49 - 49: i1iiIII111 - IiIIii11Ii / i1iiIII111 + i1I
  if 77 - 77: Ii
  i11I1iII1I1 += "{}:\t{}\r\n" . format ( "Door Status" , 'Closed' if o0O0OO0 [ 28 + oo0 - 1 ] == 0 else 'Open' )
  IIIi11ii1Ii += "{}-" . format ( 'Closed' if o0O0OO0 [ 28 + oo0 - 1 ] == 0 else 'Open' )
  i11I1iII1I1 += "{}:\t{}\r\n" . format ( "DoorControlMode" , iiIIIIi )
  IIIi11ii1Ii += "{}-" . format ( iiIIIIi )
  i11I1iII1I1 += "{}:\t{}\r\n" . format ( "OpenDelay(seconds)" , I1iiii1I11i )
  IIIi11ii1Ii += "{}-" . format ( I1iiii1I11i )
  i11I1iII1I1 += "{}:\t{}\r\n" . format ( "ControllersSN" , sn )
  IIIi11ii1Ii += "{}-" . format ( sn )
  i11I1iII1I1 += "{}:\t{}\r\n" . format ( "IP" , O000O000oO0o )
  IIIi11ii1Ii += "{}-" . format ( O000O000oO0o )
  i11I1iII1I1 += "{}:\t{}\r\n" . format ( "--Records" , int ( I1i1I ) )
  IIIi11ii1Ii += "{}-" . format ( int ( I1i1I ) )
  i11I1iII1I1 += "{}:\t{}\r\n" . format ( "--Privilege" , WGTools . getLongByByte ( OOO , 64 + 8 , 4 ) )
  IIIi11ii1Ii += "{}-" . format ( WGTools . getLongByByte ( OOO , 64 + 8 , 4 ) )
  i11I1iII1I1 += "{}:\t{}\r\n" . format ( "--Time" , oO00ooOO0 . strftime ( "%Y-%m-%d %H:%M:%S" ) )
  IIIi11ii1Ii += "{}-" . format ( oO00ooOO0 . strftime ( "%Y-%m-%d %H:%M:%S" ) )
  i11I1iII1I1 += "{}:\t{}\r\n" . format ( "Driver Version" , o0O0o0o0O0O )
  IIIi11ii1Ii += "{}-" . format ( o0O0o0o0O0O )
  i11I1iII1I1 += "{}:\t{}\r\n" . format ( "--MAC" , OOo )
  IIIi11ii1Ii += "{}-" . format ( OOo )
  if 20 - 20: Ii % i1i1i1111I
  if 35 - 35: Ooo0Ooo * i1I1 - Ooo0Ooo - ooOOO
  if 28 - 28: IiIIii11Ii . Oo - i1I + I11iiIi11i1I - oOo0O00
  if 6 - 6: i1I1 - Ii
  if 1 - 1: I1I + OooOoo
  wgcondata . doorIDOperateOK . append ( conid )
  wgcondata . doorIDOperateInfo . append ( i11I1iII1I1 . replace ( "\r\n" , ';' ) )
  if 98 - 98: i1iiIII111 + Iii1i . IIiIIiIi11I1
  return i11I1iII1I1
  if 96 - 96: OooOoo / oOO - i1 * I11iiIi11i1I
  if 72 - 72: i1i1i1111I + Ii - Iii1i - i1i1i1111I - i1I + Ooo0Ooo
 wgcondata . doorIDOperateFailed . append ( conid )
 return "Communication Failed-1"
# dd678faae9ac167bc83abf78e5cb2f3f0688d3a3
