import binascii
import http
import json
import threading
if 82 - 82: Iii1i
from flask import Blueprint , render_template , request , g
from sqlalchemy import text , or_ , and_ , distinct
from exts import db
from decorators import login_required
from forms . wgcommform import AddControllerForm
from models . iccard import *
from vwAppConfig import WGTools , wgMjControllerConfigure
from vwAppConfigParam import vwAppConfigParam
import vwAppConfig
if 87 - 87: Ii % i1i1i1111I . Oo / OooOoo * I1Ii1I1 - I1I
__all__ = [
 "bp" ,
 "uploadDeletePrivilegeByThread" ,
 "web_console_uploadpri_list" ,
 "web_console_uploadpri_selected" ,
 "web_pri_list" ,

"web_pri_edit" ,
 "web_pri_listpage" ,
 "web_pri_allowselected" ,
 "web_pri_clearall" ,
 "web_pri_disallowselected" ,
 "WGControllerPri2023" ,
 ]
bp = Blueprint ( 'wgcomm_pri' , __name__ , url_prefix = '/' )
if 81 - 81: i1 + ooOOO / oOo0O00 * i1iiIII111 * IiIIii11Ii
if 84 - 84: ooo000 - Ooo0Ooo + iI1iII1I1I1i . IIiIIiIi11I1
class WGControllerPri2023 :
 def __init__ ( self ) :
  if 98 - 98: I11iiIi11i1I % oOO
  if 31 - 31: i1I
  if 9 - 9: IiI11Ii111 / oOo0O00 / IiIIii11Ii - I11iiIi11i1I - iI1iII1I1I1i
  self . uploadedSNOK = [ ]
  self . uploadedSNFailed = [ ]
  self . uploadedSN = [ ]
  self . uploadedSNConnectedOK = [ ]
  if 16 - 16: i1i1i1111I / i1iiIII111
  self . uploadedIdConnectedOK = [ ]
  self . uploadedSNOK_Delete = [ ]
  if 3 - 3: i1 % i1 % i1i1i1111I . Ii * i1
  self . uploadedSNFailed_Delete = [ ]
  self . uploadedSN_Delete = [ ]
  self . recvsnpri = [ ]
  self . uploadedSNReply = [ ]
  if 9 - 9: i1iiIII111
  self . selectedUser4Face = None
  self . faceOpertateMode = 0
  if 10 - 10: ooOOO / IIiIIiIi11I1 * oOO / i1I / i1I
  if 61 - 61: Ooo0Ooo - I1I
@ bp . route ( '/pri_list' , methods = [ 'GET' , 'POST' ] )
@ login_required
def web_pri_list ( ) :
 if 13 - 13: Ooo0Ooo
 if 46 - 46: iI1iII1I1I1i - Ii * Oo * Ii
 if 52 - 52: Oo + I1I / oOO / OooOoo - I1Ii1I1 - ooOOO
 if 60 - 60: iI1iII1I1I1i . oOO
 if 13 - 13: oOO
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
 if 32 - 32: I1Ii1I1 + oOO - oOo0O00
 if 79 - 79: Iii1i % oOO * Oo + ooOOO / Oo . oOO
 if 20 - 20: IiI11Ii111 + i1iiIII111 / I1I
 Ooo0OO = {
 "objlist" : [ ] ,
 }
 return render_template ( "wgcomm/pri-list.html" , ** Ooo0OO )
 if 6 - 6: i1iiIII111
 if 99 - 99: ooOOO * I1Ii1I1
@ bp . route ( '/pri_listpage' , methods = [ 'GET' , 'POST' ] )
@ login_required
def web_pri_listpage ( ) :
 if request . method == 'GET' :
  Oooo0o0oO0 = int ( request . args . get ( 'draw' ) )
  IiII = int ( request . args . get ( 'length' ) )
  I1i1i = int ( request . args . get ( 'start' ) )
  O0ooooOoo0O = request . args . get ( 'search[value]' )
 else :
  Oooo0o0oO0 = int ( request . form . get ( 'draw' ) )
  IiII = int ( request . form . get ( 'length' ) )
  I1i1i = int ( request . form . get ( 'start' ) )
  O0ooooOoo0O = request . form . get ( 'search[value]' )
 oo0oOo = [ ]
 vwAppConfig . wglog ( 'pagesize={},start={},search={}' . format ( IiII , I1i1i , O0ooooOoo0O ) )
 if 61 - 61: iI1iII1I1I1i / IiIIii11Ii
 if 40 - 40: Iii1i / I1I
 if 52 - 52: i1i1i1111I + IiIIii11Ii + I11iiIi11i1I
 if 52 - 52: i1iiIII111 % Oo . I1Ii1I1 + ooOOO % Oo . IiI11Ii111
 if 56 - 56: i1iiIII111 * IiI11Ii111 - I11iiIi11i1I
 if 15 - 15: I1I % Ii + Ooo0Ooo * Iii1i
 if 67 - 67: I1I * Ooo0Ooo + i1iiIII111 . i1iiIII111 % Oo
 if 93 - 93: oOo0O00 % Ooo0Ooo * i1iiIII111
 if not vwAppConfigParam . extfunc5678_timeprofile :
  OooO0O00o0 = db . session . query ( TDPrivilege . f_PrivilegeRecID ,
 TBDoor . f_DoorName , TBConsumer . f_ConsumerNO , TBConsumer . f_ConsumerName ,
 TBConsumer . f_CardNO , TBGroup . f_GroupName ) . join ( TBDoor ,
 TDPrivilege . f_DoorID == TBDoor . f_DoorID ) . join (
 TBConsumer , TDPrivilege . f_ConsumerID == TBConsumer . f_ConsumerID ) . join ( TBGroup ,
 TBConsumer . f_GroupID == TBGroup . f_GroupID ,
 isouter = True )
 else :
  OooO0O00o0 = db . session . query ( TDPrivilege . f_PrivilegeRecID ,
 TBDoor . f_DoorName , TBConsumer . f_ConsumerNO , TBConsumer . f_ConsumerName ,
 TBConsumer . f_CardNO , TBGroup . f_GroupName , TDPrivilege . f_ControlSegID ,
 TBControlseg . f_ControlSegName ) . join ( TBDoor ,
 TDPrivilege . f_DoorID == TBDoor . f_DoorID ) . join (
 TBConsumer , TDPrivilege . f_ConsumerID == TBConsumer . f_ConsumerID ) . join ( TBGroup ,
 TBConsumer . f_GroupID == TBGroup . f_GroupID ,
 isouter = True ) . join ( TBControlseg ,
 TDPrivilege . f_ControlSegID == TBControlseg . f_ControlSegID ,
 isouter = True )
  if 73 - 73: oOO - oOo0O00 . oOo0O00
 if O0ooooOoo0O :
  O0ooooOoo0O = O0ooooOoo0O . strip ( )
  I11IIII1i1I = O0ooooOoo0O . split ( ' ' )
  if len ( I11IIII1i1I ) >= 1 :
   i1111I = and_ ( 1 > 0 )
   for iIiiiiiiI1iI in I11IIII1i1I :
    o0OOOoo00ooOo = or_ ( TBConsumer . f_ConsumerNO . like ( "%%%s%%" % iIiiiiiiI1iI ) ,
 TBConsumer . f_ConsumerName . like ( "%%%s%%" % iIiiiiiiI1iI ) ,
 TBGroup . f_GroupName . like ( "%%%s%%" % iIiiiiiiI1iI ) ,
 TBDoor . f_DoorName . like ( "%%%s%%" % iIiiiiiiI1iI ) )
    if vwAppConfig . parseInt ( iIiiiiiiI1iI ) > 0 :
     I1 = vwAppConfig . parseInt ( iIiiiiiiI1iI )
     o0OOOoo00ooOo = or_ ( TBConsumer . f_CardNO == I1 , o0OOOoo00ooOo )
    i1111I = and_ ( i1111I , o0OOOoo00ooOo )
   o0OOOoo00ooOo = i1111I
   OooO0O00o0 = OooO0O00o0 . filter ( o0OOOoo00ooOo )
   if 32 - 32: iI1iII1I1I1i
   if 18 - 18: I11iiIi11i1I * IiI11Ii111 % iI1iII1I1I1i + IiI11Ii111
   if 93 - 93: oOO - I1Ii1I1 - IIiIIiIi11I1 * ooOOO - i1
   if 82 - 82: IIiIIiIi11I1 % i1 * ooOOO
   if 57 - 57: oOo0O00
 II1iiii = OooO0O00o0 . count ( )
 oooOOO0OOooOO = OooO0O00o0 . order_by ( TBConsumer . f_ConsumerNO ) . offset ( I1i1i ) . limit ( IiII ) . all ( )
 if 99 - 99: Iii1i * ooo000 % Iii1i - oOo0O00 + ooo000
 if 54 - 54: oOO * i1 % i1 - Ooo0Ooo + IIiIIiIi11I1
 if 4 - 4: ooo000 + I1Ii1I1 * OooOoo - IiI11Ii111
 if 69 - 69: ooo000
 if 76 - 76: Iii1i * Ooo0Ooo . iI1iII1I1I1i / Ii / ooOOO
 for OOOOO in oooOOO0OOooOO :
  OoOo00 = vwAppConfig . getStrNoneToSpace ( OOOOO . f_ConsumerNO )
  I1i1iii1ii = vwAppConfig . getStrNoneToSpace ( OOOOO . f_ConsumerName )
  Ii1iI1IIi111 = vwAppConfig . getStrNoneToSpace ( OOOOO . f_GroupName )
  if not vwAppConfigParam . extfunc5678_timeprofile :
   ii1iI1 = [ OOOOO . f_DoorName , OoOo00 , I1i1iii1ii , OOOOO . f_CardNO , Ii1iI1IIi111 ]
  else :
   if OOOOO . f_ControlSegID == 1 :
    Ooo000oo0O00o = "Time Profile#{}-{}" . format ( '1' , 'Free Time' )
   else :
    Ooo000oo0O00o = "Time Profile#{}-{}" . format ( vwAppConfig . getStrNoneToSpace ( OOOOO . f_ControlSegID ) ,
 vwAppConfig . getStrNoneToSpace ( OOOOO . f_ControlSegName ) )
   ii1iI1 = [ OOOOO . f_DoorName , OoOo00 , I1i1iii1ii , OOOOO . f_CardNO , Ii1iI1IIi111 , Ooo000oo0O00o ]
  oo0oOo . append ( ii1iI1 )
 II1Ii11IiI = {
 "draw" : Oooo0o0oO0 ,
 "recordsTotal" : II1iiii ,
 "recordsFiltered" : II1iiii ,
 "data" : oo0oOo
 }
 return json . dumps ( II1Ii11IiI )
 if 63 - 63: Ooo0Ooo
 if 47 - 47: OooOoo - I1Ii1I1 - I11iiIi11i1I * ooOOO * oOO % IIiIIiIi11I1
 if 60 - 60: i1I * i1iiIII111 + i1i1i1111I / ooOOO
 if 58 - 58: i1I - IiI11Ii111
 if 86 - 86: Iii1i + i1iiIII111 - IIiIIiIi11I1 / I1I
 if 46 - 46: ooOOO + ooOOO % oOO
 if 2 - 2: i1i1i1111I / Ooo0Ooo / oOO - IIiIIiIi11I1 / IIiIIiIi11I1
 if 58 - 58: i1i1i1111I
 if 38 - 38: i1 - oOo0O00
 if 85 - 85: IIiIIiIi11I1 + I11iiIi11i1I % Ooo0Ooo + oOO * i1iiIII111
 if 46 - 46: ooOOO - ooOOO + Oo / I1I * Oo + oOO
 if 98 - 98: I1I / IIiIIiIi11I1 / i1I + IiI11Ii111 % Oo + I1I
 if 38 - 38: I1Ii1I1 + oOo0O00
 if 2 - 2: OooOoo % Ii + oOO . OooOoo + IIiIIiIi11I1 * Oo
 if 2 - 2: IIiIIiIi11I1 + iI1iII1I1I1i - I1Ii1I1 + ooOOO . IIiIIiIi11I1
 if 15 - 15: ooo000
 if 63 - 63: i1I
 if 81 - 81: OooOoo . i1I / i1i1i1111I + Oo / Ooo0Ooo % IiI11Ii111
 if 77 - 77: I11iiIi11i1I / iI1iII1I1I1i - oOo0O00 - Ooo0Ooo % oOo0O00
@ bp . route ( '/pri_disallowselected' , methods = [ 'POST' ] )
@ login_required
def web_pri_disallowselected ( ) :
 i1iI1 = request . form . get ( "selecteddoor" )
 ii1ii = request . form . get ( "selecteduser" )
 if 1 - 1: IiI11Ii111 - oOo0O00 - i1 . oOo0O00
 if 91 - 91: iI1iII1I1I1i * i1 . ooOOO
 if len ( i1iI1 ) == 0 or len ( ii1ii ) == 0 :
  return "OK"
  if 81 - 81: I1I * Oo - i1 % OooOoo * ooOOO
 i1iI1 = i1iI1 . split ( "," )
 i1iI1 = [ int ( x ) for x in i1iI1 ]
 i1iI1 . sort ( )
 ii1ii = ii1ii . split ( "," )
 ii1ii = [ int ( x ) for x in ii1ii ]
 ii1ii . sort ( )
 vwAppConfig . vwlog ( '{}--{}' . format ( g . user . f_OperatorName ,
 "ForbiddenPass 门数={}-用户数={}" . format ( len ( i1iI1 ) , len ( ii1ii ) ) ) )
 if 19 - 19: Ii
 I11IIiI1I1I ( doorDst = i1iI1 , userDst = ii1ii , opMode = 'disallowselected_Click' , opMessage = 'Forbidden' )
 Oo0oO0O0O = i111i ( doorDst = i1iI1 , userDst = ii1ii , opMode = 'disallowselected_Click' )
 if Oo0oO0O0O [ "updateConFailed" ] :
  oO00 = """Privilege已EditFinished
        但此次上传更新不 Successfully [原因有些ControllersCommunication不上]
        请稍后在Console重新上传"""
  vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 oO00 , Oo0oO0O0O [ "updateConFailed" ] ) )
  return oO00
 return "OK"
 if 57 - 57: i1I / IIiIIiIi11I1 - i1i1i1111I
 if 61 - 61: i1iiIII111 - Oo + I1Ii1I1
 if 43 - 43: IIiIIiIi11I1 * ooo000 + Ii % iI1iII1I1I1i
 if 12 - 12: i1iiIII111 + ooo000 . I11iiIi11i1I
 if 1 - 1: iI1iII1I1I1i % Ii - I11iiIi11i1I / IiI11Ii111 + iI1iII1I1I1i - Ii
 if 27 - 27: OooOoo % iI1iII1I1I1i + IIiIIiIi11I1
 if 16 - 16: IiI11Ii111
 if 31 - 31: oOo0O00 / Iii1i % Ooo0Ooo % i1 . iI1iII1I1I1i . Oo
 if 83 - 83: oOo0O00 - I11iiIi11i1I
 if 91 - 91: IIiIIiIi11I1 - i1 - iI1iII1I1I1i
 if 71 - 71: I1I - IiI11Ii111
 if 66 - 66: i1i1i1111I / Ooo0Ooo + I11iiIi11i1I + Iii1i + oOo0O00 + i1I
 if 75 - 75: OooOoo - oOO - IiIIii11Ii - oOO + ooo000 % iI1iII1I1I1i
 if 42 - 42: i1 * i1I
 if 50 - 50: Ii - i1iiIII111
 if 96 - 96: ooo000 * OooOoo - Ii - OooOoo
 if 65 - 65: Oo + Oo - iI1iII1I1I1i % OooOoo . Ooo0Ooo
 if 84 - 84: IIiIIiIi11I1 . ooOOO
 if 44 - 44: ooo000 * i1i1i1111I * oOO + i1iiIII111 - IIiIIiIi11I1
 if 70 - 70: IiI11Ii111
 if 9 - 9: oOo0O00 * i1
 if 96 - 96: Ooo0Ooo
 if 13 - 13: Oo * I1Ii1I1 - oOo0O00 * Ii . Ii + oOo0O00
 if 46 - 46: OooOoo - I11iiIi11i1I / Ooo0Ooo
 if 73 - 73: I1Ii1I1 / i1i1i1111I / ooo000 % i1 % i1I - OooOoo
 if 30 - 30: ooOOO * ooOOO - Iii1i * iI1iII1I1I1i
 if 37 - 37: I1Ii1I1 % iI1iII1I1I1i . i1I + Ooo0Ooo + ooOOO * iI1iII1I1I1i
 if 39 - 39: IIiIIiIi11I1 - Oo
 if 31 - 31: IiIIii11Ii % oOo0O00 % oOo0O00 * Iii1i
 if 85 - 85: Iii1i + Ii % IIiIIiIi11I1 % oOo0O00
 if 100 - 100: IiIIii11Ii % i1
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
 if 77 - 77: ooOOO
 if 19 - 19: ooOOO % I1Ii1I1
 if 15 - 15: OooOoo . IiIIii11Ii . i1I / Iii1i + ooOOO / Ii
 if 17 - 17: I11iiIi11i1I - i1i1i1111I . iI1iII1I1I1i - I11iiIi11i1I + Oo % iI1iII1I1I1i
 if 65 - 65: Ii % I11iiIi11i1I
 if 39 - 39: Iii1i * IIiIIiIi11I1 . Ooo0Ooo - Oo
 if 63 - 63: i1i1i1111I - i1iiIII111 . OooOoo % OooOoo . IiI11Ii111 + i1I
 if 71 - 71: ooo000 + I11iiIi11i1I % iI1iII1I1I1i + IiI11Ii111 % Oo - Oo
 if 84 - 84: I1I % iI1iII1I1I1i - Ooo0Ooo / iI1iII1I1I1i + Ooo0Ooo - Oo
 if 41 - 41: ooOOO + OooOoo + IIiIIiIi11I1 * i1i1i1111I
 if 12 - 12: i1i1i1111I
 if 56 - 56: IiIIii11Ii
 if 17 - 17: i1I . oOO % Oo + IiIIii11Ii - Ooo0Ooo
 if 93 - 93: oOo0O00
 if 77 - 77: Oo + I11iiIi11i1I % I1I
 if 20 - 20: i1 - IiIIii11Ii . IiIIii11Ii % ooOOO . i1 % Ooo0Ooo
 if 72 - 72: oOO % IiI11Ii111 . ooOOO * I1Ii1I1 . ooOOO
 if 90 - 90: IiIIii11Ii + I1Ii1I1 . OooOoo
 if 73 - 73: i1i1i1111I - Iii1i / I11iiIi11i1I . ooo000 / iI1iII1I1I1i - i1iiIII111
 if 21 - 21: i1iiIII111 + IiI11Ii111 % i1i1i1111I
 if 7 - 7: IiI11Ii111 / Ii
