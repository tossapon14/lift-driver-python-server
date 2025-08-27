import binascii
import datetime
import http
import json
import threading
import time
if 82 - 82: Iii1i
from flask import Blueprint , render_template , request , g , redirect , url_for , flash
from sqlalchemy import or_ , and_
if 87 - 87: Ii % i1i1i1111I . Oo / OooOoo * I1Ii1I1 - I1I
import vwAppConfigParam
from forms . wgcommform import *
from exts import db
from decorators import login_required
from models . iccard import *
from vwAppConfig import WGTools
import vwAppConfig
from vwAppConfigParam import vwAppConfigParam
if 81 - 81: i1 + ooOOO / oOo0O00 * i1iiIII111 * IiIIii11Ii
__all__ = [
 "bp" ,
 "web_help_startup" ,
 "web_help_startup1" ,
 "web_help_faq" ,
 "web_help_faq_analyst2cards" ,
 "web_help_faq_update_superpassword"


]
if 84 - 84: ooo000 - Ooo0Ooo + iI1iII1I1I1i . IIiIIiIi11I1
if 98 - 98: I11iiIi11i1I % oOO
if 31 - 31: i1I
bp = Blueprint ( 'wgcomm_help' , __name__ , url_prefix = '/' )
if 9 - 9: IiI11Ii111 / oOo0O00 / IiIIii11Ii - I11iiIi11i1I - iI1iII1I1I1i
if 16 - 16: i1i1i1111I / i1iiIII111
@ bp . route ( '/web_help_startup' , methods = [ 'GET' , 'POST' ] )
@ login_required
def web_help_startup ( ) :
 iiii11iiiiI = {
 "objlist" : None ,
 "wgserver1001" : vwAppConfigParam . wgwsserver1001 ,
 }
 return render_template ( "wgcomm/help-startup.html" , ** iiii11iiiiI )
 if 10 - 10: ooOOO / IIiIIiIi11I1 * oOO / i1I / i1I
 if 61 - 61: Ooo0Ooo - I1I