@ bp . route ( '/pri_allowselected' , methods = [ 'POST' ] )
@ login_required
def web_pri_allowselected ( ) :
 if 87 - 87: ooOOO
 if 57 - 57: IIiIIiIi11I1 - iI1iII1I1I1i % ooOOO - I11iiIi11i1I / IiIIii11Ii . Ooo0Ooo
 if 15 - 15: i1I * I11iiIi11i1I - oOo0O00
 i1iI1 = request . form . get ( "selecteddoor" )
 if 6 - 6: IiI11Ii111 - Ii
 ii1ii = request . form . get ( "selecteduser" )
 if 1 - 1: I1I + OooOoo
 OooO0Oo = request . form . get ( "timeprofileid" )
 if 17 - 17: i1 % oOO % IiIIii11Ii * i1i1i1111I
 if 51 - 51: Ooo0Ooo . iI1iII1I1I1i . i1iiIII111 . Ooo0Ooo % ooo000 % Ooo0Ooo
 if len ( i1iI1 ) == 0 or len ( ii1ii ) == 0 :
  return "OK"
  if 38 - 38: ooo000
 i1iI1 = i1iI1 . split ( "," )
 i1iI1 = [ int ( x ) for x in i1iI1 ]
 i1iI1 . sort ( )
 ii1ii = ii1ii . split ( "," )
 ii1ii = [ int ( x ) for x in ii1ii ]
 ii1ii . sort ( )
 if 3 - 3: IiI11Ii111 / IiIIii11Ii - i1i1i1111I
 if 56 - 56: i1
 vwAppConfig . vwlog ( '{}--{}' . format ( g . user . f_OperatorName ,
 "允许Pass 门数={}-用户数={}" . format ( len ( i1iI1 ) , len ( ii1ii ) ) ) )
 if 56 - 56: I11iiIi11i1I - ooo000 . i1iiIII111 + i1iiIII111 / I1Ii1I1
 if 10 - 10: Oo * I11iiIi11i1I % IiIIii11Ii / OooOoo + i1
 I11IIiI1I1I ( doorDst = i1iI1 , userDst = ii1ii , opMode = 'btnAddPass_Click' , opMessage = '允许' ,
 controltimeseg = OooO0Oo )
 Oo0oO0O0O = i111i ( doorDst = i1iI1 , userDst = ii1ii , opMode = 'btnAddPass_Click' )
 if 14 - 14: I1I + I1Ii1I1
 if Oo0oO0O0O [ "updateConFailed" ] :
  oO00 = """Privilege已EditFinished
        但此次上传更新不 Successfully [原因有些ControllersCommunication不上]
        请稍后在Console重新上传"""
  vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 oO00 , Oo0oO0O0O [ "updateConFailed" ] ) )
  return oO00
  if 78 - 78: i1i1i1111I * I1Ii1I1
 return "OK"
 if 99 - 99: iI1iII1I1I1i - i1I % i1I - IiI11Ii111 * i1iiIII111 + OooOoo
 if 57 - 57: IIiIIiIi11I1
 if 57 - 57: ooOOO + Ii % I11iiIi11i1I + oOo0O00 . iI1iII1I1I1i - Ii
 if 8 - 8: i1i1i1111I + i1i1i1111I * IiI11Ii111
 if 77 - 77: iI1iII1I1I1i - oOO % Ii * i1I - I1I
 if 42 - 42: I11iiIi11i1I - Ii / Oo - i1i1i1111I + I11iiIi11i1I
 if 83 - 83: i1 . iI1iII1I1I1i
 if 57 - 57: IiI11Ii111 % IiIIii11Ii / oOo0O00 + Ooo0Ooo - i1iiIII111
 if 87 - 87: i1iiIII111 . i1iiIII111 . oOO . ooo000 * oOo0O00
 if 33 - 33: IiI11Ii111 * i1iiIII111 / i1I . OooOoo * oOo0O00 + ooo000
 if 17 - 17: i1i1i1111I * oOO + i1iiIII111 - I11iiIi11i1I / i1i1i1111I
 if 83 - 83: I11iiIi11i1I - Iii1i + oOo0O00 + I1I / IIiIIiIi11I1 + I1I
 if 29 - 29: i1i1i1111I / oOo0O00
 if 13 - 13: I11iiIi11i1I % i1iiIII111 . OooOoo % ooo000 % OooOoo
 if 21 - 21: IiI11Ii111 * I1Ii1I1
 if 93 - 93: Ooo0Ooo . i1 + IiI11Ii111 - oOo0O00
 if 97 - 97: i1 - i1 % IIiIIiIi11I1 + IiIIii11Ii / i1I * iI1iII1I1I1i
 if 60 - 60: I11iiIi11i1I - Ooo0Ooo % I1Ii1I1
 if 26 - 26: ooOOO / IIiIIiIi11I1 . oOO + I11iiIi11i1I . Oo
 if 37 - 37: I1Ii1I1
 if 35 - 35: OooOoo % i1i1i1111I - iI1iII1I1I1i / IiIIii11Ii
 if 4 - 4: ooo000 . IiIIii11Ii % ooo000 / i1i1i1111I
 if 48 - 48: i1iiIII111 . Oo
 if 92 - 92: OooOoo + Ii / IIiIIiIi11I1 + OooOoo * IIiIIiIi11I1 * iI1iII1I1I1i
 if 79 - 79: i1i1i1111I
 if 3 - 3: OooOoo / IiI11Ii111 % I11iiIi11i1I
 if 55 - 55: oOo0O00
 if 31 - 31: Ii . Ooo0Ooo / IiI11Ii111
 if 59 - 59: Oo
 if 64 - 64: Iii1i % I11iiIi11i1I * i1 % OooOoo * oOo0O00
 if 55 - 55: IiI11Ii111
 if 46 - 46: Ooo0Ooo % I1Ii1I1
 if 86 - 86: I11iiIi11i1I . i1i1i1111I + oOO % I11iiIi11i1I % Iii1i % ooo000
 if 61 - 61: ooo000
 if 48 - 48: Iii1i * i1i1i1111I + IiIIii11Ii
 if 31 - 31: Oo * i1iiIII111 % Ii / oOO + I1Ii1I1 + iI1iII1I1I1i
 if 90 - 90: I1Ii1I1 * i1i1i1111I / iI1iII1I1I1i * Ii
 if 38 - 38: I1I . Ii
 if 41 - 41: ooo000 % IIiIIiIi11I1 % ooOOO
 if 5 - 5: oOo0O00 / Ii + i1iiIII111 * Oo + Ooo0Ooo + ooo000
 if 96 - 96: i1iiIII111 - IIiIIiIi11I1 / IIiIIiIi11I1 * IiIIii11Ii
 if 67 - 67: Ooo0Ooo . Ooo0Ooo . IiI11Ii111
 if 24 - 24: i1iiIII111 + i1i1i1111I . oOo0O00 + iI1iII1I1I1i + IiI11Ii111
 if 92 - 92: iI1iII1I1I1i / iI1iII1I1I1i + IiIIii11Ii . IiI11Ii111
 if 56 - 56: Ii * ooo000 . IiIIii11Ii
 if 66 - 66: I1Ii1I1 * OooOoo . iI1iII1I1I1i % OooOoo . i1 . IiIIii11Ii
 if 47 - 47: Ii % OooOoo % iI1iII1I1I1i * IiIIii11Ii
 if 48 - 48: i1I . I11iiIi11i1I / ooo000 + i1iiIII111
 if 84 - 84: Oo / I1Ii1I1 . IIiIIiIi11I1
 if 67 - 67: Oo % ooOOO + iI1iII1I1I1i * I1I
 if 79 - 79: IIiIIiIi11I1 * Oo / OooOoo
 if 10 - 10: iI1iII1I1I1i / i1iiIII111 . IiIIii11Ii * i1i1i1111I
 if 71 - 71: oOo0O00 + I1Ii1I1 / I11iiIi11i1I + Oo / I1I
 if 18 - 18: Iii1i - IiIIii11Ii
 if 71 - 71: iI1iII1I1I1i + OooOoo % i1i1i1111I % oOo0O00 . ooo000
 if 92 - 92: I11iiIi11i1I - Ooo0Ooo - i1i1i1111I % i1iiIII111 / i1i1i1111I * iI1iII1I1I1i
 if 60 - 60: IiIIii11Ii % oOO / i1I * OooOoo / I11iiIi11i1I - Ii
 if 16 - 16: oOo0O00 / I1Ii1I1 / i1 + I11iiIi11i1I + oOo0O00
 if 11 - 11: oOO / OooOoo + oOo0O00
 if 79 - 79: I11iiIi11i1I . I1Ii1I1 * i1I % I1Ii1I1 / IiI11Ii111
 if 93 - 93: i1I + Iii1i . Ii . i1I * ooOOO
 if 84 - 84: Ooo0Ooo % IiI11Ii111
 if 82 - 82: IIiIIiIi11I1
 if 81 - 81: oOo0O00 + i1 - ooo000 * iI1iII1I1I1i + i1i1i1111I
 if 89 - 89: I1Ii1I1
 if 57 - 57: iI1iII1I1I1i - i1iiIII111 / OooOoo % i1iiIII111
 if 92 - 92: IiIIii11Ii * OooOoo - IiIIii11Ii
 if 66 - 66: i1iiIII111 . iI1iII1I1I1i / ooOOO . i1 - OooOoo
 if 13 - 13: oOo0O00
 if 50 - 50: i1 - i1iiIII111 / i1iiIII111 % I1Ii1I1 / IIiIIiIi11I1
 if 66 - 66: oOo0O00 - Iii1i - ooo000 . I11iiIi11i1I
 if 59 - 59: i1I / IiIIii11Ii
@ bp . route ( '/pri_clearall' , methods = [ 'POST' ] )
@ login_required
def web_pri_clearall ( ) :
 if 7 - 7: oOo0O00
 if 64 - 64: IIiIIiIi11I1 * oOO + Oo . OooOoo - ooOOO
 db . session . execute ( text ( vwAppConfig . cleartable ( "t_d_privilege" ) ) )
 db . session . commit ( )
 vwAppConfig . vwlog ( '{}--{}' . format ( g . user . f_OperatorName ,
 "Forbidden所有用户Pass全Department！" . format ( ) ) )
 if 94 - 94: IiIIii11Ii - ooo000 . Ii
 if 73 - 73: IiIIii11Ii / oOo0O00 % ooo000 . iI1iII1I1I1i % oOO
 Oo0oO0O0O = ooOO ( )
 if 44 - 44: OooOoo + IiI11Ii111 / ooo000 % Ii % Ii
 if 5 - 5: i1iiIII111 * IIiIIiIi11I1
 print ( Oo0oO0O0O )
 if Oo0oO0O0O [ "updateConFailed" ] :
  oO00 = """Privilege已清NoneFinished
        但此次上传更新不 Successfully [原因有些ControllersCommunication不上]
        请稍后在Console重新上传"""
  vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 oO00 , Oo0oO0O0O [ "updateConFailed" ] ) )
  return oO00
 return "OK"
 if 67 - 67: IiI11Ii111 / OooOoo % IiI11Ii111 + i1iiIII111
 if 21 - 21: oOo0O00 % i1iiIII111 % I11iiIi11i1I % oOO
@ bp . route ( '/pri_edit' , methods = [ 'GET' , 'POST' ] )
@ login_required
def web_pri_edit ( ) :
 OooO0O00o0 = db . session . query ( TBConsumer . f_ConsumerID , TBConsumer . f_ConsumerNO , TBConsumer . f_ConsumerName ,
 TBConsumer . f_CardNO , TBConsumer . f_BeginYMD ,
 TBConsumer . f_EndYMD , TBGroup . f_GroupName ) . join ( TBGroup ,
 TBConsumer . f_GroupID == TBGroup . f_GroupID ,
 isouter = True ) . order_by (
 TBConsumer . f_ConsumerNO )
 if 63 - 63: oOo0O00 % Iii1i - i1iiIII111 + Oo * i1I - oOo0O00
 oooOOO0OOooOO = OooO0O00o0 . all ( )
 if 93 - 93: Iii1i * IIiIIiIi11I1 % i1I + i1 % Ii * i1I
 OooO0O00o0 = db . session . query ( TBDoor . f_DoorID , TBDoor . f_DoorName , TBDoor . f_DoorNO ,
 TBController . f_ControllerSN ) . join ( TBController ,
 TBController . f_ControllerID == TBDoor . f_ControllerID ,
 isouter = False ) . order_by ( TBDoor . f_DoorName )
 o000Oo0oo0 = OooO0O00o0 . all ( )
 if 90 - 90: I1I
 OooO0O00o0 = db . session . query ( TBControlseg . f_ControlSegID , TBControlseg . f_ControlSegName ) . order_by (
 TBControlseg . f_ControlSegID )
 IIiI1iI = OooO0O00o0 . all ( )
 if 65 - 65: Ii - OooOoo * I1I % i1iiIII111 % IIiIIiIi11I1
 if 68 - 68: I1Ii1I1 + oOO - oOO + IiIIii11Ii
 if 87 - 87: ooOOO * IIiIIiIi11I1 % i1 / oOO + i1 + oOo0O00
 Ooo0OO = {
 "objlist" : oooOOO0OOooOO ,
 "objlistDoor" : o000Oo0oo0 ,
 "deleteUrl" : "/user_del" ,
 "losecardUrl" : "/user_losecard" ,
 "timeprofiles" : IIiI1iI
 }
 return render_template ( "wgcomm/pri-edit.html" , ** Ooo0OO )
 if 99 - 99: I1I * IIiIIiIi11I1 * i1iiIII111
 if 62 - 62: ooOOO % Oo + i1I
import time
if 87 - 87: ooo000 - OooOoo + Ii + i1i1i1111I + IiIIii11Ii
if 57 - 57: IIiIIiIi11I1 + I1I / ooOOO % ooOOO % Oo / IiI11Ii111
if 95 - 95: i1 / I11iiIi11i1I . i1 / Oo . Ooo0Ooo
if 43 - 43: Oo - OooOoo * oOO . Ooo0Ooo / IIiIIiIi11I1 * IIiIIiIi11I1
if 84 - 84: i1iiIII111 + oOo0O00
def i1i111iiIiiI ( doorDst , userDst , opMode , opMessage , controltimeseg = 1 ) :
 if 64 - 64: oOo0O00 * Ii
 I1iIII111Ii = "{}  \r\n\r\n 用户数 = {} \r\n\r\n 门数 = {} " . format ( opMessage , len ( doorDst ) , len ( userDst ) )
 if 65 - 65: I1I + i1iiIII111 . iI1iII1I1I1i / ooOOO
 if 92 - 92: i1iiIII111 . oOo0O00
 if 73 - 73: I1Ii1I1 / ooo000 % I11iiIi11i1I - i1i1i1111I + Oo - I1Ii1I1
 vwAppConfig . WriteLine ( "{}:  {} Start" . format ( opMode , opMessage ) )
 if 18 - 18: i1 + ooOOO . i1 - iI1iII1I1I1i
 if 97 - 97: oOo0O00 + i1I % Iii1i
 if 34 - 34: i1 + Oo . oOo0O00 - ooo000 / I11iiIi11i1I * oOo0O00
 vwAppConfig . wglog ( I1iIII111Ii . replace ( '\r\n' , ' ' ) )
 if 89 - 89: oOo0O00
 if 48 - 48: i1 / IIiIIiIi11I1 / iI1iII1I1I1i / IiI11Ii111 * IiIIii11Ii
 O0oo00o0O0 = 2000
 ooo00o00ooO = 10
 oo00Oo0OoOo0 = 100
 if 54 - 54: Ii % iI1iII1I1I1i % oOo0O00 * Iii1i
 O0 = 0
 iI = False
 oooOoOOoo0 = False
 if 94 - 94: IiIIii11Ii - iI1iII1I1I1i - ooo000 - oOO . IiIIii11Ii / Oo
 if len ( doorDst ) > ooo00o00ooO :
  Ii1iiiII11 = "tmpdoor{}" . format ( str ( time . time ( ) ) . replace ( '.' , '' ) )
  OoOOo = 'create table {} ( f_DoorID int)' . format ( Ii1iiiII11 )
  db . session . execute ( text ( OoOOo ) )
  db . session . commit ( )
  iI = True
  OoOOo = ""
  while O0 < len ( doorDst ) :
   if len ( OoOOo ) > 0 :
    OoOOo += ','
   OoOOo += '({})' . format ( str ( doorDst [ O0 ] ) )
   O0 += 1
   if len ( OoOOo ) > O0oo00o0O0 :
    OoOOo = 'Insert Into {}(f_DoorID) values{}' . format ( Ii1iiiII11 , OoOOo )
    db . session . execute ( text ( OoOOo ) )
    db . session . commit ( )
    OoOOo = ""
  if len ( OoOOo ) > 0 :
   OoOOo = 'Insert Into {}(f_DoorID) values{}' . format ( Ii1iiiII11 , OoOOo )
   db . session . execute ( text ( OoOOo ) )
   db . session . commit ( )
   if 36 - 36: Oo * Ii
   if 85 - 85: Iii1i % I1I / Oo . IiI11Ii111
 if len ( userDst ) > oo00Oo0OoOo0 :
  I11ii1iIIi1 = "tmpuser{}" . format ( str ( time . time ( ) ) . replace ( '.' , '' ) )
  OoOOo = 'create table {} ( f_ConsumerID int)' . format ( I11ii1iIIi1 )
  db . session . execute ( text ( OoOOo ) )
  db . session . commit ( )
  oooOoOOoo0 = True
  OoOOo = ""
  i1Ii = 0
  if 94 - 94: i1I + i1iiIII111 % oOo0O00 / I11iiIi11i1I / i1
  while i1Ii < len ( userDst ) :
   if len ( OoOOo ) > 0 :
    OoOOo += ','
   OoOOo += '({})' . format ( str ( userDst [ i1Ii ] ) )
   i1Ii += 1
   if len ( OoOOo ) > O0oo00o0O0 :
    OoOOo = 'Insert Into {}(f_ConsumerID) values{}' . format ( I11ii1iIIi1 , OoOOo )
    db . session . execute ( text ( OoOOo ) )
    db . session . commit ( )
    OoOOo = ""
  if len ( OoOOo ) > 0 :
   OoOOo = 'Insert Into {}(f_ConsumerID) values{}' . format ( I11ii1iIIi1 , OoOOo )
   db . session . execute ( text ( OoOOo ) )
   db . session . commit ( )
   if 53 - 53: Ii + i1I % I1Ii1I1
 O0 = 0
 while O0 < len ( doorDst ) :
  OO = ""
  OOOoOOo0OooO0 = 0
  if not iI :
   while OOOoOOo0OooO0 < ooo00o00ooO and O0 < len ( doorDst ) :
    OO += str ( doorDst [ O0 ] ) + ","
    O0 += 1
    OOOoOOo0OooO0 += 1
   OO += "0"
   OO = " f_DoorID IN (" + OO + " ) "
  else :
   OO = "( {}.f_DoorID =  t_d_Privilege.f_DoorID) " . format ( Ii1iiiII11 )
   O0 = len ( doorDst )
   if 19 - 19: oOO . Ooo0Ooo - I11iiIi11i1I % OooOoo
  i1Ii = 0
  if 50 - 50: I1I + i1iiIII111
  while i1Ii < len ( userDst ) :
   if 83 - 83: iI1iII1I1I1i
   if 48 - 48: oOO
   iI111i = ""
   if not oooOoOOoo0 :
    if 10 - 10: oOO % I1I
    while i1Ii < len ( userDst ) :
     iI111i += str ( userDst [
 i1Ii ] ) + ","
     i1Ii = i1Ii + 1
     if len ( iI111i ) > O0oo00o0O0 :
      break ;
    iI111i += "0"
   else :
    i1Ii = len ( userDst )
    iI111i = 'SELECT f_ConsumerID From {}' . format ( I11ii1iIIi1 )
    if 62 - 62: oOo0O00 + Iii1i
   OoOOo = ""
   if not iI :
    if len ( OO ) > 0 :
     OoOOo += OO
    else :
     OoOOo += "  1>0 "
     if 28 - 28: Oo * IIiIIiIi11I1
    if len ( iI111i ) > 0 :
     OoOOo += " AND f_ConsumerID IN (" + iI111i + " ) "
    if len ( OoOOo ) == 0 :
     OoOOo = "DELETE FROM  t_d_Privilege "
    else :
     OoOOo = "DELETE FROM  t_d_Privilege  WHERE  " + OoOOo
   else :
    OoOOo = "DELETE FROM  t_d_Privilege  WHERE f_ConsumerID IN ({}) and  t_d_Privilege.f_DoorID in (SELECT f_DoorID From {})  " . format (
 iI111i , Ii1iiiII11 )
   db . session . execute ( text ( OoOOo ) )
   db . session . commit ( )
   if 32 - 32: I1I % i1 - i1iiIII111 % ooo000 + oOO - IiIIii11Ii
   if 40 - 40: I11iiIi11i1I + iI1iII1I1I1i - Oo
   if 93 - 93: I1I + i1iiIII111 + Ii - i1I
   if 29 - 29: Iii1i / oOO + i1I % Ooo0Ooo * OooOoo + I1I
 vwAppConfig . WriteLine ( "DELETE FROM  t_d_Privilege End" )
 if 43 - 43: i1I - i1
 if opMode in ( 'btnAddPassAndUpload_Click' , 'btnAddPass_Click' ) :
  vwAppConfig . WriteLine ( "INSERT INTO t_d_Privilege Start" )
  if 64 - 64: i1iiIII111 * IIiIIiIi11I1 + IIiIIiIi11I1 * I1Ii1I1 - IiIIii11Ii
  if 22 - 22: oOO * IIiIIiIi11I1
  if 24 - 24: Ii * Ii % Ii . Ooo0Ooo . OooOoo
  i1Ii = 0 ;
  O0 = 0
  if 81 - 81: OooOoo . Iii1i
  if 28 - 28: IiIIii11Ii - IiI11Ii111 . IiI11Ii111 * IIiIIiIi11I1 - Iii1i
  if 1 - 1: Ooo0Ooo % Iii1i . ooOOO % oOo0O00 % Iii1i
  while O0 < len ( doorDst ) :
   OO = ""
   OOOoOOo0OooO0 = 0
   if not iI :
    while OOOoOOo0OooO0 < ooo00o00ooO and O0 < len ( doorDst ) :
     OO += str ( doorDst [ O0 ] ) + "," ;
     O0 += 1
     OOOoOOo0OooO0 += 1
    OO += "0" ;
    OO = " f_DoorID IN (" + OO + " ) "
   else :
    OO = " {}.f_DoorID =  t_d_Privilege.f_DoorID " . format ( Ii1iiiII11 )
    O0 = len ( doorDst )
    if 65 - 65: Ooo0Ooo * Oo / I11iiIi11i1I . i1 / IiI11Ii111 / I11iiIi11i1I
   i1Ii = 0
   while i1Ii < len ( userDst ) :
    iI111i = "" ;
    if not oooOoOOoo0 :
     while i1Ii < len ( userDst ) :
      iI111i += str ( userDst [
 i1Ii ] ) + ","
      i1Ii = i1Ii + 1
      if len ( iI111i ) > O0oo00o0O0 :
       break ;
     iI111i += "0"
    else :
     i1Ii = len ( userDst )
     iI111i = 'SELECT f_ConsumerID From {}' . format ( I11ii1iIIi1 )
     if 33 - 33: ooo000 + IiIIii11Ii . ooo000
    if not iI :
     OoOOo = "INSERT INTO t_d_Privilege (f_ConsumerID, f_DoorID ,f_ControllerID, f_DoorNO, f_ControlSegID)"
     OoOOo += " SELECT t_b_Consumer.f_ConsumerID, t_b_Door.f_DoorID, t_b_Door.f_ControllerID ,t_b_Door.f_DoorNO, " + str ( controltimeseg ) + " AS f_ControlSegID  "
     if 59 - 59: i1 / i1i1i1111I + Ii * ooo000 . ooo000
     OoOOo += " FROM t_b_Consumer, t_b_Door "
     OoOOo += " WHERE  t_b_Consumer.f_DoorEnabled=1 "
     if len ( iI111i ) > 0 :
      OoOOo += " AND f_ConsumerID IN (" + iI111i + " ) " ;
     OoOOo += " AND   " + OO + " " ;
    else :
     OO = " {}.f_DoorID =  t_b_Door.f_DoorID " . format ( Ii1iiiII11 )
     OoOOo = "INSERT INTO t_d_Privilege (f_ConsumerID, f_DoorID ,f_ControllerID, f_DoorNO, f_ControlSegID)"
     OoOOo += " SELECT t_b_Consumer.f_ConsumerID, t_b_Door.f_DoorID, t_b_Door.f_ControllerID ,t_b_Door.f_DoorNO, " + str ( controltimeseg ) + " AS f_ControlSegID  "
     if 49 - 49: Ii - Iii1i * I1Ii1I1 * IIiIIiIi11I1 . Ooo0Ooo
     OoOOo += " FROM t_b_Consumer, t_b_Door, {} " . format ( Ii1iiiII11 )
     OoOOo += " WHERE  t_b_Consumer.f_DoorEnabled=1 "
     if len ( iI111i ) > 0 :
      OoOOo += " AND f_ConsumerID IN (" + iI111i + " ) "
     OoOOo += " AND   " + OO + " "
    db . session . execute ( text ( OoOOo ) )
    db . session . commit ( )
    if 83 - 83: Oo % Ii % i1
    if 28 - 28: IIiIIiIi11I1 % Ii + ooOOO . i1I % Ii * I1Ii1I1
    if 41 - 41: I1I
    if 76 - 76: ooo000 * i1i1i1111I
    if 39 - 39: i1 % i1I
    if 50 - 50: i1iiIII111 % OooOoo - i1i1i1111I * IiIIii11Ii % Oo . Ooo0Ooo
    if 30 - 30: i1iiIII111
    if 78 - 78: ooo000 % Iii1i + ooOOO * IIiIIiIi11I1 - i1
    if 46 - 46: Ooo0Ooo - i1I / ooo000 * IiI11Ii111 . oOo0O00
    if 32 - 32: i1i1i1111I . OooOoo + OooOoo - ooo000 * IiIIii11Ii + Oo
    if 12 - 12: oOo0O00
    if 57 - 57: Oo + i1i1i1111I / I1Ii1I1
    if 56 - 56: oOO % Ooo0Ooo % Iii1i . i1i1i1111I
    if 46 - 46: IiI11Ii111 . i1iiIII111 % Iii1i - Ooo0Ooo + ooo000
    if 100 - 100: oOO
    if 32 - 32: I1Ii1I1 % ooo000 * OooOoo / oOo0O00 + ooOOO
 vwAppConfig . WriteLine ( "INSERT INTO t_d_Privilege End" )
 if 64 - 64: I1Ii1I1 . Ooo0Ooo
 if 36 - 36: IIiIIiIi11I1 + IiIIii11Ii . i1 + IIiIIiIi11I1
 if 77 - 77: iI1iII1I1I1i / OooOoo . Iii1i + i1iiIII111 - IiI11Ii111
 if opMode not in ( 'btnAddPassAndUpload_Click' , 'btnDeletePassAndUpload_Click' ) :
  return True
  if 49 - 49: i1iiIII111 - IiI11Ii111 - OooOoo
  if 39 - 39: I1I % i1iiIII111 - I1Ii1I1
 if iI :
  OoOOo = 'drop table {}' . format ( Ii1iiiII11 )
  db . session . execute ( text ( OoOOo ) )
  db . session . commit ( )
 if oooOoOOoo0 :
  OoOOo = 'drop table {}' . format ( I11ii1iIIi1 )
  db . session . execute ( text ( OoOOo ) )
  db . session . commit ( )
 pass
 return True
 if 51 - 51: IIiIIiIi11I1 + i1 % i1iiIII111
 if 49 - 49: IiIIii11Ii - i1I . I1I
 if 76 - 76: oOO / iI1iII1I1I1i . I1I * oOo0O00 - i1i1i1111I
def I11IIiI1I1I ( doorDst , userDst , opMode , opMessage , controltimeseg = 1 ) :
 if 53 - 53: OooOoo - oOo0O00 * ooOOO / OooOoo * Ooo0Ooo * ooo000
 if 10 - 10: IIiIIiIi11I1 % ooo000 % I11iiIi11i1I % Ooo0Ooo
 if 70 - 70: IiIIii11Ii
 if 90 - 90: i1i1i1111I % i1 . IiIIii11Ii * IiI11Ii111 / Ii
 if 73 - 73: ooo000 * Ooo0Ooo + Iii1i . ooOOO . I11iiIi11i1I / I11iiIi11i1I
 vwAppConfig . WriteLine ( "{}:  {} Start" . format ( opMode , opMessage ) )
 if 72 - 72: i1I * iI1iII1I1I1i / ooo000 + i1I - I11iiIi11i1I
 if 20 - 20: IIiIIiIi11I1 . oOo0O00 . Ooo0Ooo
 if 11 - 11: OooOoo
 if 45 - 45: iI1iII1I1I1i + I11iiIi11i1I / IIiIIiIi11I1
 if 45 - 45: iI1iII1I1I1i . iI1iII1I1I1i * i1i1i1111I + oOo0O00
 if 6 - 6: Iii1i . Oo + I1Ii1I1 * i1 * I1Ii1I1 % oOO
 if 21 - 21: Ooo0Ooo % i1 - ooo000
 if 81 - 81: Ooo0Ooo / ooo000
 if 4 - 4: I1I % i1I - ooo000 - I1I . ooOOO / i1i1i1111I
 if 74 - 74: oOO
 if 24 - 24: I1I + Oo - ooOOO
 if 86 - 86: i1iiIII111 % ooo000 % ooo000 % i1I
 if 15 - 15: iI1iII1I1I1i + I1Ii1I1 % oOo0O00
 if 79 - 79: OooOoo . Oo + oOo0O00 / I1Ii1I1 . IiIIii11Ii
 I1i1IIiI = vwAppConfig . getStrFromArray ( doorDst )
 iIiiII1iI = vwAppConfig . getStrFromArray ( userDst )
 if 2 - 2: I1I / oOO - IIiIIiIi11I1 % Ooo0Ooo
 if 88 - 88: iI1iII1I1I1i - I1Ii1I1 - i1I . Iii1i
 if 98 - 98: Ii + ooOOO
 if 29 - 29: I1Ii1I1 + i1I - IIiIIiIi11I1 * I11iiIi11i1I % Oo
 if 74 - 74: ooOOO
 if 100 - 100: oOO + iI1iII1I1I1i . I1I % Oo - i1
 oOOoOooo0 = TBDoor . query . count ( )
 O0oo = TBConsumer . query . count ( )
 OoOOo = "DELETE FROM  t_d_Privilege  WHERE f_ConsumerID IN ({}) and  f_DoorID in ({})  " . format ( iIiiII1iI ,
 I1i1IIiI )
 if oOOoOooo0 == len ( doorDst ) and O0oo == len ( userDst ) :
  if 27 - 27: i1I
  OoOOo = vwAppConfig . cleartable ( "t_d_Privilege" )
 else :
  if oOOoOooo0 == len ( doorDst ) :
   OoOOo = "DELETE FROM  t_d_Privilege  WHERE f_ConsumerID IN ({})" . format ( iIiiII1iI )
  elif O0oo == len ( userDst ) :
   OoOOo = "DELETE FROM  t_d_Privilege  WHERE f_DoorID in ({})  " . format ( I1i1IIiI )
 db . session . execute ( text ( OoOOo ) )
 db . session . commit ( )
 vwAppConfig . WriteLine ( "DELETE FROM  t_d_Privilege End" )
 if 45 - 45: IiI11Ii111 + I1Ii1I1 % oOo0O00 + i1I + ooOOO
 if opMode in ( 'btnAddPassAndUpload_Click' , 'btnAddPass_Click' ) :
  vwAppConfig . WriteLine ( "INSERT INTO t_d_Privilege Start" )
  OoOOo = "INSERT INTO t_d_Privilege (f_ConsumerID, f_DoorID ,f_ControllerID, f_DoorNO, f_ControlSegID)"
  OoOOo += " SELECT t_b_Consumer.f_ConsumerID, t_b_Door.f_DoorID, t_b_Door.f_ControllerID ,t_b_Door.f_DoorNO, " + str ( controltimeseg ) + " AS f_ControlSegID  "
  if 66 - 66: OooOoo . Ii - OooOoo + OooOoo * OooOoo / i1iiIII111
  OoOOo += " FROM t_b_Consumer, t_b_Door "
  OoOOo += " WHERE  t_b_Consumer.f_DoorEnabled=1 "
  if 32 - 32: IIiIIiIi11I1 - i1I / ooOOO * Ooo0Ooo * iI1iII1I1I1i - i1i1i1111I
  if O0oo != len ( userDst ) :
   OoOOo += " AND f_ConsumerID IN (" + iIiiII1iI + " ) " ;
  if oOOoOooo0 != len ( doorDst ) :
   OoOOo += " AND   " + " f_DoorID IN (" + I1i1IIiI + " ) " + " " ;
  db . session . execute ( text ( OoOOo ) )
  db . session . commit ( )
  if 82 - 82: ooo000
  vwAppConfig . WriteLine ( "INSERT INTO t_d_Privilege End" )
  if 66 - 66: IiIIii11Ii + IIiIIiIi11I1 - i1I + i1i1i1111I . iI1iII1I1I1i * IiIIii11Ii
  if 9 - 9: I1I - I1I - ooOOO - oOo0O00 + i1iiIII111
  if 71 - 71: i1I / i1iiIII111 - Ii * Oo . iI1iII1I1I1i
 if opMode not in ( 'btnAddPassAndUpload_Click' , 'btnDeletePassAndUpload_Click' ) :
  return True
 pass
 return True
 if 3 - 3: I1Ii1I1
 if 57 - 57: Ooo0Ooo . OooOoo / oOo0O00 * I1Ii1I1
 if 36 - 36: IiIIii11Ii