@ bp . route ( '/web_help_startup1' , methods = [ 'GET' , 'POST' ] )
@ login_required
def web_help_startup1 ( ) :
 iIIIII1i111i = {
 "jsonrpc" : "2.0" ,
 "method" : "ExternFunctions" ,
 "params" : [
 {
 "FunctionName" : "SearchController"
 }
 ] ,
 "id" : 4001
 }
 IIiiii1IiIiII = vwAppConfig . sendByHttpWithMsg ( iIIIII1i111i )
 if 32 - 32: iI1iII1I1I1i
 i1iiiiIIIiIi = {
 "jsonrpc" : "2.0" ,
 "method" : "ExternFunctions" ,
 "params" : [
 {
 "FunctionName" : "Get1001RunningInformation"
 }
 ] ,
 "id" : 4001
 }
 II = ""
 OO0000 = [ ]
 oOoo0 = Iio0 ( i1iiiiIIIiIi )
 i1i = None
 if oOoo0 :
  print ( oOoo0 )
  if 87 - 87: Oo - i1I
  II = oOoo0 [ '1001StartupTime' ]
  OO0000 = oOoo0 [ 'JoinedControllerSN' ]
  if len ( OO0000 ) == 0 :
   i1i = '<div class="card-body">'
   i1i = i1i + '<div class="form-group"><label class="text-warning">Please allow UDP: 61005,TCP: 61005, 61080, 61081, 16085,1183</label></div>'
   i1i = i1i + '<div class="form-group"><label class="text-warning">Please let Controller and PC are in the same subnetwork.</label></div>'
   i1i = i1i + '</div>'
  else :
   iiI1111IIi1 = TBController . query
   oOo00O = iiI1111IIi1 . all ( )
   OoO = [ ]
   for ii1IiIiiII in oOo00O :
    OoO . append ( ii1IiIiiII . f_ControllerSN )
   I1I111i11I = [ ]
   iii11i = [ ]
   Oo0Oo00O0OO = [ ]
   for iIIiiIi1Ii1I in OO0000 :
    oo0 = iIIiiIi1Ii1I [ 'SN' ]
    i11iIii = datetime . datetime . strptime ( iIIiiIi1Ii1I [ "RefreshTime" ] , "%Y-%m-%d %H:%M:%S" )
    if int ( datetime . datetime . now ( ) . timestamp ( ) ) > int ( i11iIii . timestamp ( ) ) + 60 :
     continue
    I1I111i11I . append ( oo0 )
    if oo0 in OoO :
     iii11i . append ( oo0 )
    else :
     Oo0Oo00O0OO . append ( oo0 )
   if len ( I1I111i11I ) == 0 :
    i1i = '<div class="card-body">'
    i1i = i1i + '<div class="form-group"><label class="text-warning">Please allow UDP: 61005,TCP: 61005, 61080, 61081, 16085,1183</label></div>'
    i1i = i1i + '<div class="form-group"><label class="text-warning">Please let Controller and PC are in the same subnetwork.</label></div>'
    i1i = i1i + '</div>'
   else :
    i1i = '<div class="card-body">'
    i1i = i1i + '<div class="form-group"><label>Searched {} controllers: </label></div>' . format (
 len ( I1I111i11I ) )
    if iii11i :
     i1i = i1i + '<div class="form-group"><label>Added Controllers: {}</label></div>' . format (
 vwAppConfig . getStrFromArray ( iii11i ) )
    if Oo0Oo00O0OO :
     i1i = i1i + '<div class="form-group"><label>New Controllers: {}</label></div>' . format (
 vwAppConfig . getStrFromArray ( Oo0Oo00O0OO ) )
     if 40 - 40: IiIIii11Ii . i1 / Oo
    i1i = i1i + '<input type="hidden" class="form-group" id="arrconnotadd" value="{}">' . format (
 vwAppConfig . getStrFromArray ( Oo0Oo00O0OO ) )
    if 46 - 46: IiI11Ii111 - OooOoo * I1Ii1I1 / Ooo0Ooo / Iii1i
    if 23 - 23: Ooo0Ooo + i1 * I1Ii1I1 + Oo * Ii - IIiIIiIi11I1
    if 29 - 29: IiIIii11Ii - oOo0O00
    if 30 - 30: I1I . ooo000
    if 43 - 43: ooOOO . I11iiIi11i1I + ooo000
    if 87 - 87: Iii1i + ooOOO . i1I / Ii + Oo
    i1i = i1i + '</div>'
 else :
  i1i = '<div class="card-body">'
  i1i = i1i + '<div class="form-group"><label class="text-danger">1001CloudServer not running, Please restart Vw3000!!!</label></div>'
  i1i = i1i + '</div>'
  if 77 - 77: i1iiIII111 + IiI11Ii111 - Oo % ooo000
 iiii11iiiiI = {
 "objlist" : None ,
 "starttime1001" : II ,
 "arrcontrollers" : OO0000 ,
 "autoaddcontrollerinfo" : i1i ,
 }
 return i1i
 if 74 - 74: Ii + Ooo0Ooo
 if 1 - 1: I1I % Ooo0Ooo + i1iiIII111 . i1iiIII111 % Oo
def Iio0 ( arrinfob = None , timeoutSec = 3 ) :
 OOOO0O0ooO0O = None
 try :
  I1iIIiI1 = {
 "jsonrpc" : "2.0" ,
 "method" : "Primit64ByteCommand" ,
 "id" : "1005"
 }
  I1iIIiI1 = arrinfob
  OO0o0O0o0 = vwAppConfigParam . server1001_ip
  I111Iii1Ii = vwAppConfigParam . server1001_webport
  ii = http . client . HTTPConnection ( host = OO0o0O0o0 , port = I111Iii1Ii , timeout = 3 )
  IiII11i11II = bytes ( json . dumps ( I1iIIiI1 , sort_keys = False , indent = 4 ) , encoding = 'utf8' )
  o00o = { "Content-type" : "application/json" , "Accept" : "application/json" }
  ii . timeout = timeoutSec
  ii . request ( "POST" , OO0o0O0o0 , IiII11i11II , o00o )
  Ii11I = ii . getresponse ( )
  iIi = Ii11I . read ( )
  ii . close ( )
  try :
   O000O0Oo0 = json . loads ( iIi . decode ( "utf-8" ) )
   OOOO0O0ooO0O = O000O0Oo0 [ 'result' ]
  except Exception as Oo0O0O :
   vwAppConfig . wglog ( Oo0O0O )
   OOOO0O0ooO0O = None
   return OOOO0O0ooO0O
  return OOOO0O0ooO0O
 except Exception as Oo0O0O :
  pass
  print ( Oo0O0O )
 return None
 if 81 - 81: iI1iII1I1I1i + i1i1i1111I
 if 92 - 92: ooOOO / i1iiIII111 + oOO
 if 11 - 11: i1 / ooo000