def o00ooO0 ( ) :
 OooO0O00o0 = db . session . query ( TBController . f_ControllerSN , TBConsumer . f_CardNO , TDPrivilege . f_DoorNO ,
 TDPrivilege . f_ControlSegID ,
 TBConsumer . f_BeginYMD , TBConsumer . f_EndYMD ,
 TBConsumer . f_PIN ) . join ( TBController ,
 TDPrivilege . f_ControllerID == TBController . f_ControllerID ) . join (
 TBConsumer , TDPrivilege . f_ConsumerID == TBConsumer . f_ConsumerID ) . filter (
 TBConsumer . f_CardNO . isnot ( None ) ) . filter ( TBController . f_Enabled >= 1 ) . order_by (
 TBController . f_ControllerSN ) . order_by (
 TBConsumer . f_CardNO )
 oooOOO0OOooOO = OooO0O00o0 . all ( )
 if 40 - 40: i1 * i1i1i1111I - Oo * I1I . i1i1i1111I - OooOoo
 Iio0oOooOo = [ ]
 iIIiIi1 = [ ]
 i1i11iII1i = "uploadEditPrivilege"
 I1Iiiiii11I = 0
 OooO0oo = [ ]
 oOo000o0OO0o , IiiI11i1 , IiI1II1 = 0 , None , None
 Ii1 = [ 0 , 0 , 0 , 0 ]
 for iiiiI1 in oooOOO0OOooOO :
  if I1Iiiiii11I != iiiiI1 . f_ControllerSN :
   if I1Iiiiii11I > 0 :
    OooO0oo . append ( {
 "CardNO" : [
 oOo000o0OO0o
 ] ,
 "BeginDateTime" : IiiI11i1 ,
 "EndDateTime" : IiI1II1 ,
 "Door1TimeProfileID" : Ii1 [ 0 ] ,
 "Door2TimeProfileID" : Ii1 [ 1 ] ,
 "Door3TimeProfileID" : Ii1 [ 2 ] ,
 "Door4TimeProfileID" : Ii1 [ 3 ] ,
 "UserPassword" : O0Oo0000
 } )
    IIi = ( {
 "jsonrpc" : "2.0" ,
 "method" : "UploadAllPrivileges" ,
 "params" : [
 {
 "ControllerSN" : I1Iiiiii11I ,
 "Privilege" : OooO0oo
 }
 ] ,
 "id" : 4004
 } )
    if iII11111iI ( IIi ) == "OK" :
     Iio0oOooOo . append ( I1Iiiiii11I )
    else :
     iIIiIi1 . append ( I1Iiiiii11I )
   OooO0oo = [ ]
   I1Iiiiii11I = iiiiI1 . f_ControllerSN
  if oOo000o0OO0o != iiiiI1 . f_CardNO :
   if oOo000o0OO0o > 0 :
    OooO0oo . append ( {
 "CardNO" : [
 oOo000o0OO0o
 ] ,
 "BeginDateTime" : IiiI11i1 ,
 "EndDateTime" : IiI1II1 ,
 "Door1TimeProfileID" : Ii1 [ 0 ] ,
 "Door2TimeProfileID" : Ii1 [ 1 ] ,
 "Door3TimeProfileID" : Ii1 [ 2 ] ,
 "Door4TimeProfileID" : Ii1 [ 3 ] ,
 "UserPassword" : O0Oo0000
 } )
    if 90 - 90: i1 * i1 . Ooo0Ooo . Oo
   oOo000o0OO0o = iiiiI1 . f_CardNO
   O0Oo0000 = iiiiI1 . f_PIN
   if 59 - 59: Ii % I1Ii1I1 + Iii1i . OooOoo * Iii1i
   if 21 - 21: I11iiIi11i1I + ooOOO % IiIIii11Ii / OooOoo
   IiiI11i1 = iiiiI1 . f_BeginYMD . strftime ( '%Y-%m-%d %H:%M:%S' )
   IiI1II1 = iiiiI1 . f_EndYMD . strftime ( '%Y-%m-%d %H:%M:%S' )
   if 96 - 96: Oo * i1iiIII111 . Ooo0Ooo
   if 35 - 35: ooOOO . i1I * i1i1i1111I * iI1iII1I1I1i - I11iiIi11i1I
  o0oOoOo00 = iiiiI1 . f_DoorNO
  Ii1 [ o0oOoOo00 - 1 ] = iiiiI1 . f_ControlSegID
  if not vwAppConfigParam . extfunc5678_timeprofile :
   if Ii1 [ o0oOoOo00 - 1 ] > 1 :
    Ii1 [ o0oOoOo00 - 1 ] = 1
    if 93 - 93: i1
 if I1Iiiiii11I > 0 :
  OooO0oo . append ( {
 "CardNO" : [
 oOo000o0OO0o
 ] ,
 "BeginDateTime" : IiiI11i1 ,
 "EndDateTime" : IiI1II1 ,
 "Door1TimeProfileID" : Ii1 [ 0 ] ,
 "Door2TimeProfileID" : Ii1 [ 1 ] ,
 "Door3TimeProfileID" : Ii1 [ 2 ] ,
 "Door4TimeProfileID" : Ii1 [ 3 ] ,
 "UserPassword" : O0Oo0000
 } )
  IIi = ( {
 "jsonrpc" : "2.0" ,
 "method" : "UploadAllPrivileges" ,
 "params" : [
 {
 "ControllerSN" : I1Iiiiii11I ,
 "Privilege" : OooO0oo
 }
 ] ,
 "id" : 4004
 } )
  if iII11111iI ( IIi ) == "OK" :
   Iio0oOooOo . append ( I1Iiiiii11I )
  else :
   iIIiIi1 . append ( I1Iiiiii11I )
 return { "updateConOK" : Iio0oOooOo , "updateConFailed" : iIIiIi1 }
 if 95 - 95: Ii . i1 . IIiIIiIi11I1 . ooo000 + OooOoo
 if 23 - 23: oOO
 if 92 - 92: Ooo0Ooo * i1iiIII111 / Ooo0Ooo / i1iiIII111 * i1i1i1111I + i1I
def o0ooo0oOoO ( ) :
 OooO0O00o0 = db . session . query ( TBController . f_ControllerSN ) . filter ( TBController . f_Enabled >= 1 ) . order_by (
 TBController . f_ControllerSN )
 oooOOO0OOooOO = OooO0O00o0 . all ( )
 if 37 - 37: i1i1i1111I + iI1iII1I1I1i % Iii1i
 Iio0oOooOo = [ ]
 iIIiIi1 = [ ]
 i1i11iII1i = "uploadClearPrivilege"
 for iiiiI1 in oooOOO0OOooOO :
  I1Iiiiii11I = iiiiI1 . f_ControllerSN
  IIi = ( {
 "jsonrpc" : "2.0" ,
 "method" : "PrivilegeClear" ,
 "params" : [
 {
 "ControllerSN" : I1Iiiiii11I
 }
 ] ,
 "id" : 4004
 } )
  if iII11111iI ( IIi ) == "OK" :
   Iio0oOooOo . append ( I1Iiiiii11I )
  else :
   iIIiIi1 . append ( I1Iiiiii11I )
 return { "updateConOK" : Iio0oOooOo , "updateConFailed" : iIIiIi1 }
 if 48 - 48: i1I + oOo0O00
 if 95 - 95: iI1iII1I1I1i / i1I + I1I - oOO * i1
def ooOO ( ) :
 iii1I11i = WGControllerPri2023 ( )
 OooO0O00o0 = db . session . query ( TBController . f_ControllerSN ) . filter ( TBController . f_Enabled >= 1 ) . order_by (
 TBController . f_ControllerSN )
 oooOOO0OOooOO = OooO0O00o0 . all ( )
 if 43 - 43: ooo000
 i1i11iII1i = "uploadClearPrivilege"
 for iiiiI1 in oooOOO0OOooOO :
  I1Iiiiii11I = iiiiI1 . f_ControllerSN
  IIi = ( {
 "jsonrpc" : "2.0" ,
 "method" : "PrivilegeClear" ,
 "params" : [
 {
 "ControllerSN" : I1Iiiiii11I
 }
 ] ,
 "id" : 4004
 } )
  o0oOO = threading . Thread ( target = iIiii1I1II1i1 , args = ( I1Iiiiii11I , IIi , iii1I11i ) )
  o0oOO . start ( )
  if 13 - 13: ooo000 / i1I . Ii % OooOoo - i1
 OO00OOO = time . time ( ) + 10
 while time . time ( ) < OO00OOO :
  if len ( iii1I11i . uploadedSNOK ) + len ( iii1I11i . uploadedSNFailed ) == len ( iii1I11i . uploadedSN ) :
   break
  time . sleep ( 0.1 )
 return { "updateConOK" : iii1I11i . uploadedSNOK , "updateConFailed" : iii1I11i . uploadedSNFailed }
 if 35 - 35: I1I . OooOoo
 if 100 - 100: OooOoo . I1Ii1I1 . iI1iII1I1I1i - Ooo0Ooo + Oo
def uploadDeletePrivilegeByThread ( cardNO ) :
 iii1I11i = WGControllerPri2023 ( )
 if 69 - 69: iI1iII1I1I1i / iI1iII1I1I1i + ooOOO
 OooO0O00o0 = db . session . query ( distinct ( TBController . f_ControllerSN ) ) . join ( TDPrivilege ,
 TBController . f_ControllerID == TDPrivilege . f_ControllerID ) . filter (
 TBController . f_Enabled >= 1 ) . order_by (
 TBController . f_ControllerSN )
 oooOOO0OOooOO = OooO0O00o0 . all ( )
 if oooOOO0OOooOO is None :
  return { "updateConOK" : [ ] , "updateConFailed" : [ ] }
 i1i11iII1i = "uploadDeletePrivilege"
 for iiiiI1 in oooOOO0OOooOO :
  I1Iiiiii11I = iiiiI1 [ 0 ]
  IIi = ( {
 "jsonrpc" : "2.0" ,
 "method" : "DeletePrivilege" ,
 "params" : [
 {
 "ControllerSN" : I1Iiiiii11I ,
 "Privilege" : [ { "CardNO" : [ cardNO ] } ]
 }
 ] ,
 "id" : 4002
 } )
  o0oOO = threading . Thread ( target = iIiii1I1II1i1 , args = ( I1Iiiiii11I , IIi , iii1I11i ) )
  o0oOO . start ( )
  if 16 - 16: I1Ii1I1
  if 88 - 88: IiI11Ii111 * I1I . i1iiIII111
 OO00OOO = time . time ( ) + 3
 while time . time ( ) < OO00OOO :
  if len ( iii1I11i . uploadedSNOK ) + len ( iii1I11i . uploadedSNFailed ) == len ( iii1I11i . uploadedSN ) :
   break
  time . sleep ( 0.1 )
 return { "updateConOK" : iii1I11i . uploadedSNOK , "updateConFailed" : iii1I11i . uploadedSNFailed }
 if 19 - 19: i1
 if 46 - 46: Ii % oOo0O00 * I1Ii1I1 + Iii1i
 if 52 - 52: oOO % Oo / Oo - OooOoo