@ bp . route ( '/web_help_faq' , methods = [ 'GET' , 'POST' ] )
@ login_required
def web_help_faq ( ) :
 iiI1111IIi1 = db . session . query ( TBDoor . f_DoorID , TBDoor . f_DoorName , TBDoor . f_DoorNO ,
 TBController . f_ControllerSN ) . join ( TBController ,
 TBController . f_ControllerID == TBDoor . f_ControllerID ,
 isouter = False ) . order_by ( TBDoor . f_DoorName )
 iII = iiI1111IIi1 . all ( )
 iiI1111IIi1 = TBReaderpassword . query . filter ( TBReaderpassword . f_Notes . in_ ( [ '1' , '2' , '3' , '4' ] ) ) . order_by ( TBReaderpassword . f_Notes )
 OooOO00o = iiI1111IIi1 . all ( )
 OO = [ '' , '' , '' , '' ]
 for O00000oO in range ( 4 ) :
  OooOO00o = TBReaderpassword . query . filter ( TBReaderpassword . f_Notes == str ( O00000oO + 1 ) ) . first ( )
  if OooOO00o :
   if OooOO00o . f_Password > 0 :
    OO [ O00000oO ] = str ( OooOO00o . f_Password )
    if 29 - 29: IIiIIiIi11I1 - ooo000 . i1iiIII111
 iiii11iiiiI = {
 "objlist" : None ,
 "wgserver1001" : vwAppConfigParam . wgwsserver1001 ,
 "doornames" : iII ,
 "superpassword" : OO
 }
 return render_template ( "wgcomm/help-faq.html" , ** iiii11iiiiI )
 if 86 - 86: I1Ii1I1 - OooOoo - oOO % ooo000 . i1I % Iii1i
 if 11 - 11: OooOoo - I1Ii1I1 - ooOOO . i1iiIII111 - iI1iII1I1I1i / i1iiIII111