def i111i ( doorDst , userDst , opMode , bUploadAllUser = False ) :
 print ( "uploadSelectedPrivilege" )
 iii1I11i = WGControllerPri2023 ( )
 if 16 - 16: Ii
 if 100 - 100: I1I / ooo000
 I1i1IIiI = ""
 for OOOOO in doorDst :
  I1i1IIiI += str ( OOOOO ) + ","
 I1i1IIiI += '0'
 iIiiII1iI = ""
 for OOOOO in userDst :
  iIiiII1iI += str ( OOOOO ) + ","
 iIiiII1iI += '0'
 if 48 - 48: i1i1i1111I * i1I % i1i1i1111I + i1i1i1111I . iI1iII1I1I1i / OooOoo
 if 12 - 12: Ii . Ii - I1Ii1I1
 if 74 - 74: ooo000 * Iii1i - Ooo0Ooo - I1Ii1I1
 if 46 - 46: ooOOO / ooOOO
 if 58 - 58: IiI11Ii111 . IiI11Ii111
 if 79 - 79: oOo0O00 * IIiIIiIi11I1
 if 53 - 53: Ii - ooOOO . OooOoo - I1I - I11iiIi11i1I
 if 32 - 32: Iii1i % IiIIii11Ii - oOO - IiIIii11Ii - I11iiIi11i1I % i1iiIII111
 OoO0 = db . session . query ( TBConsumer . f_CardNO ) . filter ( TBConsumer . f_CardNO is not None ) . filter (
 TBConsumer . f_ConsumerID . in_ ( userDst ) ) . all ( )
 if 29 - 29: ooOOO
 if 8 - 8: IiIIii11Ii % i1 % Oo / i1
 OooO0O00o0 = db . session . query ( TBController . f_ControllerID , TBController . f_ControllerSN ) . join ( TBDoor ,
 TBDoor . f_ControllerID == TBController . f_ControllerID ) . filter (
 TBDoor . f_DoorID . in_ ( doorDst ) )
 oooOOO0OOooOO = OooO0O00o0 . all ( )
 for OOOOO in oooOOO0OOooOO :
  I1Iiiiii11I = OOOOO . f_ControllerSN
  if I1Iiiiii11I not in iii1I11i . uploadedSN :
   I1ii1IIiii = OOOOO . f_ControllerID
   iii1I11i . uploadedSN . append ( I1Iiiiii11I )
   o0oOO = threading . Thread ( target = Oo00O00o0oO , args = ( I1Iiiiii11I , I1ii1IIiii , iii1I11i ) )
   o0oOO . start ( )
 ooooo0oo0 = time . time ( )
 while time . time ( ) < ooooo0oo0 + 10 :
  if len ( iii1I11i . uploadedSNConnectedOK ) + len ( iii1I11i . uploadedSNFailed ) == len ( iii1I11i . uploadedSN ) :
   break
  time . sleep ( 0.1 )
 print ( "uploadedSNConnectedOK" )
 print ( iii1I11i . uploadedSNConnectedOK )
 o0ooO0o = 0
 oo = False
 if len ( userDst ) > 10 :
  oo = True
 if bUploadAllUser :
  oo = True
 if len ( iii1I11i . uploadedSNConnectedOK ) > 0 :
  for iIiI11I1iI in range ( len ( iii1I11i . uploadedSNConnectedOK ) ) :
   I1ii1IIiii = iii1I11i . uploadedIdConnectedOK [ iIiI11I1iI ]
   I1Iiiiii11I = iii1I11i . uploadedSNConnectedOK [ iIiI11I1iI ]
   if oo :
    OooO0O00o0 = db . session . query ( TBConsumer . f_CardNO , TDPrivilege . f_DoorNO ,
 TDPrivilege . f_ControlSegID ,
 TBConsumer . f_BeginYMD , TBConsumer . f_EndYMD ,
 TBConsumer . f_PIN ) . join (
 TBConsumer , TDPrivilege . f_ConsumerID == TBConsumer . f_ConsumerID ) . filter (
 TBConsumer . f_CardNO . isnot ( None ) ) . filter ( TDPrivilege . f_ControllerID == I1ii1IIiii ) . order_by (
 TBConsumer . f_CardNO )
    oooOOO0OOooOO = OooO0O00o0 . all ( )
   else :
    if 39 - 39: I1Ii1I1 / Ooo0Ooo * IIiIIiIi11I1
    if 84 - 84: oOO / IiI11Ii111 * IiIIii11Ii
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
    OooO0O00o0 = db . session . query ( TBConsumer . f_CardNO , TDPrivilege . f_DoorNO ,
 TDPrivilege . f_ControlSegID ,
 TBConsumer . f_BeginYMD , TBConsumer . f_EndYMD ,

    TBConsumer . f_PIN ) . filter ( TDPrivilege . f_ConsumerID . in_ ( userDst ) ) . join (
 TBConsumer , TDPrivilege . f_ConsumerID == TBConsumer . f_ConsumerID ) . filter (

    TBConsumer . f_CardNO . isnot ( None ) ) . filter ( TDPrivilege . f_ControllerID == I1ii1IIiii ) . filter (
 TBConsumer . f_DoorEnabled == 1 ) . order_by (
 TBConsumer . f_CardNO )
    oooOOO0OOooOO = OooO0O00o0 . all ( )
    if 93 - 93: ooOOO % oOo0O00 * i1 + Ii . i1I - oOO
    if 63 - 63: IiIIii11Ii . Iii1i
   i1i11iII1i = "uploadEditPrivilege"
   if 55 - 55: oOo0O00
   OooO0oo = [ ]
   ooo = [ ]
   oOo000o0OO0o , IiiI11i1 , IiI1II1 = 0 , None , None
   Ii1 = [ 0 , 0 , 0 , 0 ]
   if 22 - 22: i1i1i1111I + Oo - ooo000 + IIiIIiIi11I1 - ooOOO * i1i1i1111I
   O0Oo0000 = 0
   if len ( oooOOO0OOooOO ) > 0 :
    for iiiiI1 in oooOOO0OOooOO :
     if oOo000o0OO0o != iiiiI1 . f_CardNO :
      if oOo000o0OO0o > 0 :
       ooo . append ( oOo000o0OO0o )
       OooO0oo . append ( {
 "CardNO" : [
 oOo000o0OO0o
 ] ,
 "BeginDateTime" : IiiI11i1 ,
 "EndDateTime" : IiI1II1 ,
 "Door1TimeProfileID" : Ii1 [ 0 ] ,
 "Door2TimeProfileID" : Ii1 [ 1 ] ,
 "Door3TimeProfileID" : Ii1 [ 2 ] ,
 "Door4TimeProfileID" : Ii1 [ 3 ] ,
 "UserPassword" : O0Oo0000
 } )
       if 83 - 83: I1Ii1I1 - ooo000 + I1Ii1I1 + Ii - ooOOO
      oOo000o0OO0o = iiiiI1 . f_CardNO
      O0Oo0000 = iiiiI1 . f_PIN
      if 57 - 57: i1 + i1I + OooOoo . Oo
      if 11 - 11: oOO + i1I - oOO / ooo000 . Ooo0Ooo % oOO
      if 88 - 88: i1 % oOo0O00 - ooo000 . Ii
      if 65 - 65: i1I % IiI11Ii111 * Oo / I1Ii1I1 - I1Ii1I1
      IiiI11i1 = vwAppConfig . getStrOfDatetime ( vwAppConfig . strtotime ( iiiiI1 . f_BeginYMD ) )
      IiI1II1 = vwAppConfig . getStrOfDatetime ( vwAppConfig . strtotime ( iiiiI1 . f_EndYMD ) )
      if 28 - 28: Ii / Ooo0Ooo
     o0oOoOo00 = iiiiI1 . f_DoorNO
     Ii1 [ o0oOoOo00 - 1 ] = iiiiI1 . f_ControlSegID
     if not vwAppConfigParam . extfunc5678_timeprofile :
      if Ii1 [ o0oOoOo00 - 1 ] > 1 :
       Ii1 [ o0oOoOo00 - 1 ] = 1
       if 11 - 11: I1I - OooOoo * ooOOO % i1i1i1111I + ooo000 . oOO
    if I1Iiiiii11I > 0 :
     ooo . append ( oOo000o0OO0o )
     OooO0oo . append ( {
 "CardNO" : [
 oOo000o0OO0o
 ] ,
 "BeginDateTime" : IiiI11i1 ,
 "EndDateTime" : IiI1II1 ,
 "Door1TimeProfileID" : Ii1 [ 0 ] ,
 "Door2TimeProfileID" : Ii1 [ 1 ] ,
 "Door3TimeProfileID" : Ii1 [ 2 ] ,
 "Door4TimeProfileID" : Ii1 [ 3 ] ,
 "UserPassword" : O0Oo0000
 } )
     if oo :
      IIi = ( {
 "jsonrpc" : "2.0" ,
 "method" : "UploadAllPrivileges" ,
 "params" : [
 {
 "ControllerSN" : I1Iiiiii11I ,
 "Privilege" : OooO0oo
 }
 ] ,
 "id" : 4004
 } )
     else :
      IIi = ( {
 "jsonrpc" : "2.0" ,
 "method" : "AddEditPrivilege" ,
 "params" : [
 {
 "ControllerSN" : I1Iiiiii11I ,
 "Privilege" : OooO0oo
 }
 ] ,
 "id" : 4001
 } )
     if o0ooO0o < len ( OooO0oo ) :
      o0ooO0o = len ( OooO0oo )
      if 51 - 51: ooOOO + iI1iII1I1I1i % IiI11Ii111 . I11iiIi11i1I % Ooo0Ooo
     o0oOO = threading . Thread ( target = Ii11 ,
 args = ( I1Iiiiii11I , IIi , len ( OooO0oo ) , iii1I11i ) )
     o0oOO . start ( )
     if 75 - 75: Oo
     if 73 - 73: oOo0O00
     if len ( OoO0 ) > len ( ooo ) and not oo :
      if 69 - 69: ooOOO - IIiIIiIi11I1 - i1I
      OooO0oo . clear ( )
      if 78 - 78: I1Ii1I1 . ooo000 + IiI11Ii111 / IiI11Ii111
      for OOOOO in OoO0 :
       if OOOOO . f_CardNO not in ooo :
        OooO0oo . append ( {
 "CardNO" : [
 OOOOO . f_CardNO
 ] ,
 } )
      IIi = ( {
 "jsonrpc" : "2.0" ,
 "method" : "DeletePrivilege" ,
 "params" : [
 {
 "ControllerSN" : I1Iiiiii11I ,
 "Privilege" : OooO0oo
 }
 ] ,
 "id" : 4002
 } )
      iii1I11i . uploadedSN_Delete . append ( I1Iiiiii11I )
      if o0ooO0o < len ( OooO0oo ) :
       o0ooO0o = len ( OooO0oo )
      o0oOO = threading . Thread ( target = oO0oo0OO ,
 args = ( I1Iiiiii11I , IIi , len ( OooO0oo ) , iii1I11i ) )
      o0oOO . start ( )
   else :
    iii1I11i . uploadedSNOK . append ( I1Iiiiii11I )
    if ( oo ) :
     IIi = ( {
 "jsonrpc" : "2.0" ,
 "method" : "PrivilegeClear" ,
 "params" : [
 {
 "ControllerSN" : I1Iiiiii11I
 }
 ] ,
 "id" : 4004
 } )
     iii1I11i . uploadedSN_Delete . append ( I1Iiiiii11I )
     if o0ooO0o < len ( OooO0oo ) :
      o0ooO0o = len ( OooO0oo )
     o0oOO = threading . Thread ( target = oO0oo0OO ,
 args = ( I1Iiiiii11I , IIi , len ( OooO0oo ) , iii1I11i ) )
     o0oOO . start ( )
    if len ( OoO0 ) > 0 and not oo :
     if 48 - 48: i1iiIII111
     OooO0oo . clear ( )
     for OOOOO in OoO0 :
      OooO0oo . append ( {
 "CardNO" : [
 OOOOO . f_CardNO
 ] ,
 } )
     IIi = ( {
 "jsonrpc" : "2.0" ,
 "method" : "DeletePrivilege" ,
 "params" : [
 {
 "ControllerSN" : I1Iiiiii11I ,
 "Privilege" : OooO0oo
 }
 ] ,
 "id" : 4002
 } )
     iii1I11i . uploadedSN_Delete . append ( I1Iiiiii11I )
     if o0ooO0o < len ( OooO0oo ) :
      o0ooO0o = len ( OooO0oo )
     o0oOO = threading . Thread ( target = oO0oo0OO ,
 args = ( I1Iiiiii11I , IIi , len ( OooO0oo ) , iii1I11i ) )
     o0oOO . start ( )
     if 39 - 39: IIiIIiIi11I1 + Oo * i1
     if 18 - 18: iI1iII1I1I1i * ooOOO + Ooo0Ooo
     if 78 - 78: I1I . I1I - IIiIIiIi11I1 - IiIIii11Ii % I11iiIi11i1I . I1Ii1I1
     if 9 - 9: I11iiIi11i1I * OooOoo - I11iiIi11i1I
     if 73 - 73: I1Ii1I1
     if 25 - 25: i1 . Ii
     if 59 - 59: IiIIii11Ii
     if 91 - 91: IiIIii11Ii + iI1iII1I1I1i
     if 65 - 65: Oo * Iii1i * IiIIii11Ii / IIiIIiIi11I1
 OO00OOO = time . time ( ) + vwAppConfigParam . uploadpri_timeout_second + ( o0ooO0o / 1000 ) * 2
 while time . time ( ) < OO00OOO :
  if len ( iii1I11i . recvsnpri ) > 0 :
   iii1I11i . recvsnpri . clear ( )
   if 77 - 77: IIiIIiIi11I1 / oOO % IiIIii11Ii + I1Ii1I1
   ooOoo0 = time . time ( ) + vwAppConfigParam . uploadpri_timeout_second
   if ooOoo0 > OO00OOO :
    OO00OOO = ooOoo0
  if len ( iii1I11i . uploadedSNOK ) + len ( iii1I11i . uploadedSNFailed ) == len ( iii1I11i . uploadedSN ) and len (
 iii1I11i . uploadedSNOK_Delete ) + len (
 iii1I11i . uploadedSNFailed_Delete ) == len ( iii1I11i . uploadedSN_Delete ) :
   break
   if 100 - 100: i1 / I1I
 OooO0O00o0 = db . session . query ( TBController . f_ControllerID , TBController . f_ControllerSN , TBDoor . f_DoorNO ,
 TBDoor . f_DoorID ) . join ( TBDoor ,
 TBDoor . f_ControllerID == TBController . f_ControllerID )
 Oo0oOo0o0o = OooO0O00o0 . all ( )
 if 29 - 29: oOo0O00 % ooOOO * Ooo0Ooo
 OOoOO000O = [ ]
 i1I1111II1 = [ ]
 III = [ ]
 O000Oo = [ ]
 for i1Oo0o0OOOOOO0 in doorDst :
  I1i1IIiI += str ( i1Oo0o0OOOOOO0 ) + ","
  for OOOOO in Oo0oOo0o0o :
   I1Iiiiii11I = OOOOO . f_ControllerSN
   if 5 - 5: i1I * i1iiIII111 / i1 * oOO * IIiIIiIi11I1
   if 86 - 86: oOo0O00 % oOO / I1Ii1I1
   if i1Oo0o0OOOOOO0 == OOOOO . f_DoorID :
    oo0O00o0O = - 1
    try :
     oo0O00o0O = iii1I11i . uploadedSNOK . index ( I1Iiiiii11I )
    except :
     oo0O00o0O = - 1
     if 84 - 84: i1
    if oo0O00o0O >= 0 :
     OOoOO000O . append ( i1Oo0o0OOOOOO0 )
     if 46 - 46: oOo0O00 * Ooo0Ooo
    else :
     try :
      oo0O00o0O = iii1I11i . uploadedSNConnectedOK . index ( I1Iiiiii11I )
     except :
      oo0O00o0O = - 1
     if oo0O00o0O < 0 :
      III . append ( i1Oo0o0OOOOOO0 )
     else :
      O000Oo . append ( i1Oo0o0OOOOOO0 )
      if 43 - 43: i1I + iI1iII1I1I1i + Oo
 return { "updateConOK" : iii1I11i . uploadedSNOK , "updateConFailed" : iii1I11i . uploadedSNFailed ,
 "doorID_OK" : OOoOO000O ,
 "doorID_NotConnected" : III , "doorID_Fail" : O000Oo }
 if 61 - 61: i1I
 if 75 - 75: IIiIIiIi11I1 . I11iiIi11i1I / ooo000 . oOo0O00 % Ooo0Ooo
 if 7 - 7: I1I / i1iiIII111
 if 53 - 53: OooOoo - I1Ii1I1 + IIiIIiIi11I1 . I1Ii1I1 + i1iiIII111
 if 82 - 82: Iii1i
def iII11111iI ( arrinfo , timeoutSec = 3 ) :
 Oo0oO = None
 try :
  iI1IIIIIii1 = vwAppConfigParam . server1001_ip
  II = vwAppConfigParam . server1001_webport
  ii11ii1IIiiI = http . client . HTTPConnection ( host = iI1IIIIIii1 , port = II , timeout = 3 )
  if 65 - 65: I1Ii1I1 + Ii . oOo0O00 + I11iiIi11i1I - IiI11Ii111
  OoOOOooOooo0 = bytes ( json . dumps ( arrinfo , sort_keys = False , indent = 4 ) , encoding = 'utf8' )
  if 17 - 17: Iii1i * i1I
  if 65 - 65: IiIIii11Ii . Ii
  O0o0o0o0oo = { "Content-type" : "application/json" , "Accept" : "application/json" }
  ii11ii1IIiiI . timeout = timeoutSec
  if 89 - 89: Ooo0Ooo
  ii11ii1IIiiI . request ( "POST" , iI1IIIIIii1 , OoOOOooOooo0 , O0o0o0o0oo )
  O0O = ii11ii1IIiiI . getresponse ( )
  if 61 - 61: I1I / Iii1i * Ooo0Ooo + Oo * I11iiIi11i1I * ooOOO
  I11 = O0O . read ( )
  if 80 - 80: oOo0O00
  if 15 - 15: IIiIIiIi11I1
  if 26 - 26: ooOOO / I1I % Ooo0Ooo + I1Ii1I1 + Ii
  ii11ii1IIiiI . close ( )
  try :
   if 71 - 71: IIiIIiIi11I1 / i1 + Iii1i . i1i1i1111I
   if 15 - 15: IIiIIiIi11I1 * i1i1i1111I / i1i1i1111I % Oo * ooOOO
   IIIiii = json . loads ( I11 . decode ( "utf-8" ) )
   if 6 - 6: i1iiIII111 + Oo - Oo
   if IIIiii [ 'result' ] [ 'success' ] :
    Oo0oO = "OK"
   else :
    Oo0oO = IIIiii [ 'result' ] [ 'msg' ]
    if 98 - 98: Iii1i
  except :
   if 18 - 18: I1Ii1I1 * IiIIii11Ii + IiI11Ii111 - i1i1i1111I + i1iiIII111 + I1Ii1I1
   if 15 - 15: iI1iII1I1I1i - ooo000 + IIiIIiIi11I1 * Ooo0Ooo
   if 84 - 84: OooOoo . Ii
   Oo0oO = None
   return Oo0oO
   if 21 - 21: Ooo0Ooo
   if 76 - 76: iI1iII1I1I1i % IiI11Ii111 / IiIIii11Ii - IiI11Ii111
  return Oo0oO
 except Exception as iIiIIiiI1 :
  pass
  print ( iIiIIiiI1 )
  if 41 - 41: I11iiIi11i1I
  if 99 - 99: i1I % i1iiIII111 / I11iiIi11i1I % IiI11Ii111 * Ooo0Ooo . i1
 return None
 if 62 - 62: ooo000 * oOO / IiI11Ii111
 if 7 - 7: I1Ii1I1
def OoOO ( ) :
 print ( "uploadAllPrivilegeByThread" )
 iii1I11i = WGControllerPri2023 ( )
 if 31 - 31: Ii + i1 % oOO
 OooO0O00o0 = TBController . query . filter ( TBController . f_Enabled == 1 ) . order_by ( TBController . f_ControllerSN )
 oooOOO0OOooOO = OooO0O00o0 . all ( )
 for OOOOO in oooOOO0OOooOO :
  I1Iiiiii11I = OOOOO . f_ControllerSN
  I1ii1IIiii = OOOOO . f_ControllerID
  if 83 - 83: i1 - iI1iII1I1I1i . i1I - iI1iII1I1I1i
  if 12 - 12: i1iiIII111 - IIiIIiIi11I1 . Iii1i * Oo
  if 52 - 52: oOO . Iii1i % IiI11Ii111 . IiI11Ii111
  if 82 - 82: oOO % iI1iII1I1I1i / i1iiIII111
  iii1I11i . uploadedSN . append ( I1Iiiiii11I )
  if 47 - 47: i1
  o0oOO = threading . Thread ( target = Oo00O00o0oO , args = ( I1Iiiiii11I , I1ii1IIiii , iii1I11i ) )
  o0oOO . start ( )
 ooooo0oo0 = time . time ( )
 if 59 - 59: IiI11Ii111 % IIiIIiIi11I1 % IiIIii11Ii
 while time . time ( ) < ooooo0oo0 + 10 :
  if len ( iii1I11i . uploadedSNConnectedOK ) + len ( iii1I11i . uploadedSNFailed ) == len ( iii1I11i . uploadedSN ) :
   break
  time . sleep ( 0.1 )
 print ( "uploadedSNConnectedOK" )
 print ( iii1I11i . uploadedSNConnectedOK )
 o0ooO0o = 0
 if len ( iii1I11i . uploadedSNConnectedOK ) > 0 :
  if 92 - 92: Oo . i1 * i1iiIII111 . IiIIii11Ii
  for iIiI11I1iI in range ( len ( iii1I11i . uploadedSNConnectedOK ) ) :
   if 82 - 82: I11iiIi11i1I % Oo + Ii
   if 22 - 22: Ooo0Ooo / ooOOO . I1I % I1I
   if 16 - 16: iI1iII1I1I1i / i1iiIII111 / Ooo0Ooo . Ii
   I1ii1IIiii = iii1I11i . uploadedIdConnectedOK [ iIiI11I1iI ]
   I1Iiiiii11I = iii1I11i . uploadedSNConnectedOK [ iIiI11I1iI ]
   OooO0O00o0 = db . session . query ( TBConsumer . f_CardNO , TDPrivilege . f_DoorNO ,
 TDPrivilege . f_ControlSegID ,
 TBConsumer . f_BeginYMD , TBConsumer . f_EndYMD ,
 TBConsumer . f_PIN ) . join (
 TBConsumer , TDPrivilege . f_ConsumerID == TBConsumer . f_ConsumerID ) . filter (
 TBConsumer . f_CardNO . isnot ( None ) ) . filter ( TDPrivilege . f_ControllerID == I1ii1IIiii ) . order_by (
 TBConsumer . f_CardNO )
   oooOOO0OOooOO = OooO0O00o0 . all ( )
   if 82 - 82: Oo % iI1iII1I1I1i - i1I * OooOoo % Iii1i - I11iiIi11i1I
   i1i11iII1i = "uploadEditPrivilege"
   if 95 - 95: oOO
   OooO0oo = [ ]
   oOo000o0OO0o , IiiI11i1 , IiI1II1 = 0 , None , None
   Ii1 = [ 0 , 0 , 0 , 0 ]
   O0Oo0000 = 0
   if 56 - 56: I11iiIi11i1I - i1I / OooOoo / ooo000 . IiI11Ii111
   if 78 - 78: ooo000 % IiI11Ii111 - i1
   if len ( oooOOO0OOooOO ) > 0 :
    for iiiiI1 in oooOOO0OOooOO :
     if oOo000o0OO0o != iiiiI1 . f_CardNO :
      if oOo000o0OO0o > 0 :
       OooO0oo . append ( {
 "CardNO" : [
 oOo000o0OO0o
 ] ,
 "BeginDateTime" : IiiI11i1 ,
 "EndDateTime" : IiI1II1 ,
 "Door1TimeProfileID" : Ii1 [ 0 ] ,
 "Door2TimeProfileID" : Ii1 [ 1 ] ,
 "Door3TimeProfileID" : Ii1 [ 2 ] ,
 "Door4TimeProfileID" : Ii1 [ 3 ] ,
 "UserPassword" : O0Oo0000
 } )
       if 36 - 36: oOo0O00 + OooOoo - Ooo0Ooo / IiI11Ii111
      oOo000o0OO0o = iiiiI1 . f_CardNO
      O0Oo0000 = iiiiI1 . f_PIN
      if 90 - 90: oOo0O00 % oOO * oOO + I1I * I1I / IiI11Ii111
      if 92 - 92: IiIIii11Ii * OooOoo * I1Ii1I1
      IiiI11i1 = iiiiI1 . f_BeginYMD . strftime ( '%Y-%m-%d %H:%M:%S' )
      IiI1II1 = iiiiI1 . f_EndYMD . strftime ( '%Y-%m-%d %H:%M:%S' )
      if 65 - 65: i1iiIII111 * Oo * oOO + i1I - i1I
     o0oOoOo00 = iiiiI1 . f_DoorNO
     Ii1 [ o0oOoOo00 - 1 ] = iiiiI1 . f_ControlSegID
     if not vwAppConfigParam . extfunc5678_timeprofile :
      if Ii1 [ o0oOoOo00 - 1 ] > 1 :
       Ii1 [ o0oOoOo00 - 1 ] = 1
       if 86 - 86: oOO - Ooo0Ooo + I11iiIi11i1I . Iii1i . OooOoo - Ii
    if I1Iiiiii11I > 0 :
     OooO0oo . append ( {
 "CardNO" : [
 oOo000o0OO0o
 ] ,
 "BeginDateTime" : IiiI11i1 ,
 "EndDateTime" : IiI1II1 ,
 "Door1TimeProfileID" : Ii1 [ 0 ] ,
 "Door2TimeProfileID" : Ii1 [ 1 ] ,
 "Door3TimeProfileID" : Ii1 [ 2 ] ,
 "Door4TimeProfileID" : Ii1 [ 3 ] ,
 "UserPassword" : O0Oo0000
 } )
     IIi = ( {
 "jsonrpc" : "2.0" ,
 "method" : "UploadAllPrivileges" ,
 "params" : [
 {
 "ControllerSN" : I1Iiiiii11I ,
 "Privilege" : OooO0oo
 }
 ] ,
 "id" : 4004
 } )
     if o0ooO0o < len ( OooO0oo ) :
      o0ooO0o = len ( OooO0oo )
     o0oOO = threading . Thread ( target = Ii11 ,
 args = ( I1Iiiiii11I , IIi , len ( OooO0oo ) , iii1I11i ) )
     o0oOO . start ( )
     if 86 - 86: I1I
     if 35 - 35: ooOOO + OooOoo
     if 8 - 8: I1I + Ii % iI1iII1I1I1i + IiI11Ii111 . oOO * i1
     if 96 - 96: ooo000 % I11iiIi11i1I / oOo0O00 * Ii * ooo000 - Ooo0Ooo
     if 88 - 88: Ii % ooOOO . I1I
     if 80 - 80: IiIIii11Ii / oOO % IiI11Ii111 * I1I
 OO00OOO = time . time ( ) + 10 + ( o0ooO0o / 1000 ) * 2
 while time . time ( ) < OO00OOO :
  if len ( iii1I11i . uploadedSNOK ) + len ( iii1I11i . uploadedSNFailed ) == len ( iii1I11i . uploadedSN ) :
   break
  time . sleep ( 0.1 )
 return { "updateConOK" : iii1I11i . uploadedSNOK , "updateConFailed" : iii1I11i . uploadedSNFailed }
 if 100 - 100: oOo0O00 / I1Ii1I1 - i1i1i1111I * I1Ii1I1 / I11iiIi11i1I * Oo
 if 49 - 49: Ooo0Ooo
 if 36 - 36: OooOoo + i1I / Iii1i + iI1iII1I1I1i + OooOoo
def Oo00O00o0oO ( sn , conid , wgcondata ) :
 IIi = ( {
 "jsonrpc" : "2.0" ,
 "method" : "QueryControllerStatus" ,
 "params" : [ { "ControllerSN" : sn } ] ,
 "id" : 1002
 } )
 if iII11111iI ( IIi ) == "OK" :
  wgcondata . uploadedSNConnectedOK . append ( sn )
  wgcondata . uploadedIdConnectedOK . append ( conid )
  wgcondata . recvsnpri . append ( conid )
 else :
  wgcondata . uploadedSNFailed . append ( sn )
  if 6 - 6: IiI11Ii111 + Ii
  if 100 - 100: oOo0O00 % i1I - IiIIii11Ii % i1iiIII111 . i1 % I1Ii1I1
  if 67 - 67: I11iiIi11i1I
def Ii11 ( sn , cmdjson , privlen , wgcondata ) :
 vwAppConfig . wglog ( "uploadSingleController privileges sn={}  privlen={} start" . format ( sn , privlen ) )
 if 21 - 21: oOO % i1i1i1111I - i1 + I1I
 OOo00O0 = 10
 if privlen > 100 :
  OOo00O0 = OOo00O0 + privlen / 100
 if iII11111iI ( cmdjson , OOo00O0 ) == "OK" :
  wgcondata . uploadedSNOK . append ( sn )
  vwAppConfig . wglog ( "uploadSingleController privileges {} end OK" . format ( sn ) )
  wgcondata . recvsnpri . append ( sn )
 else :
  wgcondata . uploadedSNFailed . append ( sn )
  vwAppConfig . wglog ( "uploadSingleController privileges {} end Failed" . format ( sn ) )
  if 97 - 97: Oo . IiIIii11Ii * i1 - IiI11Ii111 * i1 % Ii
  if 88 - 88: Oo - ooOOO - oOO
def oO0oo0OO ( sn , cmdjson , privlen , wgcondata ) :
 vwAppConfig . wglog ( "uploadSingleDelete privileges sn={}  privlen={} start" . format ( sn , privlen ) )
 OOo00O0 = 10
 if privlen > 100 :
  OOo00O0 = OOo00O0 + privlen / 100
 Oo0oO0O0O = iII11111iI ( cmdjson , OOo00O0 )
 if Oo0oO0O0O == "OK" :
  wgcondata . uploadedSNOK_Delete . append ( sn )
  vwAppConfig . wglog ( "uploadSingleController privileges {} end OK" . format ( sn ) )
  wgcondata . recvsnpri . append ( sn )
 else :
  if 93 - 93: I11iiIi11i1I . I11iiIi11i1I + I11iiIi11i1I
  wgcondata . uploadedSNFailed_Delete . append ( sn )
  vwAppConfig . wglog ( "uploadSingleController privileges {} end Failed" . format ( sn ) )
  if 58 - 58: oOo0O00 . I1I * I11iiIi11i1I + i1i1i1111I
  if 13 - 13: oOO % Iii1i
  if 81 - 81: I1I
def iIiii1I1II1i1 ( sn , cmdjson , wgcondata , waittimeSec = 3 ) :
 vwAppConfig . wglog ( "sendCommandByThread {} start" . format ( sn ) )
 if 86 - 86: Ooo0Ooo / I1I . Ooo0Ooo % i1i1i1111I * OooOoo * Iii1i
 if 59 - 59: Ii + i1i1i1111I . I1Ii1I1 . oOO + i1I . i1
 if 34 - 34: iI1iII1I1I1i - ooo000 * i1iiIII111 - Iii1i
 if iII11111iI ( cmdjson , waittimeSec ) == "OK" :
  wgcondata . uploadedSNOK . append ( sn )
  if 50 - 50: oOO . IiI11Ii111 . i1I . i1i1i1111I . I11iiIi11i1I + Oo
  vwAppConfig . wglog ( "sendCommandByThread {} end OK" . format ( sn ) )
 else :
  wgcondata . uploadedSNFailed . append ( sn )
  vwAppConfig . wglog ( "sendCommandByThread {} end Failed" . format ( sn ) )
  if 38 - 38: IiI11Ii111 + oOo0O00 . ooo000 - Iii1i - I1Ii1I1 - oOO
  if 29 - 29: ooo000 * oOO
@ bp . route ( '/console_uploadpri_list' , methods = [ 'GET' , 'POST' ] )
@ login_required
def web_console_uploadpri_list ( ) :
 if 38 - 38: oOo0O00 / IiIIii11Ii * oOO . OooOoo % Ii . Iii1i
 if 74 - 74: oOO - i1i1i1111I % I1I + IiIIii11Ii * I1I
 if 53 - 53: OooOoo % I1Ii1I1 / IiI11Ii111 / I1I + I1Ii1I1 . i1I
 if 7 - 7: oOO - oOo0O00 . i1i1i1111I * Oo + I1I
 if 93 - 93: i1iiIII111 - OooOoo + i1 * oOo0O00 . IiI11Ii111
 OooO0O00o0 = db . session . query ( TBDoor . f_DoorID , TBDoor . f_DoorName , TBDoor . f_DoorNO , TBController . f_ControllerSN ,
 ) . join ( TBController , TBController . f_ControllerID == TBDoor . f_ControllerID ) . order_by (
 TBDoor . f_DoorName )
 o000Oo0oo0 = OooO0O00o0 . all ( )
 if 9 - 9: IIiIIiIi11I1 + iI1iII1I1I1i
 Ooo0OO = {

 "objlistDoor" : o000Oo0oo0 ,
 "deleteUrl" : "/user_del" ,
 "losecardUrl" : "/user_losecard"
 }
 return render_template ( "wgcomm/console-uploadpri.html" , ** Ooo0OO )
 if 43 - 43: oOo0O00 * i1I * i1I / IiIIii11Ii % i1iiIII111
 if 55 - 55: i1iiIII111 . i1
@ bp . route ( '/console_uploadpri_selected' , methods = [ 'POST' ] )
@ login_required
def web_console_uploadpri_selected ( ) :
 Oo0oO0O0O = 'OK'
 i1iI1 = request . form . get ( "selecteddoor" )
 if 29 - 29: Ooo0Ooo * IiIIii11Ii + i1iiIII111 / iI1iII1I1I1i - IiIIii11Ii - oOo0O00
 if len ( i1iI1 ) == 0 :
  return "OK"
 o00o = vwAppConfig . parseInt ( request . form . get ( "selConfigure" ) )
 if 36 - 36: I1I % ooOOO
 if 94 - 94: i1i1i1111I . I11iiIi11i1I . Iii1i * i1I % i1I - I1I
 I1I1iIIi11 = vwAppConfig . parseInt ( request . form . get ( "selPri" ) )
 if 38 - 38: I11iiIi11i1I - I11iiIi11i1I
 if 12 - 12: I11iiIi11i1I + i1 . I1Ii1I1 % I11iiIi11i1I
 if 18 - 18: I1Ii1I1 / i1I % OooOoo * IIiIIiIi11I1
 i1iI1 = i1iI1 . split ( "," )
 i1iI1 = [ int ( x ) for x in i1iI1 ]
 i1iI1 . sort ( )
 oOooO = None
 o0 = None
 if o00o > 0 :
  oOooO = IIIii1Ii ( i1iI1 )
 if I1I1iIIi11 > 0 :
  o0 = i111i ( i1iI1 , [ ] , "uploadallpri" , bUploadAllUser = True )
  if 91 - 91: ooOOO * ooOOO * oOO % I1Ii1I1 % ooo000
  if 84 - 84: i1I + i1i1i1111I * ooOOO % ooo000
 print ( "门数={}" . format ( len ( i1iI1 ) ) )
 if 29 - 29: IiIIii11Ii - IIiIIiIi11I1 + IiI11Ii111 - I11iiIi11i1I . OooOoo
 if 57 - 57: i1i1i1111I / I11iiIi11i1I
 Oo0oO0O0O = { "configure" : oOooO , "pri" : o0 }
 vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 "{}-上传Privilege" . format ( "" ) , Oo0oO0O0O ) )
 return Oo0oO0O0O
 if 83 - 83: OooOoo / I1Ii1I1 / IiIIii11Ii
 if 78 - 78: i1 . i1iiIII111 - Oo * IIiIIiIi11I1 - I1I - i1I
def IIIii1Ii ( doorDst ) :
 print ( "uploadSelectedConfigure" )
 iii1I11i = WGControllerPri2023 ( )
 I1i1IIiI = ""
 for OOOOO in doorDst :
  I1i1IIiI += str ( OOOOO ) + ","
 I1i1IIiI += '0'
 if 21 - 21: Iii1i - Ii / i1I / I1Ii1I1 % I11iiIi11i1I / Ii
 OooO0O00o0 = db . session . query ( TBController . f_ControllerID , TBController . f_ControllerSN ) . join ( TBDoor ,
 TBDoor . f_ControllerID == TBController . f_ControllerID ) . filter (
 TBDoor . f_DoorID . in_ ( doorDst ) )
 oooOOO0OOooOO = OooO0O00o0 . all ( )
 for OOOOO in oooOOO0OOooOO :
  I1Iiiiii11I = OOOOO . f_ControllerSN
  if I1Iiiiii11I not in iii1I11i . uploadedSN :
   I1ii1IIiii = OOOOO . f_ControllerID
   iii1I11i . uploadedSN . append ( I1Iiiiii11I )
   o0oOO = threading . Thread ( target = Oo00O00o0oO , args = ( I1Iiiiii11I , I1ii1IIiii , iii1I11i ) )
   o0oOO . start ( )
 ooooo0oo0 = time . time ( )
 while time . time ( ) < ooooo0oo0 + 10 :
  if len ( iii1I11i . uploadedSNConnectedOK ) + len ( iii1I11i . uploadedSNFailed ) == len ( iii1I11i . uploadedSN ) :
   break
  time . sleep ( 0.1 )
 print ( "uploadedSNConnectedOK" )
 print ( iii1I11i . uploadedSNConnectedOK )
 if 74 - 74: I1Ii1I1 . ooOOO
 if len ( iii1I11i . uploadedSNConnectedOK ) > 0 :
  for iIiI11I1iI in range ( len ( iii1I11i . uploadedSNConnectedOK ) ) :
   I1ii1IIiii = iii1I11i . uploadedIdConnectedOK [ iIiI11I1iI ]
   I1Iiiiii11I = iii1I11i . uploadedSNConnectedOK [ iIiI11I1iI ]
   I11i111IiiI = wgMjControllerConfigure ( )
   if 78 - 78: I1Ii1I1 - Ooo0Ooo / OooOoo % i1I
   if 99 - 99: I11iiIi11i1I % ooOOO
   if 22 - 22: i1iiIII111 * IiI11Ii111 - i1i1i1111I % ooo000 / OooOoo - Oo
   i11Ii1iiI1 = db . session . query ( TBDoor . f_DoorNO , TBDoor . f_DoorControl , TBDoor . f_DoorDelay ) . filter (
 TBDoor . f_ControllerID == I1ii1IIiii ) . order_by ( TBDoor . f_DoorNO ) . all ( )
   if i11Ii1iiI1 :
    for OOOOO in i11Ii1iiI1 :
     iI1 = OOOOO . f_DoorNO
     I11i111IiiI . DoorControlSet ( iI1 , OOOOO . f_DoorControl )
     I11i111IiiI . DoorDelaySet ( iI1 , OOOOO . f_DoorDelay )
     if 17 - 17: Iii1i % Ooo0Ooo * Ooo0Ooo % Ii + I11iiIi11i1I
   if vwAppConfigParam . extfunc5678_forceopenWarn > 0 :
    if 55 - 55: ooo000 - IiIIii11Ii
    if 76 - 76: i1I * Ooo0Ooo . ooOOO / i1 - oOo0O00 . IiI11Ii111
    if 70 - 70: I1I + Iii1i . I11iiIi11i1I % Oo
    if 67 - 67: ooo000
    I11i111IiiI . SetByteValue ( 0x2D - 0x10 , 1 )
    I11i111IiiI . SetByteValue ( 0x2E - 0x10 , 1 )
    I11i111IiiI . SetByteValue ( 0x30 - 0x10 , 0x2C )
    I11i111IiiI . SetByteValue ( 0xDC - 0x10 , 0x01 )
    for iIiI11I1iI in range ( 4 ) :
     IIiiI11I = 0x98 - 0x10 + 6 * iIiI11I1iI
     I11i111IiiI . SetByteValue ( IIiiI11I , iIiI11I1iI )
     I11i111IiiI . SetByteValue ( IIiiI11I + 1 , 3 )
     I11i111IiiI . SetByteValue ( IIiiI11I + 2 , 4 )
     I11i111IiiI . SetByteValue ( IIiiI11I + 3 , 0 )
     I11i111IiiI . SetByteValue ( IIiiI11I + 4 , 0 )
     I11i111IiiI . SetByteValue ( IIiiI11I + 5 , 0 )
     if 34 - 34: i1I - IiI11Ii111 + ooo000 + Ooo0Ooo / oOO
   if vwAppConfigParam . extfunc5678_timeprofile :
    o00OOO0 = TBControlseg . query . order_by ( TBControlseg . f_ControlSegID ) . all ( )
   else :
    o00OOO0 = None
    if 45 - 45: OooOoo - Oo * i1 * I1Ii1I1 - I1I . I11iiIi11i1I
    if 52 - 52: IiI11Ii111 % Ii * I1Ii1I1
   o0oOO = threading . Thread ( target = ooO ,
 args = ( I1Iiiiii11I , I11i111IiiI , iii1I11i , o00OOO0 ) )
   o0oOO . start ( )
   if 77 - 77: i1i1i1111I . i1 + i1i1i1111I + IiI11Ii111
   if 5 - 5: ooo000 - I11iiIi11i1I % IiI11Ii111 + I1Ii1I1 . IIiIIiIi11I1 * iI1iII1I1I1i
   if 2 - 2: I11iiIi11i1I * oOo0O00
 OO00OOO = time . time ( ) + vwAppConfigParam . uploadpri_timeout_second + ( 0 / 1000 ) * 2
 while time . time ( ) < OO00OOO :
  if len ( iii1I11i . recvsnpri ) > 0 :
   iii1I11i . recvsnpri . clear ( )
   if 25 - 25: IiI11Ii111
   ooOoo0 = time . time ( ) + vwAppConfigParam . uploadpri_timeout_second
   if ooOoo0 > OO00OOO :
    OO00OOO = ooOoo0
    if 66 - 66: i1 * I1Ii1I1 % Ii * i1 + Iii1i
  if len ( iii1I11i . uploadedSNOK ) + len ( iii1I11i . uploadedSNFailed ) == len ( iii1I11i . uploadedSN ) and len (
 iii1I11i . uploadedSNOK_Delete ) + len (
 iii1I11i . uploadedSNFailed_Delete ) == len ( iii1I11i . uploadedSN_Delete ) :
   break
   if 21 - 21: ooOOO
 OooO0O00o0 = db . session . query ( TBController . f_ControllerID , TBController . f_ControllerSN , TBDoor . f_DoorNO ,
 TBDoor . f_DoorID ) . join ( TBDoor ,
 TBDoor . f_ControllerID == TBController . f_ControllerID )
 Oo0oOo0o0o = OooO0O00o0 . all ( )
 if 100 - 100: ooo000 + i1I - I11iiIi11i1I / Iii1i
 OOoOO000O = [ ]
 i1I1111II1 = [ ]
 III = [ ]
 O000Oo = [ ]
 for i1Oo0o0OOOOOO0 in doorDst :
  I1i1IIiI += str ( i1Oo0o0OOOOOO0 ) + ","
  for OOOOO in Oo0oOo0o0o :
   I1Iiiiii11I = OOOOO . f_ControllerSN
   if 95 - 95: i1i1i1111I . oOo0O00 % oOO * IiIIii11Ii % ooOOO + i1
   if 78 - 78: ooo000 - i1I
   if i1Oo0o0OOOOOO0 == OOOOO . f_DoorID :
    oo0O00o0O = - 1
    try :
     oo0O00o0O = iii1I11i . uploadedSNOK . index ( I1Iiiiii11I )
    except :
     oo0O00o0O = - 1
     if 1 - 1: Ooo0Ooo / Oo % oOO
    if oo0O00o0O >= 0 :
     OOoOO000O . append ( i1Oo0o0OOOOOO0 )
     if 10 - 10: i1iiIII111 + I11iiIi11i1I . oOO + ooOOO % iI1iII1I1I1i
    else :
     try :
      oo0O00o0O = iii1I11i . uploadedSNConnectedOK . index ( I1Iiiiii11I )
     except :
      oo0O00o0O = - 1
     if oo0O00o0O < 0 :
      III . append ( i1Oo0o0OOOOOO0 )
     else :
      O000Oo . append ( i1Oo0o0OOOOOO0 )
      if 49 - 49: i1 - iI1iII1I1I1i + iI1iII1I1I1i * Iii1i % IIiIIiIi11I1
 return { "updateConOK" : iii1I11i . uploadedSNOK , "updateConFailed" : iii1I11i . uploadedSNFailed ,
 "doorID_OK" : OOoOO000O ,
 "doorID_NotConnected" : III , "doorID_Fail" : O000Oo }
 if 15 - 15: ooo000 . i1 * i1
 if 41 - 41: I11iiIi11i1I + Iii1i % ooOOO * i1