@ bp . route ( '/web_help_faq_analyst2cards' , methods = [ 'POST' ] )
@ login_required
def web_help_faq_analyst2cards ( ) :
 OOOoOo = vwAppConfig . parseInt ( request . form . get ( "cardnoA" ) )
 I1i1i = vwAppConfig . parseInt ( request . form . get ( "cardnoB" ) )
 if 97 - 97: i1
 if 26 - 26: IiI11Ii111
 if 20 - 20: IIiIIiIi11I1 / Oo
 if 73 - 73: ooOOO - IiIIii11Ii
 if 22 - 22: Oo % oOo0O00 / i1I . oOo0O00 . i1I
 if OOOoOo == 0 :
  if 87 - 87: I1I - i1I . i1 * Oo
  i1i = '<div class="card-body">'
  i1i = i1i + '<div class="form-group"><label class="text-danger">输入的CardNOA 不是ValidCardNO. 请重新输入!!!</label></div>'
  i1i = i1i + '</div>'
  return i1i
 if I1i1i == 0 :
  if 90 - 90: IiI11Ii111 * i1I . Ii
  i1i = '<div class="card-body">'
  i1i = i1i + '<div class="form-group"><label class="text-danger">输入的CardNOB 不是ValidCardNO. 请重新输入!!!</label></div>'
  i1i = i1i + '</div>'
  return i1i
 if I1i1i == OOOoOo :
  if 45 - 45: IiIIii11Ii - I11iiIi11i1I . i1iiIII111 * Ooo0Ooo . IIiIIiIi11I1
  i1i = '<div class="card-body">'
  i1i = i1i + '<div class="form-group"><label class="text-danger">输入的CardNOA 和 CardNOB 相同, 不用分析!!!</label></div>'
  i1i = i1i + '</div>'
  return i1i
  if 14 - 14: iI1iII1I1I1i + OooOoo * I1Ii1I1 - I11iiIi11i1I
 if OOOoOo > 0xffffffff :
  if 84 - 84: oOO % iI1iII1I1I1i - Ooo0Ooo
  i1i = '<div class="card-body">'
  i1i = i1i + '<div class="form-group"><label class="text-danger">输入的CardNOA 超过10位, 不是IC卡值. 请重新输入!!!</label></div>'
  i1i = i1i + '</div>'
  return i1i
 if I1i1i > 0xffffffff :
  if 94 - 94: i1iiIII111 + i1i1i1111I / iI1iII1I1I1i + iI1iII1I1I1i / i1I
  i1i = '<div class="card-body">'
  i1i = i1i + '<div class="form-group"><label class="text-danger">输入的CardNOB 超过10位, 不是IC卡值. 请重新输入!!!</label></div>'
  i1i = i1i + '</div>'
  return i1i
 OOooOOOO00O = ii1 ( OOOoOo )
 Oo0O00OOoo = ii1 ( I1i1i )
 o0oO00OO = [ 'wiegnad34' , 'wiegand26' , '34 D0 D1反向' , '26 D0 D1反向' , '作为26, 转成34' , '26->34 D0,D1反向' ]
 for O00000oO in range ( len ( OOooOOOO00O ) ) :
  for O0OO0OOOOoo0o in range ( len ( Oo0O00OOoo ) ) :
   if OOooOOOO00O [ O00000oO ] == Oo0O00OOoo [ O0OO0OOOOoo0o ] :
    o00ooo0OO0000 = 'i={},j={}' . format ( O00000oO , O0OO0OOOOoo0o )
    oOoOo = ''
    o0oOoo0O0o0Oo = ''
    if O00000oO == 0 and O0OO0OOOOoo0o == 1 :
     o00ooo0OO0000 = "CardNOA={}: 是 wiegand-26 输入" . format ( OOOoOo )
     o0oOoo0O0o0Oo = "CardNOB={}: 是 wiegand-34 输入" . format ( I1i1i )
     if 2 - 2: IIiIIiIi11I1 + iI1iII1I1I1i - I1Ii1I1 + ooOOO . IIiIIiIi11I1
     oOoOo = "建议:  将CardNOB 的读取设备调成 wiegand26 输Exit格式"
    if O00000oO == 1 and O0OO0OOOOoo0o == 0 :
     if 15 - 15: ooo000
     o00ooo0OO0000 = "CardNOA={}: 是 wiegand-34 输入" . format ( OOOoOo )
     o0oOoo0O0o0Oo = "CardNOB={}: 是 wiegand-26 输入" . format ( I1i1i )
     oOoOo = "建议:  将CardNOB 的读取设备调成 wiegand34 输Exit格式"
    if O00000oO == 0 and O0OO0OOOOoo0o == 2 :
     if 63 - 63: i1I
     if 81 - 81: OooOoo . i1I / i1i1i1111I + Oo / Ooo0Ooo % IiI11Ii111
     if 77 - 77: I11iiIi11i1I / iI1iII1I1I1i - oOo0O00 - Ooo0Ooo % oOo0O00
     o00ooo0OO0000 = "CardNOA={}: " . format ( OOOoOo )
     o0oOoo0O0o0Oo = "CardNOB={}: 输入 [D0 D1接反了]" . format ( I1i1i )
     oOoOo = "建议:  将CardNOB 的读取设备接口D0 D1对换Mon下"
    if O00000oO == 0 and O0OO0OOOOoo0o == 3 :
     if 73 - 73: IiI11Ii111 . Oo * I1I / i1i1i1111I + I1Ii1I1
     o00ooo0OO0000 = "CardNOA={}: 是 wiegand-26 输入" . format ( OOOoOo )
     o0oOoo0O0o0Oo = "CardNOB={}: 是 wiegand-34 输入 [D0 D1接反了]" . format ( I1i1i )
     oOoOo = "建议:  将CardNOB 的读取设备接口D0 D1对换Mon下; 同时将读取设备调成 wiegand-26 输Exit格式"
    if O00000oO == 3 and O0OO0OOOOoo0o == 0 :
     if 31 - 31: i1i1i1111I % I1Ii1I1
     if 1 - 1: IiI11Ii111 - oOo0O00 - i1 . oOo0O00
     o00ooo0OO0000 = "CardNOA={}: 是 wiegand-34 输入" . format ( OOOoOo )
     o0oOoo0O0o0Oo = "CardNOB={}: 是 wiegand-26 输入 [D0 D1接反了]" . format ( I1i1i )
     oOoOo = "建议:  将CardNOB 的读取设备接口D0 D1对换Mon下; 同时将读取设备调成 wiegand-34 输Exit格式"
    if O00000oO == 4 and O0OO0OOOOoo0o == 5 :
     if 91 - 91: iI1iII1I1I1i * i1 . ooOOO
     if 81 - 81: I1I * Oo - i1 % OooOoo * ooOOO
     o00ooo0OO0000 = "CardNOA={}: 是 wiegand-26 输入" . format ( OOOoOo )
     o0oOoo0O0o0Oo = "CardNOB={}: 是 wiegand-26 输入 [D0 D1接反了]" . format ( I1i1i )
     oOoOo = "建议:  将CardNOB 的读取设备接口D0 D1对换Mon下"
    i1i = '<div class="card-body">'
    i1i = i1i + '<div class="form-group"><label class="text-danger">{}</label></div>' . format ( o00ooo0OO0000 )
    i1i = i1i + '<div class="form-group"><label class="text-danger">{}</label></div>' . format ( o0oOoo0O0o0Oo )
    i1i = i1i + '<div class="form-group"><label class="text-danger">{}</label></div>' . format ( oOoOo )
    i1i = i1i + '</div>'
    return i1i
 if 1 :
  i1i = '<div class="card-body">'
  i1i = i1i + '<div class="form-group"><label class="text-danger">CardNO: {} 与 {} 之间没有发现Closed联性, 请尝试OtherRecordCardNO!!!</label></div>' . format (
 OOOoOo , I1i1i )
  i1i = i1i + '</div>'
  if 19 - 19: Ii
 return i1i
 if 22 - 22: i1I % iI1iII1I1I1i + Oo
 if 60 - 60: ooo000 + I11iiIi11i1I + IIiIIiIi11I1 % i1i1i1111I - Ii % Ooo0Ooo