def ooO ( sn , controlConfigure , wgcondata , timeprofileinfo ) :
 vwAppConfig . wglog ( "uploadSingleConfigure sn={}   start" . format ( sn ) )
 if 37 - 37: ooo000
 OOo00O0 = 10
 if 87 - 87: i1i1i1111I + I1Ii1I1 % i1iiIII111 - I1I + ooOOO % I1Ii1I1
 if 96 - 96: IIiIIiIi11I1 / I1I * i1 / I1I + I1I / i1
 if 80 - 80: Oo / i1i1i1111I . IIiIIiIi11I1
 if 79 - 79: oOO
 if 6 - 6: IiI11Ii111 + IIiIIiIi11I1 + ooOOO % IIiIIiIi11I1
 if 24 - 24: ooo000 + i1I / Ii / Ooo0Ooo % IIiIIiIi11I1
 if 70 - 70: I11iiIi11i1I
 OoOo00OO0oo0 = [ 0 ] * 1024
 OoOo00OO0oo0 [ 0 ] = 0x37
 OoOo00OO0oo0 [ 1 ] = 0xF4
 WGTools . longToByte ( sn , OoOo00OO0oo0 , 4 , 4 )
 IiII1Ii1IiI = int ( time . time ( ) * 1000 )
 WGTools . longToByte ( IiII1Ii1IiI , OoOo00OO0oo0 , 40 , 4 )
 OoOo00OO0oo0 [ 64 + 4 ] = 0x55
 OoOo00OO0oo0 [ 65 + 4 ] = 0xaa
 OoOo00OO0oo0 [ 66 + 4 ] = 0xaa
 OoOo00OO0oo0 [ 67 + 4 ] = 0x55
 if 61 - 61: IiIIii11Ii + IIiIIiIi11I1 / I1I - IiIIii11Ii - IiIIii11Ii
 IIi = {
 "jsonrpc" : "2.0" ,
 "method" : "Primit64ByteCommand" ,
 "params" : [ { 'ControllerSN' : sn ,
 'CommandPacket' : WGTools . getHexString ( OoOo00OO0oo0 )
 } ] ,
 "id" : "1005"
 }
 if 52 - 52: I1Ii1I1 - OooOoo % i1I
 Oo0oO0O0O = iIi1IIii1iIii ( IIi )
 if not vwAppConfig . successIsTrue ( Oo0oO0O0O ) :
  wgcondata . uploadedSNFailed . append ( sn )
  vwAppConfig . wglog ( "uploadSingleConfigure {} end Failed1" . format ( sn ) )
  return
 wgcondata . recvsnpri . append ( sn )
 if 54 - 54: I11iiIi11i1I / i1iiIII111 % oOo0O00 - ooOOO
 if 72 - 72: ooo000 . I1Ii1I1 . I1I . IIiIIiIi11I1 + Oo
 OOO00O = Oo0oO0O0O [ "ReturnPacket" ]
 ooO00o00 = bytearray ( binascii . unhexlify ( OOO00O . replace ( " " , "" ) ) )
 II11I1I = 136
 III1ii1II11 = False
 for iIiI11I1iI in range ( 512 ) :
  if ooO00o00 [ iIiI11I1iI + II11I1I ] != controlConfigure . paramData [ iIiI11I1iI ] :
   if ( controlConfigure . needUpdate [ iIiI11I1iI // 8 ] & ( 1 << ( iIiI11I1iI % 8 ) ) ) > 0 :
    III1ii1II11 = True
    break
 if III1ii1II11 :
  OoOo00OO0oo0 = [ 0 ] * 1024
  OoOo00OO0oo0 [ 0 ] = 0x37
  OoOo00OO0oo0 [ 1 ] = 0xF2
  WGTools . longToByte ( sn , OoOo00OO0oo0 , 4 , 4 )
  IiII1Ii1IiI = int ( time . time ( ) * 1000 )
  WGTools . longToByte ( IiII1Ii1IiI , OoOo00OO0oo0 , 40 , 4 )
  OoOo00OO0oo0 [ 64 + 4 ] = 0x55
  OoOo00OO0oo0 [ 65 + 4 ] = 0xaa
  OoOo00OO0oo0 [ 66 + 4 ] = 0xaa
  OoOo00OO0oo0 [ 67 + 4 ] = 0x55
  if 74 - 74: i1i1i1111I . i1iiIII111 / i1iiIII111 / i1iiIII111
  if 84 - 84: ooOOO * ooo000 % ooOOO
  OoOo00OO0oo0 [ 72 : ( 72 + 64 ) ] = controlConfigure . needUpdate [ 0 : 64 ]
  OoOo00OO0oo0 [ 136 : ( 136 + 512 ) ] = controlConfigure . paramData [ 0 : 512 ]
  IIi = {
 "jsonrpc" : "2.0" ,
 "method" : "Primit64ByteCommand" ,
 "params" : [ { 'ControllerSN' : sn ,
 'CommandPacket' : WGTools . getHexString ( OoOo00OO0oo0 )
 } ] ,
 "id" : "1005"
 }
  Oo0oO0O0O = iIi1IIii1iIii ( IIi )
  if 57 - 57: i1I * iI1iII1I1I1i % Ooo0Ooo
 if not vwAppConfig . successIsTrue ( Oo0oO0O0O ) :
  wgcondata . uploadedSNFailed . append ( sn )
  vwAppConfig . wglog ( "uploadSingleConfigure {} end Failed2" . format ( sn ) )
  return
 wgcondata . recvsnpri . append ( sn )
 if 22 - 22: OooOoo . i1
 if timeprofileinfo :
  ooOoo = [ ]
  for OOOOO in timeprofileinfo :
   ooOoo . append ( {
 "TimeProfileID" : OOOOO . f_ControlSegID ,
 "BeginDate" : OOOOO . f_BeginYMD . strftime ( '%Y-%m-%d' ) ,
 "EndDate" : OOOOO . f_EndYMD . strftime ( '%Y-%m-%d' ) ,
 "Mon" : OOOOO . f_Monday ,
 "Tue" : OOOOO . f_Tuesday ,
 "Wed" : OOOOO . f_Wednesday ,
 "Thu" : OOOOO . f_Thursday ,
 "Fri" : OOOOO . f_Friday ,
 "Sat" : OOOOO . f_Saturday ,
 "Sun" : OOOOO . f_Sunday ,
 "TimeZone1BeginTime" : OOOOO . f_BeginHMS1 . strftime ( '%H:%M' ) ,
 "TimeZone1EndTime" : OOOOO . f_EndHMS1 . strftime ( '%H:%M' ) ,
 "TimeZone2BeginTime" : OOOOO . f_BeginHMS2 . strftime ( '%H:%M' ) ,
 "TimeZone2EndTime" : OOOOO . f_EndHMS2 . strftime ( '%H:%M' ) ,
 "TimeZone3BeginTime" : OOOOO . f_BeginHMS3 . strftime ( '%H:%M' ) ,
 "TimeZone3EndTime" : OOOOO . f_EndHMS3 . strftime ( '%H:%M' ) ,
 "NextLinkedTimeProfileID" : OOOOO . f_ControlSegIDLinked ,
 "HolidayControl" : OOOOO . f_ControlByHoliday
 } )
  IIi = {
 "jsonrpc" : "2.0" ,
 "method" : "UploadAllTimeProfiles" ,
 "params" : [ { 'ControllerSN' : sn ,
 'TimeProfile' : ooOoo
 } ] ,
 "id" : "4004"
 }
  Oo0oO0O0O = iIi1IIii1iIii ( IIi )
  if not vwAppConfig . successIsTrue ( Oo0oO0O0O ) :
   wgcondata . uploadedSNFailed . append ( sn )
   vwAppConfig . wglog ( "uploadSingleConfigure {} end Failed3" . format ( sn ) )
   return
   if 9 - 9: Ii % ooo000 . i1i1i1111I % Oo
   if 34 - 34: i1i1i1111I / ooo000 * i1 + oOo0O00 / iI1iII1I1I1i
 wgcondata . uploadedSNOK . append ( sn )
 vwAppConfig . wglog ( "uploadSingleConfigure {} end OK" . format ( sn ) )
 wgcondata . recvsnpri . append ( sn )
 if 81 - 81: I11iiIi11i1I / I1Ii1I1
 if 4 - 4: IiIIii11Ii
def iIi1IIii1iIii ( arrinfo , timeoutSec = 3 ) :
 Oo0oO = None
 try :
  iI1IIIIIii1 = vwAppConfigParam . server1001_ip
  II = vwAppConfigParam . server1001_webport
  ii11ii1IIiiI = http . client . HTTPConnection ( host = iI1IIIIIii1 , port = II , timeout = 3 )
  OoOOOooOooo0 = bytes ( json . dumps ( arrinfo , sort_keys = False , indent = 4 ) , encoding = 'utf8' )
  O0o0o0o0oo = { "Content-type" : "application/json" , "Accept" : "application/json" }
  ii11ii1IIiiI . timeout = timeoutSec
  ii11ii1IIiiI . request ( "POST" , iI1IIIIIii1 , OoOOOooOooo0 , O0o0o0o0oo )
  O0O = ii11ii1IIiiI . getresponse ( )
  I11 = O0O . read ( )
  ii11ii1IIiiI . close ( )
  try :
   IIIiii = json . loads ( I11 . decode ( "utf-8" ) )
   Oo0oO = IIIiii [ 'result' ]
  except :
   Oo0oO = None
   return Oo0oO
  return Oo0oO
 except Exception as iIiIIiiI1 :
  pass
  print ( iIiIIiiI1 )
 return None
 if 42 - 42: oOO - oOO + OooOoo - oOO
 if 23 - 23: iI1iII1I1I1i % i1I * I11iiIi11i1I - oOO * oOo0O00
@ bp . route ( '/pri_getUserPrivilege' , methods = [ 'POST' ] )
@ login_required
def OooOOOOOoO ( ) :
 oOo000o0OO0o = 0
 iiIII1i1II = 0
 I1i1iii1ii = ''
 if request . form . get ( 'conID' ) :
  I1ii1IIiii = request . form . get ( 'conID' )
  iiiiI1 = TBConsumer . query . get ( I1ii1IIiii )
  if iiiiI1 :
   iiIII1i1II = I1ii1IIiii
   if 39 - 39: Ooo0Ooo
   I1i1iii1ii = iiiiI1 . f_ConsumerName
   oOo000o0OO0o = iiiiI1 . f_CardNO
   if 38 - 38: Iii1i / IiIIii11Ii % Ooo0Ooo / Ooo0Ooo % ooo000
 iii1I11i = WGControllerPri2023 ( )
 if 32 - 32: ooo000 * ooo000
 OooO0O00o0 = db . session . query ( TBController . f_ControllerSN , TBController . f_ControllerID ) . filter (
 TBController . f_Enabled >= 1 ) . order_by (
 TBController . f_ControllerSN )
 oooOOO0OOooOO = OooO0O00o0 . all ( )
 if oooOOO0OOooOO is None :
  return { "updateConOK" : [ ] , "updateConFailed" : [ ] }
 i1i11iII1i = "pri_getUserPrivilege"
 for iiiiI1 in oooOOO0OOooOO :
  I1Iiiiii11I = iiiiI1 [ 0 ]
  I1ii1IIiii = iiiiI1 [ 1 ]
  iii1I11i . uploadedSN . append ( I1Iiiiii11I )
  o0oOO = threading . Thread ( target = II1 , args = ( I1Iiiiii11I , I1ii1IIiii , iii1I11i , oOo000o0OO0o ) )
  o0oOO . start ( )
  if 31 - 31: ooOOO % oOO + Ooo0Ooo + i1i1i1111I / I1Ii1I1
  if 18 - 18: iI1iII1I1I1i . iI1iII1I1I1i % ooOOO
 OO00OOO = time . time ( ) + 1
 if 90 - 90: I1I - Iii1i + Ii / Iii1i % I1Ii1I1
 Ii1I1i = " SELECT a.f_DoorID, a.f_DoorName ,t_d_Privilege.f_ControlSegID,  b.f_ZoneID, a.f_ControllerID, a.f_DoorNO,b.f_ControllerSN, '' as f_infactSegID "
 Ii1I1i += " FROM t_b_Door a, t_b_Controller b, t_d_Privilege WHERE a.f_DoorEnabled > 0 and b.f_Enabled >0 and a.f_ControllerID=b.f_ControllerID "
 Ii1I1i += " AND ( b.f_ControllerSN < 160000000 OR b.f_ControllerSN > 180000000 ) "
 Ii1I1i += " and t_d_Privilege.f_doorID = a.f_DoorID and t_d_Privilege.f_ConsumerID=  {}" . format ( iiIII1i1II )
 Ii1I1i += " ORDER BY  a.f_DoorName "
 OooO0O00o0 = db . session . execute ( text ( Ii1I1i ) )
 iiIi = OooO0O00o0 . fetchall ( )
 if 44 - 44: IIiIIiIi11I1 + iI1iII1I1I1i + Ii * i1iiIII111
 if 11 - 11: ooOOO . ooo000
 if 10 - 10: I1Ii1I1 - ooOOO / Iii1i - i1 . ooo000
 if 99 - 99: Ii / iI1iII1I1I1i / Oo * I11iiIi11i1I
 if 86 - 86: ooo000 - oOo0O00
 if 42 - 42: Ii * oOO
 if 67 - 67: ooOOO
 if 62 - 62: I1I + Ii + I1I * i1 . Ooo0Ooo * i1iiIII111
 if 2 - 2: i1I + Oo
 if 51 - 51: Ii . i1I
 if 89 - 89: IiI11Ii111 * IiIIii11Ii / i1 . I1Ii1I1
 if 64 - 64: IiI11Ii111
 if 44 - 44: Ii . OooOoo + oOO * OooOoo . i1 - i1iiIII111
 OooO0O00o0 = db . session . query ( TBControlseg . f_ControlSegID , TBControlseg . f_ControlSegName ) . order_by (
 TBControlseg . f_ControlSegID )
 IIiI1iI = OooO0O00o0 . all ( )
 if 72 - 72: iI1iII1I1I1i + I1I * ooo000 . OooOoo + Ii + IIiIIiIi11I1
 while time . time ( ) < OO00OOO :
  if len ( iii1I11i . uploadedSNOK ) + len ( iii1I11i . uploadedSNFailed ) == len ( iii1I11i . uploadedSN ) :
   break
  time . sleep ( 0.1 )
  if 91 - 91: oOo0O00 % IIiIIiIi11I1 % i1I / I1Ii1I1
 oo0oOo = [ ]
 OooO0O00o0 = db . session . query ( TBDoor . f_DoorID , TBDoor . f_DoorName , TBDoor . f_DoorNO , TBController . f_ControllerSN ,
 ) . join ( TBController , TBController . f_ControllerID == TBDoor . f_ControllerID ) . order_by (
 TBDoor . f_DoorName )
 o000Oo0oo0 = OooO0O00o0 . all ( )
 if 70 - 70: iI1iII1I1I1i + IiI11Ii111 + oOO
 if 21 - 21: I11iiIi11i1I
 if 20 - 20: ooOOO + IiIIii11Ii % Iii1i - I11iiIi11i1I
 if 49 - 49: Iii1i / IiIIii11Ii % i1 % i1i1i1111I + oOO * ooo000
 Ii1III1Iii = True
 for OOOOO in o000Oo0oo0 :
  iiii = '不Mon致'
  Ooo000oo0O00o = 0
  Iii11 = ''
  O000OoOo00 = OOOOO . f_DoorID
  i1IiI = OOOOO . f_DoorName
  I1II1i1I1i = 0
  Ii1ii1Iii11i11i1 = '未连接'
  for o0O0O00Oooo0 in iiIi :
   if o0O0O00Oooo0 . f_DoorID == OOOOO . f_DoorID :
    Ooo000oo0O00o = o0O0O00Oooo0 . f_ControlSegID
    break
  if Ooo000oo0O00o == 1 :
   Iii11 = "Time Profile#{}-{}" . format ( '1' , 'Free Time' )
  elif Ooo000oo0O00o > 0 :
   for Oo00OOO0OOO0 in IIiI1iI :
    if Oo00OOO0OOO0 . f_ControlSegID == Ooo000oo0O00o :
     Iii11 = "Time Profile#{}-{}" . format ( vwAppConfig . getStrNoneToSpace ( Ooo000oo0O00o ) ,
 vwAppConfig . getStrNoneToSpace ( Oo00OOO0OOO0 . f_ControlSegName ) )
     break
     if 56 - 56: IiI11Ii111 + i1I / I1I % oOO - ooOOO * IiIIii11Ii
  if OOOOO . f_ControllerSN in iii1I11i . uploadedSNConnectedOK :
   try :
    oo0O00o0O = iii1I11i . uploadedSNConnectedOK . index ( OOOOO . f_ControllerSN )
    Oo0oO0o0 = iii1I11i . uploadedSNReply [ oo0O00o0O ]
    if 18 - 18: oOo0O00 . I1I / i1iiIII111
    I1111iiiII = Oo0oO0o0
    iI1iiI = I1111iiiII [ "Privilege" ] [ 0 ] [ '{}#Door控制TimeProfile' . format ( OOOOO . f_DoorNO ) ]
    I1II1i1I1i = iI1iiI
    if iI1iiI == 1 :
     Ii1ii1Iii11i11i1 = "Time Profile#{}-{}" . format ( '1' , 'Free Time' )
    elif iI1iiI > 0 :
     for Oo00OOO0OOO0 in IIiI1iI :
      if Oo00OOO0OOO0 . f_ControlSegID == iI1iiI :
       Ii1ii1Iii11i11i1 = "Time Profile#{}-{}" . format ( vwAppConfig . getStrNoneToSpace ( iI1iiI ) ,
 vwAppConfig . getStrNoneToSpace ( Oo00OOO0OOO0 . f_ControlSegName ) )
       break
    elif iI1iiI == 0 :
     Ii1ii1Iii11i11i1 = ''
   except Exception as iIiIIiiI1 :
    print ( iIiIIiiI1 )
  if Ii1ii1Iii11i11i1 == '未连接' :
   iiii = ''
   Ii1III1Iii = False
  elif Ooo000oo0O00o == I1II1i1I1i :
   iiii = 'Mon致'
  else :
   Ii1III1Iii = False
   if 39 - 39: i1I
  ii1iI1 = { 'f_DoorID' : O000OoOo00 , 'f_DoorName' : i1IiI , 'f_ControlSegID' : Iii11 , 'f_infactSegID' : Ii1ii1Iii11i11i1 , 'f_compare' : iiii }
  oo0oOo . append ( ii1iI1 )
 oo0OOoO000o00 = ''
 if Ii1III1Iii :
  oo0OOoO000o00 = '[Privilege已同步]'
 Ooo0OO = {

 "objlistDoor" : oo0oOo ,
 "deleteUrl" : "/user_del" ,
 "losecardUrl" : "/user_losecard" ,
 "username" : I1i1iii1ii ,
 'cardNO' : oOo000o0OO0o ,
 'syncinfo' : oo0OOoO000o00

 }
 vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 "Name: {},CardNO: {}" . format ( I1i1iii1ii , oOo000o0OO0o ) , "Privilege: {}..{}" . format ( oo0OOoO000o00 , oo0oOo ) ) )
 if 39 - 39: i1I
 return render_template ( "wgcomm/user-getpri.html" , ** Ooo0OO )
 if 49 - 49: Ii
 if 99 - 99: Ooo0Ooo + Oo - i1
 if 96 - 96: Iii1i % ooo000 * oOo0O00 . Ii % oOO + i1I