def ii1 ( cardno ) :
 OoiI1iiI11IIi1 = [ ]
 if 56 - 56: i1i1i1111I - IiIIii11Ii - i1iiIII111 - Oo + i1iiIII111 / Ooo0Ooo
 if 89 - 89: ooo000 + Ii % i1i1i1111I - i1iiIII111
 if 33 - 33: ooo000 . Iii1i % oOO
 if 60 - 60: I1I . IiIIii11Ii % IIiIIiIi11I1 % iI1iII1I1I1i
 if 98 - 98: I1I
 if 35 - 35: oOo0O00 / IIiIIiIi11I1 - Iii1i . IiI11Ii111 * i1
 if 91 - 91: oOO + Iii1i
 if 71 - 71: i1 . iI1iII1I1I1i . OooOoo . IIiIIiIi11I1
 if 92 - 92: ooOOO % IIiIIiIi11I1 - IIiIIiIi11I1
 if 32 - 32: OooOoo % I1I - I11iiIi11i1I % OooOoo
 if 9 - 9: i1iiIII111 - ooOOO % Iii1i
 if 37 - 37: i1I + IIiIIiIi11I1 % iI1iII1I1I1i / IIiIIiIi11I1 % i1iiIII111 + oOO
 if 98 - 98: iI1iII1I1I1i - I1I + i1 * ooo000 % i1
 if 100 - 100: i1iiIII111 . IIiIIiIi11I1 * ooo000 * ooo000
 Iioo0Oo0oO0 = [ 0 ] * 4
 vwAppConfig . longToByte ( cardno , Iioo0Oo0oO0 , 0 , 4 )
 iII11I1iI = Iioo0Oo0oO0 [ 0 ] + Iioo0Oo0oO0 [ 1 ] * 256 + Iioo0Oo0oO0 [ 2 ] * 100000
 if 87 - 87: i1iiIII111 - IIiIIiIi11I1 * Ii % i1i1i1111I % i1
 if 81 - 81: i1 + i1i1i1111I * Oo - Oo * I1Ii1I1 - oOo0O00
 iiIIIIi = cardno ^ 0xffffffff
 vwAppConfig . longToByte ( iiIIIIi , Iioo0Oo0oO0 , 0 , 4 )
 I1iiii1I11i = Iioo0Oo0oO0 [ 0 ] + Iioo0Oo0oO0 [ 1 ] * 256 + Iioo0Oo0oO0 [ 2 ] * 100000
 if 64 - 64: i1 / ooOOO - ooOOO - Iii1i * iI1iII1I1I1i
 oOOOOOOoOOooO0O0 = cardno
 O0 = cardno
 if cardno < 25565535 and ( cardno % 100000 ) < 65535 :
  oOOOOOOoOOooO0O0 = int ( ( cardno - ( cardno % 100000 ) ) / 100000 * 65536 + ( cardno % 100000 ) )
  O0 = oOOOOOOoOOooO0O0 ^ 0xffffff
  if 51 - 51: i1I . Ii * IiI11Ii111
 return [ cardno , iII11I1iI , iiIIIIi , I1iiii1I11i , oOOOOOOoOOooO0O0 , O0 ]
 if 96 - 96: i1 + IiIIii11Ii % I1I / IiI11Ii111
 if 33 - 33: OooOoo * Oo * Ii * iI1iII1I1I1i + i1I . IiIIii11Ii
 if 94 - 94: oOo0O00 . i1iiIII111
 if 96 - 96: I1I / oOO / I11iiIi11i1I + I11iiIi11i1I
@ bp . route ( '/web_help_faq_update_superpassword' , methods = [ 'POST' ] )
@ login_required
def web_help_faq_update_superpassword ( ) :
 oOO0Oo = vwAppConfig . parseInt ( request . form . get ( "f_SuperPassword1" ) )
 oo00 = vwAppConfig . parseInt ( request . form . get ( "f_SuperPassword2" ) )
 OOo = vwAppConfig . parseInt ( request . form . get ( "f_SuperPassword3" ) )
 oO000O0O0 = vwAppConfig . parseInt ( request . form . get ( "f_SuperPassword4" ) )
 ooOo00O0o0o0 = [ oOO0Oo , oo00 , OOo , oO000O0O0 ]
 for O00000oO in range ( 4 ) :
  if TBReaderpassword . query . filter ( TBReaderpassword . f_Notes == str ( O00000oO + 1 ) ) . all ( ) :
   TBReaderpassword . query . filter ( TBReaderpassword . f_Notes == str ( O00000oO + 1 ) ) . update ( { "f_Password" : ooOo00O0o0o0 [ O00000oO ] } , synchronize_session = False )
   db . session . commit ( )
  else :
   OOooooOOooo0 = TBReaderpassword ( f_Password = ooOo00O0o0o0 [ O00000oO ] , f_BAll = 1 , f_ReaderID = 0 , f_Notes = str ( O00000oO + 1 ) )
   db . session . add ( OOooooOOooo0 )
   db . session . commit ( )
   if 18 - 18: IiIIii11Ii - oOO * i1I - OooOoo
 o0OOo0OoO ( ooOo00O0o0o0 )
 if 1 :
  i1i = '<div class="card-body">'
  i1i = i1i + '<div class="form-group"><label class="text-danger">Open门密码更新Finished!!!</label></div>' . format (
 )
  i1i = i1i + '</div>'
  if 57 - 57: Oo + IiIIii11Ii
 return i1i
 if 70 - 70: Ii + ooOOO - Oo / i1i1i1111I - I1I * IiI11Ii111
 if 3 - 3: i1iiIII111