def II1 ( sn , conid , wgcondata , cardno ) :
 OOo00O0 = 1000
 I1iii11II1 = 0
 IIi = ( {
 "jsonrpc" : "2.0" ,
 "method" : "QueryPrivilege" ,
 "params" : [ { "ControllerSN" : sn ,
 "CardNO" : [
 cardno
 ] } ] ,
 "id" : 4006
 } )
 Oo0oO0o0 = iIi1IIii1iIii ( IIi , OOo00O0 )
 if 74 - 74: i1 . oOo0O00 - OooOoo - i1iiIII111 / i1i1i1111I
 if len ( Oo0oO0o0 ) > 0 :
  wgcondata . uploadedSNConnectedOK . append ( sn )
  wgcondata . uploadedIdConnectedOK . append ( conid )
  wgcondata . recvsnpri . append ( conid )
  wgcondata . uploadedSNReply . append ( Oo0oO0o0 )
 else :
  wgcondata . uploadedSNFailed . append ( sn )
  if 61 - 61: Ii * ooo000 % i1i1i1111I + I11iiIi11i1I - Ooo0Ooo
def i1iII11i1 ( ) :
 OooO0O00o0 = TBConsumer . query . order_by ( TBConsumer . f_ConsumerNO )
 oooOOO0OOooOO = OooO0O00o0 . all ( )
 iII = 0
 if oooOOO0OOooOO :
  for OOOOO in oooOOO0OOooOO :
   if OOOOO . f_ConsumerNO . isdigit ( ) :
    if iII < int ( OOOOO . f_ConsumerNO ) :
     iII = int ( OOOOO . f_ConsumerNO )
 if iII == 0 :
  iII = 10000
 return iII
 if 42 - 42: i1i1i1111I % Ooo0Ooo . IiIIii11Ii - I1I + IiIIii11Ii + IiI11Ii111
 if 84 - 84: oOo0O00
@ bp . route ( '/pri_allowselected_with_adduser_alldoor' , methods = [ 'POST' ] )
@ login_required
def II1iIiii1Ii ( ) :
 if 97 - 97: Oo . Ii * IiI11Ii111 / oOo0O00 / i1iiIII111 . Oo
 if 40 - 40: Iii1i - I1I + oOO * I1I
 if 27 - 27: ooOOO % IIiIIiIi11I1 % OooOoo % Iii1i * ooo000
 if 75 - 75: Ii % I1Ii1I1 + oOo0O00 . IiI11Ii111 / Ii + iI1iII1I1I1i
 if 84 - 84: i1i1i1111I
 ii1ii = request . form . get ( "selecteduser" )
 if 50 - 50: IiIIii11Ii + Iii1i . ooo000 + ooo000 / Oo % i1iiIII111
 OooO0Oo = request . form . get ( "timeprofileid" )
 oo0O = request . form . get ( "onlyadduser" )
 i1III = vwAppConfig . parseInt ( request . form . get ( "selectedSN" ) )
 if 51 - 51: Iii1i / IiIIii11Ii + oOo0O00 + I11iiIi11i1I / Ii + ooOOO
 if 50 - 50: oOO
 if len ( ii1ii ) == 0 :
  return "OK"
  if 36 - 36: i1iiIII111 / ooo000
 if i1III > 0 :
  iI11111iIi1iI = str ( i1III )
  Oo0oO0O0O = "0"
  if iI11111iIi1iI [ 0 : 2 ] == "0," :
   iI11111iIi1iI = iI11111iIi1iI [ 2 : ]
   if 40 - 40: iI1iII1I1I1i + OooOoo % OooOoo / oOO % I1I
  if iI11111iIi1iI == '' :
   return Oo0oO0O0O
  I11iIi11iIi11 = iI11111iIi1iI . split ( ',' )
  ii1iIII = AddControllerForm ( )
  ii1iIII . f_ControllerNO . data = 0
  ii1iIII . producttype . data = 0
  iiiiI1 = TBController . query . order_by ( TBController . f_ControllerNO . desc ( ) ) . first ( )
  O00Ooooooo00O = 0
  if 78 - 78: i1 % i1 % Iii1i / i1i1i1111I + IIiIIiIi11I1
  if iiiiI1 :
   ii1iIII . f_ControllerNO . data = iiiiI1 . f_ControllerNO
  for I1Iiiiii11I in I11iIi11iIi11 :
   I1IiIIIiiiiiI = vwAppConfig . parseInt ( I1Iiiiii11I )
   Ii11iiii = TBController . query . filter_by ( f_ControllerSN = I1IiIIIiiiiiI ) . first ( )
   if Ii11iiii :
    continue
   ii1iIII . f_ControllerNO . data = ii1iIII . f_ControllerNO . data + 1
   OOOoOOo00O0OO = ii1iIII . f_ControllerNO . data
   if 79 - 79: IiI11Ii111 % I11iiIi11i1I % Ii * Oo % iI1iII1I1I1i - Ii
   Ii1I11iiIIIII = ii1iIII . f_ControllerNO . data
   oO0o00oO = "{0:0>3d}" . format ( Ii1I11iiIIIII )
   ii1iIII . f_DoorName1 . data = "m{}-Door1#" . format ( oO0o00oO )
   ii1iIII . f_DoorName2 . data = "m{}-Door2#" . format ( oO0o00oO )
   ii1iIII . f_DoorName3 . data = "m{}-Door3#" . format ( oO0o00oO )
   ii1iIII . f_DoorName4 . data = "m{}-Door4#" . format ( oO0o00oO )
   o0oo000oOOOOo = vwAppConfig . getProductType ( I1IiIIIiiiiiI )
   if 23 - 23: I1I % i1i1i1111I - i1iiIII111 + I1Ii1I1
   if 92 - 92: i1i1i1111I . iI1iII1I1I1i . IiIIii11Ii * I11iiIi11i1I . ooo000 * I11iiIi11i1I
   if 79 - 79: oOO - ooo000
   i11iiii = [ ii1iIII . f_DoorName1 . data ]
   if 99 - 99: Ooo0Ooo . oOo0O00 + iI1iII1I1I1i * I1Ii1I1 + OooOoo . I1I
   if o0oo000oOOOOo > 1 :
    i11iiii . append ( ii1iIII . f_DoorName2 . data )
   if o0oo000oOOOOo > 2 :
    i11iiii . append ( ii1iIII . f_DoorName3 . data )
    i11iiii . append ( ii1iIII . f_DoorName4 . data )
    if 1 - 1: Iii1i + IIiIIiIi11I1 - oOO - IiI11Ii111 . IIiIIiIi11I1
   i1IIIIi11ii = TBController ( f_ControllerNO = OOOoOOo00O0OO , f_ControllerSN = I1IiIIIiiiiiI ,
 f_Enabled = ii1iIII . f_Enabled . data ,
 f_DoorsNames = ii1iIII . f_DoorName1 . data )
   if 71 - 71: oOO % Ii / I1Ii1I1
   if o0oo000oOOOOo == 2 :
    i1IIIIi11ii = TBController ( f_ControllerNO = OOOoOOo00O0OO , f_ControllerSN = I1IiIIIiiiiiI ,
 f_Enabled = ii1iIII . f_Enabled . data ,
 f_DoorsNames = '{},{}' . format ( ii1iIII . f_DoorName1 . data , ii1iIII . f_DoorName2 . data ) )
   if o0oo000oOOOOo == 4 :
    i1IIIIi11ii = TBController ( f_ControllerNO = OOOoOOo00O0OO , f_ControllerSN = I1IiIIIiiiiiI ,
 f_Enabled = ii1iIII . f_Enabled . data ,
 f_DoorsNames = '{},{},{},{}' . format ( ii1iIII . f_DoorName1 . data ,
 ii1iIII . f_DoorName2 . data ,
 ii1iIII . f_DoorName3 . data ,
 ii1iIII . f_DoorName4 . data ) )
   try :
    db . session . add ( i1IIIIi11ii )
    iIiii111IIii = TBController . query . filter_by ( f_ControllerNO = OOOoOOo00O0OO ) . first ( )
    if iIiii111IIii :
     Ii1I = iIiii111IIii . f_ControllerID
     I1IiiIIIIiI1i = 1
     Oo0O = TBDoor ( f_ControllerID = Ii1I , f_DoorNO = I1IiiIIIIiI1i , f_DoorName = ii1iIII . f_DoorName1 . data ,
 f_DoorControl = ii1iIII . f_DoorControl1 . data , f_DoorDelay = ii1iIII . f_DoorDelay1 . data ,
 f_DoorEnabled = ii1iIII . f_DoorEnabled1 . data )
     db . session . add ( Oo0O )
     if o0oo000oOOOOo > 1 :
      I1IiiIIIIiI1i = 2
      Oo0O = TBDoor ( f_ControllerID = Ii1I , f_DoorNO = I1IiiIIIIiI1i ,
 f_DoorName = ii1iIII . f_DoorName2 . data ,
 f_DoorControl = ii1iIII . f_DoorControl2 . data , f_DoorDelay = ii1iIII . f_DoorDelay2 . data ,
 f_DoorEnabled = ii1iIII . f_DoorEnabled2 . data )
      db . session . add ( Oo0O )
     if o0oo000oOOOOo > 2 :
      I1IiiIIIIiI1i = 3
      Oo0O = TBDoor ( f_ControllerID = Ii1I , f_DoorNO = I1IiiIIIIiI1i ,
 f_DoorName = ii1iIII . f_DoorName3 . data ,
 f_DoorControl = ii1iIII . f_DoorControl3 . data , f_DoorDelay = ii1iIII . f_DoorDelay3 . data ,
 f_DoorEnabled = ii1iIII . f_DoorEnabled3 . data )
      db . session . add ( Oo0O )
      I1IiiIIIIiI1i = 4
      Oo0O = TBDoor ( f_ControllerID = Ii1I , f_DoorNO = I1IiiIIIIiI1i ,
 f_DoorName = ii1iIII . f_DoorName4 . data ,
 f_DoorControl = ii1iIII . f_DoorControl4 . data , f_DoorDelay = ii1iIII . f_DoorDelay4 . data ,
 f_DoorEnabled = ii1iIII . f_DoorEnabled4 . data )
      db . session . add ( Oo0O )
    db . session . commit ( )
    vwAppConfig . setcontrollerdoorChangeTime ( )
    vwAppConfig . vwlog ( '{}--{}' . format ( g . user . f_OperatorName ,
 " Controller {} Add Successfully ！" . format (
 I1IiIIIiiiiiI ) ) )
    if 43 - 43: I11iiIi11i1I - I1I / Ii % i1I . I11iiIi11i1I
    if 12 - 12: IiI11Ii111 * oOo0O00 * IiI11Ii111 - i1iiIII111
    O00Ooooooo00O += 1
   except Exception as iIiIIiiI1 :
    print ( iIiIIiiI1 )
    if 34 - 34: IiI11Ii111 % OooOoo + i1I % I11iiIi11i1I - IIiIIiIi11I1
  if O00Ooooooo00O > 0 :
   Oo0oO0O0O = str ( O00Ooooooo00O )
   if 64 - 64: i1 % oOo0O00
  pass
  if 25 - 25: Oo
  if 4 - 4: Oo * I1I * Ooo0Ooo % Ooo0Ooo
  if 6 - 6: oOO + I1I * Iii1i
  if 82 - 82: oOo0O00 * ooOOO
 OooO0O00o0 = db . session . query ( TBDoor . f_DoorID , TBDoor . f_DoorName , TBDoor . f_DoorNO ,
 TBController . f_ControllerSN ) . join ( TBController ,
 TBController . f_ControllerID == TBDoor . f_ControllerID ,
 isouter = False ) . order_by ( TBDoor . f_DoorName )
 o000Oo0oo0 = OooO0O00o0 . all ( )
 i1iI1 = [ ]
 for OOOOO in o000Oo0oo0 :
  i1iI1 . append ( OOOOO . f_DoorID )
  if 9 - 9: I11iiIi11i1I + i1iiIII111 % Iii1i
 ii1ii = ii1ii . split ( "," )
 ii1ii = [ int ( x ) for x in ii1ii ]
 ii1ii . sort ( )
 if 15 - 15: i1iiIII111 + i1I - Iii1i % I1I / i1iiIII111 + IIiIIiIi11I1
 if 61 - 61: OooOoo
 oO0OOO0o0O00 = i1iII11i1 ( )
 oO0OOO0o0O00 = oO0OOO0o0O00 + 1
 OoOo00 = oO0OOO0o0O00
 I1i1iii1ii = 'N{}' . format ( oO0OOO0o0O00 )
 if 87 - 87: oOO % I1I . i1I
 OoO = 0
 I11i11Ii = vwAppConfig . getDateTimeFromStr ( "2023-01-01" )
 II1iIIiIiIIIi = vwAppConfig . getDateTimeFromStr ( "2099-12-31" )
 if 68 - 68: Oo / Ii + I1I
 IiI1iiII11 = [ ]
 for Oo00 in ii1ii :
  iiII11iiIi11i = TBConsumer . query . filter_by ( f_CardNO = Oo00 ) . first ( )
  if iiII11iiIi11i :
   IiI1iiII11 . append ( iiII11iiIi11i . f_ConsumerID )
   pass
  else :
   if 43 - 43: Oo . oOo0O00 % i1I . oOo0O00
   IiII1 = TBConsumer ( f_ConsumerNO = OoOo00 , f_ConsumerName = I1i1iii1ii ,
 f_GroupID = OoO ,
 f_CardNO = Oo00 , f_BeginYMD = I11i11Ii , f_EndYMD = II1iIIiIiIIIi )
   db . session . add ( IiII1 )
   db . session . commit ( )
   vwAppConfig . setusercardChangeTime ( )
   if 41 - 41: Oo * OooOoo + ooOOO / Oo
   oO0OOO0o0O00 = oO0OOO0o0O00 + 1
   OoOo00 = oO0OOO0o0O00
   I1i1iii1ii = 'N{}' . format ( oO0OOO0o0O00 )
   iiII11iiIi11i = TBConsumer . query . filter_by ( f_CardNO = Oo00 ) . first ( )
   if iiII11iiIi11i :
    IiI1iiII11 . append ( iiII11iiIi11i . f_ConsumerID )
    if 2 - 2: I11iiIi11i1I % I1I . IiIIii11Ii % i1iiIII111 % ooOOO
    if 19 - 19: i1I + I1Ii1I1 / oOo0O00 . i1iiIII111 % iI1iII1I1I1i % Ii
    if 17 - 17: IIiIIiIi11I1
 vwAppConfig . vwlog ( '{}--{}' . format ( g . user . f_OperatorName ,
 "允许Pass 门数={}-用户数={}" . format ( len ( i1iI1 ) , len ( IiI1iiII11 ) ) ) )
 if 87 - 87: Oo
 if 50 - 50: i1i1i1111I
 I11IIiI1I1I ( doorDst = i1iI1 , userDst = IiI1iiII11 , opMode = 'btnAddPass_Click' , opMessage = '允许' ,
 controltimeseg = OooO0Oo )
 if oo0O == '1' :
  return "OK"
 Oo0oO0O0O = i111i ( doorDst = i1iI1 , userDst = IiI1iiII11 , opMode = 'btnAddPass_Click' )
 if 55 - 55: IiI11Ii111 / iI1iII1I1I1i % IiIIii11Ii % oOo0O00
 if Oo0oO0O0O [ "updateConFailed" ] :
  oO00 = """Privilege已EditFinished
        但此次上传更新不 Successfully [原因有些ControllersCommunication不上]
        请稍后在Console重新上传"""
  vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 oO00 , Oo0oO0O0O [ "updateConFailed" ] ) )
  return oO00
  if 43 - 43: oOO * i1i1i1111I
 return "OK"
# dd678faae9ac167bc83abf78e5cb2f3f0688d3a3