class iii1i1iiIi1 :
 def __init__ ( self ) :
  if 1 - 1: OooOoo / ooOOO % I1Ii1I1
  if 15 - 15: OooOoo . IiIIii11Ii . i1I / Iii1i + ooOOO / Ii
  if 17 - 17: I11iiIi11i1I - i1i1i1111I . iI1iII1I1I1i - I11iiIi11i1I + Oo % iI1iII1I1I1i
  self . uploadedSNOK = [ ]
  self . uploadedSNFailed = [ ]
  self . uploadedSN = [ ]
  self . uploadedSNConnectedOK = [ ]
  if 65 - 65: Ii % I11iiIi11i1I
  self . uploadedIdConnectedOK = [ ]
  self . uploadedSNOK_Delete = [ ]
  if 39 - 39: Iii1i * IIiIIiIi11I1 . Ooo0Ooo - Oo
  self . uploadedSNFailed_Delete = [ ]
  self . uploadedSN_Delete = [ ]
  self . recvsnpri = [ ]
  self . uploadedSNReply = [ ]
  if 63 - 63: i1i1i1111I - i1iiIII111 . OooOoo % OooOoo . IiI11Ii111 + i1I
  if 71 - 71: ooo000 + I11iiIi11i1I % iI1iII1I1I1i + IiI11Ii111 % Oo - Oo
def o0OOo0OoO ( arrpwd ) :
 IiIIIII1i = iii1i1iiIi1 ( )
 iiI1111IIi1 = db . session . query ( TBController . f_ControllerSN ) . filter ( TBController . f_Enabled >= 1 ) . order_by (
 TBController . f_ControllerSN )
 O0OOo0O = iiI1111IIi1 . all ( )
 if 9 - 9: i1i1i1111I
 I11 = "uploadSuperpassword"
 oo000O0oOO = 1
 o0OOo0 = "8C0000FFFFFFFF0{}000000" . format ( 1 )
 for ooOo00O0o0o0 in arrpwd :
  o0OOo0 += WGTools . getHexString4Byte ( ooOo00O0o0o0 )
 iIiiI1IiI1iI = "8C0000FFFFFFFF0{}000000" . format ( 2 )
 for ooOo00O0o0o0 in arrpwd :
  iIiiI1IiI1iI += WGTools . getHexString4Byte ( ooOo00O0o0o0 )
 IiOOooo00 = "8C0000FFFFFFFF0{}000000" . format ( 3 )
 for ooOo00O0o0o0 in arrpwd :
  IiOOooo00 += WGTools . getHexString4Byte ( ooOo00O0o0o0 )
 o00oiIIIiII1 = "8C0000FFFFFFFF0{}000000" . format ( 4 )
 for ooOo00O0o0o0 in arrpwd :
  o00oiIIIiII1 += WGTools . getHexString4Byte ( ooOo00O0o0o0 )
  if 42 - 42: i1i1i1111I % OooOoo . IiI11Ii111 / i1i1i1111I . ooOOO
 O0OOOo0oO = ( o0OOo0 . ljust ( 126 , '0' ) , iIiiI1IiI1iI . ljust ( 126 , '0' ) , IiOOooo00 . ljust ( 126 , '0' ) , o00oiIIIiII1 . ljust ( 126 , '0' ) )
 if 56 - 56: oOo0O00
 for Oooo in O0OOo0O :
  oo0 = Oooo . f_ControllerSN
  iIIIII1i111i = {
 "jsonrpc" : "2.0" ,
 "method" : "Primit64ByteCommand" ,
 "params" : [ { 'ControllerSN' : oo0 ,
 'CommandPacket' : WGTools . getarrStringWithsplitDou ( O0OOOo0oO )
  } ] ,
 "id" : "1005"
 }
  IIiiii1IiIiII = oOOO ( iIIIII1i111i )
  if not vwAppConfig . successIsTrue ( IIiiii1IiIiII ) :
   IiIIIII1i . uploadedSNFailed . append ( oo0 )
   vwAppConfig . wglog ( "uploadSingleConfigure {} end Failed1" . format ( oo0 ) )
   return
  i1IiiI11i = threading . Thread ( target = o0oOoOoO , args = ( oo0 , iIIIII1i111i , IiIIIII1i ) )
  i1IiiI11i . start ( )
  if 74 - 74: ooo000 % Ooo0Ooo * Oo + ooo000
 I1I1 = time . time ( ) + 3
 while time . time ( ) < I1I1 :
  if len ( IiIIIII1i . uploadedSNOK ) + len ( IiIIIII1i . uploadedSNFailed ) == len ( IiIIIII1i . uploadedSN ) :
   break
  time . sleep ( 0.1 )
 return { "updateConOK" : IiIIIII1i . uploadedSNOK , "updateConFailed" : IiIIIII1i . uploadedSNFailed }
 if 47 - 47: Ooo0Ooo
def o0oOoOoO ( sn , cmdjson , wgcondata , waittimeSec = 3 ) :
 vwAppConfig . wglog ( "sendCommandWithMsgByThread {} start" . format ( sn ) )
 if 14 - 14: i1I - ooo000
 if 68 - 68: ooo000
 if 40 - 40: i1 + I1Ii1I1 + I11iiIi11i1I . Oo * I11iiIi11i1I % I1I
 if 100 - 100: OooOoo + Oo / OooOoo
 if 33 - 33: IiI11Ii111 / OooOoo
 if 98 - 98: I1Ii1I1 . IIiIIiIi11I1 * i1I - iI1iII1I1I1i % i1I * IiI11Ii111
 if 42 - 42: OooOoo + i1i1i1111I - iI1iII1I1I1i - oOo0O00 * i1I + Ii
 if 46 - 46: oOo0O00 . iI1iII1I1I1i - Ii . oOo0O00 + i1i1i1111I
 if 83 - 83: IiI11Ii111
 if 77 - 77: iI1iII1I1I1i - oOO % Ii * i1I - I1I
 if 42 - 42: I11iiIi11i1I - Ii / Oo - i1i1i1111I + I11iiIi11i1I
 i1II1 = oOOO ( cmdjson , waittimeSec )
 if vwAppConfig . successIsTrue ( i1II1 ) :
  IIIII11 = i1II1 [ "ReturnPacket" ]
  IIi = bytearray ( binascii . unhexlify ( IIIII11 . replace ( " " , "" ) ) )
  if IIi [ 8 ] == 0x1 :
   wgcondata . uploadedSNOK . append ( sn )
   vwAppConfig . wglog ( "sendCommandByThread {} end OK" . format ( sn ) )
  else :
   wgcondata . uploadedSNFailed . append ( sn )
   vwAppConfig . wglog ( "sendCommandByThread {} end Failed" . format ( sn ) )
   if 72 - 72: oOo0O00 - IiI11Ii111 + i1iiIII111 / i1I . OooOoo * IiIIii11Ii
   if 40 - 40: ooo000 * IiI11Ii111 / i1i1i1111I * oOO + i1iiIII111 - OooOoo
 else :
  if 86 - 86: I11iiIi11i1I * Ooo0Ooo . IiIIii11Ii % IiIIii11Ii . I1Ii1I1 + I1I
  wgcondata . uploadedSNFailed . append ( sn )
  vwAppConfig . wglog ( "sendCommandByThread {} end Failed" . format ( sn ) )
  if 44 - 44: i1 / OooOoo / oOo0O00 . Oo
def oOOO ( arrinfo , timeoutSec = 3 ) :
 OOOO0O0ooO0O = None
 try :
  OO0o0O0o0 = vwAppConfigParam . server1001_ip
  I111Iii1Ii = vwAppConfigParam . server1001_webport
  ii = http . client . HTTPConnection ( host = OO0o0O0o0 , port = I111Iii1Ii , timeout = 3 )
  IiII11i11II = bytes ( json . dumps ( arrinfo , sort_keys = False , indent = 4 ) , encoding = 'utf8' )
  o00o = { "Content-type" : "application/json" , "Accept" : "application/json" }
  ii . timeout = timeoutSec
  ii . request ( "POST" , OO0o0O0o0 , IiII11i11II , o00o )
  Ii11I = ii . getresponse ( )
  iIi = Ii11I . read ( )
  ii . close ( )
  try :
   O000O0Oo0 = json . loads ( iIi . decode ( "utf-8" ) )
   OOOO0O0ooO0O = O000O0Oo0 [ 'result' ]
  except :
   OOOO0O0ooO0O = None
   return OOOO0O0ooO0O
  return OOOO0O0ooO0O
 except Exception as Oo0O0O :
  pass
  print ( Oo0O0O )
 return None
# dd678faae9ac167bc83abf78e5cb2f3f0688d3a3
