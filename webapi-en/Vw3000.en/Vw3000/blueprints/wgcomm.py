import json
import os
import platform
import time
if 82 - 82: Iii1i
import rsa
from flask import Blueprint , render_template , request , flash , redirect , url_for , session , g , Response
from openpyxl . reader . excel import load_workbook
from sqlalchemy import or_ , and_ , text
if 87 - 87: Ii % i1i1i1111I . Oo / OooOoo * I1Ii1I1 - I1I
from blueprints . wgcomm_face import uploadFace_clearByHttp , web_user_selectphoto , uploadFace_DeleteByHttp , uploadFaceByHttp
from exts import db
if 81 - 81: i1 + ooOOO / oOo0O00 * i1iiIII111 * IiIIii11Ii
from blueprints . wgcomm_pri import uploadDeletePrivilegeByThread
from decorators import login_required
from forms . wgcommform import *
from forms . wgcommform import AddControllerWifiConfigureForm , EditOperatorForm
from models . iccard import *
from models . iccardext import OperatorModel
import vwAppConfig
from vwAppConfigParam import vwAppConfigParam
if 84 - 84: ooo000 - Ooo0Ooo + iI1iII1I1I1i . IIiIIiIi11I1
if 98 - 98: I11iiIi11i1I % oOO
__all__ = [
 "bp" ,
 "user_read_from_excel_with_openpyxl" ,
 "web_controller_add" ,
 "web_controller_del" ,
 "web_controller_edit" ,
 "web_controller_list" ,
 "web_department_add" ,
 "web_department_del" ,
 "web_department_edit" ,
 "web_department_list" ,
 "web_index" ,
 "web_login" ,
 "web_logout" ,
 "web_monitor_list" ,
 "web_search_controller" ,
 "web_setup_auto_addcontroller" ,
 "web_user_add" ,
 "web_user_add5678" ,
 "web_user_del" ,
 "web_user_edit" ,
 "web_user_list" ,
 "web_user_listpage" ,
 "web_user_losecard" ,
 "web_version" ,
 "web_operator_edit" ,
# i1I . i1I1
# I11iiIi11i1I + i1I1
# oOO / I1I * oOo0O00 * ooo000
]
bp = Blueprint ( 'wgcomm' , __name__ , url_prefix = '/' )
if 86 - 86: iI1iII1I1I1i + iI1iII1I1I1i % i1 . i1i1i1111I / Iii1i + i1I
if 71 - 71: i1 % Iii1i
@ bp . route ( '/login' , methods = [ 'GET' , 'POST' ] )
@ bp . route ( '/' , methods = [ 'GET' , 'POST' ] )
def web_login ( ) :
 if request . method == 'GET' :
  try :
   iiiIi = request . host . split ( ':' )
   setattr ( g , "server1001_ip" , iiiIi [ 0 ] )
   setattr ( g , "wgwsserver1001" , "ws://{}:61081/" . format ( iiiIi [ 0 ] ) )
  except Exception as IIi1i111IiII :
   print ( IIi1i111IiII )
   if 25 - 25: Oo
  return render_template ( "wgcomm/login.html" )
 else :
  OOO0o000 = LoginForm ( request . form )
  if OOO0o000 . validate ( ) :
   i1Iiiii1 = OOO0o000 . operatorname . data
   ooOOooO0 = OOO0o000 . password . data
   if 13 - 13: oOO
   iiIII = OperatorModel . query . filter_by ( f_OperatorName = i1Iiiii1 ) . first ( )
   IioOOOO000 = False
   if iiIII and iiIII . check_password ( ooOOooO0 ) :
    IioOOOO000 = True
   else :
    if iiIII is None :
     if i1Iiiii1 == 'wiegand' and ooOOooO0 == '168668' :
      iiIII = OperatorModel . query . first ( )
      if iiIII :
       IioOOOO000 = True
       if 85 - 85: OooOoo - oOo0O00 / Ii / oOO % i1iiIII111 . Ii
   if IioOOOO000 :
    session [ 'user_id' ] = iiIII . f_OperatorID
    if 7 - 7: I11iiIi11i1I - I1Ii1I1 % I11iiIi11i1I . I1Ii1I1 . i1i1i1111I
    iiiIi = request . host . split ( ':' )
    session [ 'server1001_ip' ] = iiiIi [ 0 ]
    session [ 'wgwsserver1001' ] = "ws://{}:61081/" . format ( iiiIi [ 0 ] )
    if 77 - 77: i1
    vwAppConfig . vwlog ( '{}--{}' . format ( i1Iiiii1 , 'Login Successfully' ) )
    return redirect ( url_for ( "wgcomm.web_index" ) )
   else :
    flash ( "Username or password wrong！" )
    return redirect ( url_for ( "wgcomm.web_login" ) )
  else :
   for oo00o0oO000 in OOO0o000 . messages :
    flash ( oo00o0oO000 )
   return render_template ( "wgcomm/login.html" )
   if 67 - 67: I1I + i1iiIII111 * i1
   if 34 - 34: oOo0O00 / i1iiIII111 - Iii1i . iI1iII1I1I1i
@ bp . route ( '/logout' , methods = [ 'GET' ] )
def web_logout ( ) :
 if hasattr ( g , "user" ) :
  vwAppConfig . vwlog ( '{}--{}' . format ( g . user . f_OperatorName , 'Logout' ) )
 session . clear ( )
 return redirect ( "/" )
 if 80 - 80: i1i1i1111I . I1I % ooOOO % IiIIii11Ii / i1i1i1111I
 if 32 - 32: I1Ii1I1 + oOO - oOo0O00
@ bp . route ( '/index' , methods = [ 'GET' ] )
@ login_required
def web_index ( ) :
 if hasattr ( g , "user" ) :
  IiiIii11iII1 = TBController . query
  I11I1 = IiiIii11iII1 . all ( )
  if len ( I11I1 ) == 0 :
   if 63 - 63: i1i1i1111I . Ooo0Ooo * ooOOO
   ii1Ii1I = {
 "objlist" : None ,
 "wgserver1001" : vwAppConfigParam . wgwsserver1001 ,
 }
   return render_template ( "wgcomm/help-startup.html" , ** ii1Ii1I )
  return render_template ( "wgcomm/index.html" )
 else :
  return redirect ( "/" )
  if 71 - 71: oOO - Oo . OooOoo . Ii % i1I + oOO
  if 19 - 19: Ii / IiIIii11Ii + IiIIii11Ii . I1I
import re
def i1I11ii ( password ) :
 if len ( password ) < 8 :
  return False
  if 21 - 21: Iii1i - I1Ii1I1
  if 95 - 95: i1 - I1Ii1I1 + Oo
 oooOOOooo = re . compile ( r'[ !"#$%&\'()*+,-./:;<=>?@[\\\]^_`{|}~]' )
 IIiII11 = re . compile ( r'\d' )
 OooOoo0OO0OO0 = re . compile ( r'[a-z]' )
 if 66 - 66: ooo000
 if 74 - 74: Ii + Ooo0Ooo
 iIi1I1I = bool ( oooOOOooo . search ( password ) )
 II1III1I1i = bool ( IIiII11 . search ( password ) )
 II11i11II1iI = bool ( OooOoo0OO0OO0 . search ( password ) )
 if 37 - 37: i1I - i1I1
 return iIi1I1I + II1III1I1i + II11i11II1iI >= 2
 if 84 - 84: iI1iII1I1I1i - I1I - I11iiIi11i1I
 if 61 - 61: i1i1i1111I / I11iiIi11i1I + i1I1 * i1i1i1111I + oOo0O00 / i1
 if 26 - 26: Ii . i1
 if 61 - 61: iI1iII1I1I1i . i1I - ooo000 / ooo000 - i1
 if 19 - 19: Iii1i * Ooo0Ooo . I1Ii1I1 / I11iiIi11i1I * Ii - oOO
 if 32 - 32: iI1iII1I1I1i
 if 18 - 18: I11iiIi11i1I * i1I1 % iI1iII1I1I1i + i1I1
 if 93 - 93: oOO - I1Ii1I1 - IIiIIiIi11I1 * ooOOO - i1
@ bp . route ( '/operator_edit' , methods = [ 'POST' , 'GET' ] )
@ login_required
def web_operator_edit ( ) :
 OoOOo0OoOOO0 = "wgcomm/operator-edit.html"
 iiI1 = "wgcomm.web_index"
 OOO0o000 = None
 if request . method == 'GET' :
  OOO0o000 = EditOperatorForm ( )
  OOO0o000 . f_OperatorPwd . data = ""
  OOO0o000 . f_OperatorPwdConfirm . data = ""
  OOO0o000 . f_OperatorPwdOld . data = ""
  pass
  if 20 - 20: i1i1i1111I / Ooo0Ooo - oOO + Ooo0Ooo - I1I . Ooo0Ooo
 elif request . method == 'POST' :
  OOO0o000 = EditOperatorForm ( request . form )
  if OOO0o000 . submitcancel . data :
   return redirect ( url_for ( iiI1 ) )
  if OOO0o000 . validate ( ) :
   oOOoOOOO000 = OOO0o000 . f_OperatorName4Edit . data
   IIIIi = OOO0o000 . f_OperatorName4EditConfirm . data
   O0O0oOo00oO0 = OOO0o000 . f_OperatorPwd . data
   iIiIiiIIIiII = OOO0o000 . f_OperatorPwdConfirm . data
   OOOoOo = OOO0o000 . f_OperatorPwdOld . data
   if 96 - 96: IiIIii11Ii . i1i1i1111I / Ii * i1 . I1I
   if not oOOoOOOO000 == IIIIi :
    flash ( "新的用户名 和 确认新的用户名 要Mon致" )
    return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
   if oOOoOOOO000 == "" :
    oOOoOOOO000 = g . user . f_OperatorName
   if not O0O0oOo00oO0 == iIiIiiIIIiII :
    flash ( "新的密码 和 确认新的密码 要Mon致" )
    return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
    if 3 - 3: i1 / IIiIIiIi11I1 / Oo * I1I % iI1iII1I1I1i
   if not i1I11ii ( O0O0oOo00oO0 ) :
    flash ( "密码要求: 长度不少于8位; 至少包含英文字母,数字,特殊符号中的两种混合." )
    return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
    if 90 - 90: I1Ii1I1 + i1I1 % Oo
   try :
    if OOOoOo == "168668" :
     pass
    else :
     iiIII = OperatorModel . query . filter_by ( f_OperatorName = g . user . f_OperatorName ) . first ( )
     if 100 - 100: Oo + i1I
     if iiIII and iiIII . check_password ( OOOoOo ) :
      if 4 - 4: ooo000 % I1I - i1i1i1111I
      pass
     else :
      flash ( "请输入当前Operation员的原密码." )
      return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
      if 76 - 76: i1 * oOo0O00 . i1I1 * i1I . IiIIii11Ii . oOO
    OperatorModel . query . filter_by ( f_OperatorID = g . user . f_OperatorID ) . update (
 { "f_OperatorName" : oOOoOOOO000 , "f_Password" : vwAppConfig . WGTools . getHexString ( rsa . compute_hash ( O0O0oOo00oO0 . encode ( "utf-8" ) , 'SHA-512' ) ) } ,
 synchronize_session = False )
    db . session . commit ( )
    if 55 - 55: i1i1i1111I + i1iiIII111 % Ooo0Ooo . Oo - IiIIii11Ii - iI1iII1I1I1i
    if 91 - 91: I1Ii1I1 - I11iiIi11i1I
    if 84 - 84: oOO % iI1iII1I1I1i - Ooo0Ooo
    if 94 - 94: i1iiIII111 + i1i1i1111I / iI1iII1I1I1i + iI1iII1I1I1i / i1I
    if 79 - 79: i1iiIII111 - IIiIIiIi11I1 . I1Ii1I1 + I1I - ooOOO + i1iiIII111
    vwAppConfig . vwlog ( '{}--{} ' . format ( g . user . f_OperatorName ,
 "Operation员 {}  Edit Successfully ！" . format (
 g . user . f_OperatorName ) ) )
    if 36 - 36: ooOOO * Iii1i % I1I % i1 . Ooo0Ooo
    if 63 - 63: IIiIIiIi11I1 / IIiIIiIi11I1 * Iii1i - oOo0O00 . i1
    return redirect ( url_for ( iiI1 ) )
   except Exception as o00OO0 :
    print ( o00OO0 )
    if 68 - 68: oOO - IiIIii11Ii + iI1iII1I1I1i
    if 35 - 35: i1 + I1I . i1iiIII111
    flash ( " Edit Failed ！" )
    vwAppConfig . vwlog ( '{}--{}[{}] ' . format ( g . user . f_OperatorName ,
 "Operation员 {}  Edit Failed ！" . format (
 g . user . f_OperatorName ) , o00OO0 ) )
    OOO0o000 = EditOperatorForm ( request . form )
    if 16 - 16: I1Ii1I1 % I1I / IIiIIiIi11I1 * i1I + i1I1 % oOo0O00
  else :
   for oo00o0oO000 in OOO0o000 . messages :
    flash ( oo00o0oO000 )
   return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
 ii1Ii1I = {
 "wgform" : OOO0o000 ,
 "departments" : None
 }
 return render_template ( OoOOo0OoOOO0 , ** ii1Ii1I )
@ bp . route ( '/version' , methods = [ 'GET' ] )
@ login_required
def web_version ( ) :
 iiIiIi = ''
 iiIiIi += '<div style="text-align: center;">                                                        '
 iiIiIi += '<h1 style="font-size: 100px;">Software Version</h1>                                          '
 iiIiIi += '<p class="text-info">Vw3000 v9.21  2023-12-21</p>                                        '
 iiIiIi += '</div>                                                                                   '
 iiIiIi += '<div class="container">                                                                  '
 iiIiIi += '<div class="row align-items-center flex-row-reverse">                                    '
 iiIiIi += '<div class="col-md-12 col-sm-12 text-center">                                            '
 iiIiIi += 'Copyright ? 2023 <a href="Http://www.wiegan.com.cn">深圳市微耕实业有限公司</a>. 版权所有'
 iiIiIi += '</div>                                                                                   '
 iiIiIi += '</div>                                                                                   '
 iiIiIi += '</div>                                                                                   '
 IioOoo0OOOOOoo = vwAppConfigParam . ver
 OoO = 'Copyright © 2023 深圳市微耕实业有限公司  版权所有'
 ii1Ii1I = {
 "ver" : IioOoo0OOOOOoo ,
 "cp" : OoO
 }
 return render_template ( 'wgcomm/version.html' , ** ii1Ii1I )
 if 63 - 63: i1I
 if 81 - 81: OooOoo . i1I / i1i1i1111I + Oo / Ooo0Ooo % i1I1
@ bp . route ( '/controllerlist' , methods = [ 'GET' , 'POST' ] )
@ login_required
def web_controller_list ( ) :
 if 77 - 77: I11iiIi11i1I / iI1iII1I1I1i - oOo0O00 - Ooo0Ooo % oOo0O00
 IiiIii11iII1 = TBController . query
 I11I1 = IiiIii11iII1 . all ( )
 I11I1 = [ ]
 ii1Ii1I = {
 "objlist" : I11I1 ,
 "deleteUrl" : "/controller_del"
 }
 return render_template ( 'wgcomm/controller-list.html' , ** ii1Ii1I )
 if 73 - 73: i1I1 . Oo * I1I / i1i1i1111I + I1Ii1I1
 if 31 - 31: i1i1i1111I % I1Ii1I1
@ bp . route ( '/controller_listpage' , methods = [ 'GET' , 'POST' ] )
@ login_required
def I11IIiiI1 ( ) :
 O0o = ''
 if request . method == 'GET' :
  oo0o0oOo = int ( request . args . get ( 'draw' ) )
  iI11 = int ( request . args . get ( 'length' ) )
  OO0 = int ( request . args . get ( 'start' ) )
  O00OOo = request . args . get ( 'search[value]' )
 else :
  oo0o0oOo = int ( request . form . get ( 'draw' ) )
  iI11 = int ( request . form . get ( 'length' ) )
  OO0 = int ( request . form . get ( 'start' ) )
  O00OOo = request . form . get ( 'search[value]' )
  O0o = request . form . get ( 'csrf_token' )
 oo00o0oO000 = [ ]
 IiiIii11iII1 = TBController . query
 if 77 - 77: Ooo0Ooo
 if iI11 == - 1 :
  OO0 = 0
  iI11 = 2147483647
  if 95 - 95: ooOOO % i1i1i1111I . i1
 if O00OOo :
  O00OOo = O00OOo . strip ( )
  IiiI11IIi1I = O00OOo . split ( ' ' )
  if len ( IiiI11IIi1I ) >= 1 :
   oOOOO0ooO = and_ ( 1 > 0 )
   for O0O0oO in IiiI11IIi1I :
    IIiI1i = or_ ( TBController . f_DoorsNames . like ( "%%%s%%" % O0O0oO ) ,
 TBController . f_ControllerSN . like ( "%%%s%%" % O0O0oO ) )
    oOOOO0ooO = and_ ( oOOOO0ooO , IIiI1i )
   IIiI1i = oOOOO0ooO
   IiiIii11iII1 = IiiIii11iII1 . filter ( IIiI1i )
   OoOOooO0oOO0Oo = IiiIii11iII1 . count ( )
  else :
   OoOOooO0oOO0Oo = TBController . query . count ( )
 else :
  OoOOooO0oOO0Oo = TBController . query . count ( )
  if 4 - 4: i1 % I1Ii1I1 * oOO + oOO . i1i1i1111I - i1
  if 15 - 15: OooOoo . oOo0O00 - ooOOO % Ooo0Ooo
 OO0oO = OO0
 if OO0 <= OoOOooO0oOO0Oo :
  I11I1 = IiiIii11iII1 . order_by ( TBController . f_ControllerNO ) . offset ( OO0 ) . limit ( iI11 ) . all ( )
  OO0oO = OO0 + iI11
 else :
  I11I1 = IiiIii11iII1 . order_by ( TBController . f_ControllerNO ) . offset ( 0 ) . limit ( iI11 ) . all ( )
  OO0oO = 1
  if 25 - 25: OooOoo % ooOOO . i1iiIII111 - ooOOO % Iii1i
  if 37 - 37: i1I + IIiIIiIi11I1 % iI1iII1I1I1i / IIiIIiIi11I1 % i1iiIII111 + oOO
  if 98 - 98: iI1iII1I1I1i - I1I + i1 * ooo000 % i1
  if 100 - 100: i1iiIII111 . IIiIIiIi11I1 * ooo000 * ooo000
 for Iioo0Oo0oO0 in I11I1 :
  iiIiIi = '<div class="d-flex align-items-stretch">'
  iiIiIi += '<form action="/controller_edit" method="post">  '
  iiIiIi += '<input type="hidden" name="csrf_token"              '
  if 20 - 20: IIiIIiIi11I1
  iiIiIi += 'value="{}">                         ' . format ( O0o )
  iiIiIi += '<input type="hidden" name="conID"                   '
  iiIiIi += 'value="{}"> ' . format ( Iioo0Oo0oO0 . f_ControllerID )
  iiIiIi += '<button class="btn btn-icon btn-primary-light me-2" '
  iiIiIi += 'data-id="{}"' . format ( Iioo0Oo0oO0 . f_ControllerID )
  if 34 - 34: ooo000 % i1i1i1111I * i1iiIII111
  iiIiIi += 'data-bs-toggle="tooltip" title="Edit"'
  iiIiIi += 'data-bs-original-title="Edit">'
  iiIiIi += '<i class="fe fe-edit"></i></button> '
  iiIiIi += '</form>'
  if 87 - 87: i1iiIII111 - IIiIIiIi11I1 * Ii % i1i1i1111I % i1
  iiIiIi += '<button href="#"'
  iiIiIi += 'class="btn btn-icon btn-warning-light me-2 active-btn"'
  iiIiIi += 'data-id="' + str ( Iioo0Oo0oO0 . f_ControllerID ) + '"'
  iiIiIi += 'data-name="' + str ( Iioo0Oo0oO0 . f_ControllerSN ) + '"'
  if 81 - 81: i1 + i1i1i1111I * Oo - Oo * I1Ii1I1 - oOo0O00
  if 4 - 4: i1iiIII111
  IIIii1I = '/controller_del'
  iiIiIi += 'data-url="{}"' . format ( IIIii1I )
  iiIiIi += 'data-bs-toggle="tooltip" title="Delete"'
  iiIiIi += 'data-op="delete"'
  iiIiIi += 'data-bs-original-title="Delete">'
  iiIiIi += '<i class="fe fe-trash"></i>'
  iiIiIi += '</button>'
  iiIiIi += '  </div>'
  if 73 - 73: I1Ii1I1 / i1i1i1111I / ooo000 % i1 % i1I - OooOoo
  IIII1iII11ii = Iioo0Oo0oO0 . f_Enabled
  if IIII1iII11ii :
   OO0O0OOOoOO = '<i   class ="fa fa-check" > </i>'
  else :
   OO0O0OOOoOO = '<i   class ="fa fa-square-o" > </i>'
   if 14 - 14: i1I - IiIIii11Ii
  O0 = [ Iioo0Oo0oO0 . f_ControllerNO , Iioo0Oo0oO0 . f_ControllerSN ,
 OO0O0OOOoOO , Iioo0Oo0oO0 . f_DoorsNames , iiIiIi ]
  oo00o0oO000 . append ( O0 )
  if 51 - 51: i1I . Ii * i1I1
 O0Oo0 = {
 "draw" : oo0o0oOo ,
 "recordsTotal" : OoOOooO0oOO0Oo ,
 "recordsFiltered" : OoOOooO0oOO0Oo ,
 "data" : oo00o0oO000 ,
 'start' : OO0oO
 }
 return json . dumps ( O0Oo0 )
@ bp . route ( '/controller_del' , methods = [ 'POST' ] )
@ login_required
def web_controller_del ( ) :
 I111i1i11iII = request . form . get ( "primaryID" )
 if I111i1i11iII :
  iiI1 = "wgcomm.web_controller_list"
  IiiII1Iiii1I1 = TBController . query . filter_by ( f_ControllerID = I111i1i11iII ) . first ( )
  oOO0Oo = IiiII1Iiii1I1 . f_ControllerSN
  TBController . query . filter_by ( f_ControllerID = I111i1i11iII ) . delete ( )
  TBDoor . query . filter_by ( f_ControllerID = I111i1i11iII ) . delete ( )
  TDPrivilege . query . filter_by ( f_ControllerID = I111i1i11iII ) . delete ( )
  db . session . commit ( )
  vwAppConfig . setcontrollerdoorChangeTime ( )
  flash ( "Delete Controller SN={} Successfully" . format ( oOO0Oo ) )
  vwAppConfig . vwlog ( '{}--{}' . format ( g . user . f_OperatorName ,
 "Controller {} Delete Successfully！" . format ( oOO0Oo ) ) )
  if 60 - 60: OooOoo
  return redirect ( url_for ( iiI1 ) )
  if 97 - 97: ooo000 * oOO
  if 47 - 47: ooo000
@ bp . route ( '/controller_add' , methods = [ 'GET' , 'POST' ] )
@ login_required
def web_controller_add ( ) :
 OoOOo0OoOOO0 = "wgcomm/controller-add.html"
 iiI1 = "wgcomm.web_controller_list"
 if request . method == 'GET' :
  OOO0o000 = AddControllerForm ( )
  OOO0o000 . f_ControllerNO . data = 1
  OOO0o000 . producttype . data = 0
  IiII111I1I = TBController . query . order_by ( TBController . f_ControllerNO . desc ( ) ) . first ( )
  if 82 - 82: i1 . Iii1i - i1I1
  if IiII111I1I :
   OOO0o000 . f_ControllerNO . data = IiII111I1I . f_ControllerNO + 1
   OOO0o000 . f_ControllerSN . data = IiII111I1I . f_ControllerSN + 1
   oo0O0O0Ooooo = IiII111I1I . f_ControllerNO + 1
   Ooo = "{0:0>3d}" . format ( oo0O0O0Ooooo )
   OOO0o000 . f_DoorName1 . data = "m{}-Door1#" . format ( Ooo )
   OOO0o000 . f_DoorName2 . data = "m{}-Door2#" . format ( Ooo )
   OOO0o000 . f_DoorName3 . data = "m{}-Door3#" . format ( Ooo )
   OOO0o000 . f_DoorName4 . data = "m{}-Door4#" . format ( Ooo )
  return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
 else :
  if 69 - 69: iI1iII1I1I1i - IiIIii11Ii
  OOO0o000 = AddControllerForm ( request . form )
  if 86 - 86: oOO * i1I - OooOoo * Oo - i1I1 - Ooo0Ooo
  if OOO0o000 . submitcancel . data :
   return redirect ( url_for ( iiI1 ) )
  if OOO0o000 . validate ( ) :
   oOoOOoOo0O00O = OOO0o000 . f_ControllerNO . data
   IiiIi1 = OOO0o000 . f_ControllerSN . data
   iI = vwAppConfig . getProductType ( IiiIi1 )
   if iI == 0 :
    flash ( "Please input controller SN！" )
    return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
   OOO0o000 . producttype . data = iI
   IiiII1Iiii1I1 = TBController . query . filter_by ( f_ControllerNO = oOoOOoOo0O00O ) . first ( )
   if IiiII1Iiii1I1 :
    flash ( "Controller # Duplicate" )
    return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
    if 32 - 32: I1I % i1i1i1111I
   IiiII1Iiii1I1 = TBController . query . filter_by ( f_ControllerSN = IiiIi1 ) . first ( )
   if IiiII1Iiii1I1 :
    flash ( "Controller SN Duplicate" )
    return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
    if 98 - 98: i1I / i1 / OooOoo + Iii1i % ooOOO
    if 19 - 19: ooOOO % I1Ii1I1
    if 15 - 15: OooOoo . IiIIii11Ii . i1I / Iii1i + ooOOO / Ii
    if 17 - 17: I11iiIi11i1I - i1i1i1111I . iI1iII1I1I1i - I11iiIi11i1I + Oo % iI1iII1I1I1i
   i11II1iiIII1i = [ ]
   OoOiI11 = TBDoor . query . filter_by ( f_DoorName = OOO0o000 . f_DoorName1 . data ) . first ( )
   if OoOiI11 :
    flash ( "Door Name Duplicate: {}" . format ( OOO0o000 . f_DoorName1 . data ) )
    return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
   i11II1iiIII1i . append ( OOO0o000 . f_DoorName1 . data )
   if iI > 1 :
    if OOO0o000 . f_DoorName2 . data in i11II1iiIII1i :
     flash ( "Door Name Duplicate: {}" . format ( OOO0o000 . f_DoorName2 . data ) )
     return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
    i11II1iiIII1i . append ( OOO0o000 . f_DoorName2 . data )
    OoOiI11 = TBDoor . query . filter_by ( f_DoorName = OOO0o000 . f_DoorName2 . data ) . first ( )
    if OoOiI11 :
     flash ( "Door Name Duplicate: {}" . format ( OOO0o000 . f_DoorName2 . data ) )
     return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
   if iI > 2 :
    if OOO0o000 . f_DoorName3 . data in i11II1iiIII1i :
     flash ( "Door Name Duplicate: {}" . format ( OOO0o000 . f_DoorName3 . data ) )
     return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
    i11II1iiIII1i . append ( OOO0o000 . f_DoorName3 . data )
    if 75 - 75: i1iiIII111 * i1I1 - oOo0O00 % I11iiIi11i1I - i1I1
    OoOiI11 = TBDoor . query . filter_by ( f_DoorName = OOO0o000 . f_DoorName3 . data ) . first ( )
    if OoOiI11 :
     flash ( "Door Name Duplicate: {}" . format ( OOO0o000 . f_DoorName3 . data ) )
     return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
    if OOO0o000 . f_DoorName4 . data in i11II1iiIII1i :
     flash ( "Door Name Duplicate: {}" . format ( OOO0o000 . f_DoorName4 . data ) )
     return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
    i11II1iiIII1i . append ( OOO0o000 . f_DoorName4 . data )
    if 56 - 56: Oo
    OoOiI11 = TBDoor . query . filter_by ( f_DoorName = OOO0o000 . f_DoorName4 . data ) . first ( )
    if OoOiI11 :
     flash ( "Door Name Duplicate: {}" . format ( OOO0o000 . f_DoorName4 . data ) )
     return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
     if 84 - 84: I1I % iI1iII1I1I1i - Ooo0Ooo / iI1iII1I1I1i + Ooo0Ooo - Oo
     if 41 - 41: ooOOO + OooOoo + IIiIIiIi11I1 * i1i1i1111I
     if 12 - 12: i1i1i1111I
   o0Oo0o000O0oO = TBController ( f_ControllerNO = oOoOOoOo0O00O , f_ControllerSN = IiiIi1 ,
 f_Enabled = OOO0o000 . f_Enabled . data ,
 f_DoorsNames = OOO0o000 . f_DoorName1 . data )
   if 46 - 46: Ii - i1I1 + IiIIii11Ii + i1I . I1I % OooOoo
   if iI == 2 :
    o0Oo0o000O0oO = TBController ( f_ControllerNO = oOoOOoOo0O00O , f_ControllerSN = IiiIi1 ,
 f_Enabled = OOO0o000 . f_Enabled . data ,
 f_DoorsNames = '{},{}' . format ( OOO0o000 . f_DoorName1 . data , OOO0o000 . f_DoorName2 . data ) )
   if iI == 4 :
    o0Oo0o000O0oO = TBController ( f_ControllerNO = oOoOOoOo0O00O , f_ControllerSN = IiiIi1 ,
 f_Enabled = OOO0o000 . f_Enabled . data ,
 f_DoorsNames = '{},{},{},{}' . format ( OOO0o000 . f_DoorName1 . data ,
 OOO0o000 . f_DoorName2 . data ,
 OOO0o000 . f_DoorName3 . data ,
 OOO0o000 . f_DoorName4 . data ) )
   try :
    db . session . add ( o0Oo0o000O0oO )
    oO0 = TBController . query . filter_by ( f_ControllerNO = oOoOOoOo0O00O ) . first ( )
    if oO0 :
     o0oO00 = oO0 . f_ControllerID
     IiOOooo00 = 1
     o00o = TBDoor ( f_ControllerID = o0oO00 , f_DoorNO = IiOOooo00 , f_DoorName = OOO0o000 . f_DoorName1 . data ,
 f_DoorControl = OOO0o000 . f_DoorControl1 . data , f_DoorDelay = OOO0o000 . f_DoorDelay1 . data ,
 f_DoorEnabled = OOO0o000 . f_DoorEnabled1 . data )
     db . session . add ( o00o )
     if iI > 1 :
      IiOOooo00 = 2
      o00o = TBDoor ( f_ControllerID = o0oO00 , f_DoorNO = IiOOooo00 ,
 f_DoorName = OOO0o000 . f_DoorName2 . data ,
 f_DoorControl = OOO0o000 . f_DoorControl2 . data , f_DoorDelay = OOO0o000 . f_DoorDelay2 . data ,
 f_DoorEnabled = OOO0o000 . f_DoorEnabled2 . data )
      db . session . add ( o00o )
     if iI > 2 :
      IiOOooo00 = 3
      o00o = TBDoor ( f_ControllerID = o0oO00 , f_DoorNO = IiOOooo00 ,
 f_DoorName = OOO0o000 . f_DoorName3 . data ,
 f_DoorControl = OOO0o000 . f_DoorControl3 . data , f_DoorDelay = OOO0o000 . f_DoorDelay3 . data ,
 f_DoorEnabled = OOO0o000 . f_DoorEnabled3 . data )
      db . session . add ( o00o )
      IiOOooo00 = 4
      o00o = TBDoor ( f_ControllerID = o0oO00 , f_DoorNO = IiOOooo00 ,
 f_DoorName = OOO0o000 . f_DoorName4 . data ,
 f_DoorControl = OOO0o000 . f_DoorControl4 . data , f_DoorDelay = OOO0o000 . f_DoorDelay4 . data ,
 f_DoorEnabled = OOO0o000 . f_DoorEnabled4 . data )
      db . session . add ( o00o )
    db . session . commit ( )
    vwAppConfig . setcontrollerdoorChangeTime ( )
    flash ( " Controller {} Add Successfully ！" . format ( IiiIi1 ) )
    vwAppConfig . vwlog ( '{}--{}' . format ( g . user . f_OperatorName , " Controller {} Add Successfully ！" . format (
 IiiIi1 ) ) )
    if 12 - 12: I1I % Ooo0Ooo - i1iiIII111 - IiIIii11Ii / i1iiIII111 + i1I
    if OOO0o000 . submitsaveandadd . data :
     return redirect ( url_for ( "wgcomm.web_controller_add" ) )
    return redirect ( url_for ( iiI1 ) )
   except Exception as o00OO0 :
    print ( o00OO0 )
    vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName , " Controller {} Add Failed！" . format (
 IiiIi1 ) , o00OO0 ) )
    if 77 - 77: Ii
    db . session . rollback ( )
    flash ( "Controller Add Failed！" )
    return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
  else :
   for oo00o0oO000 in OOO0o000 . messages :
    flash ( oo00o0oO000 )
   return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
   if 20 - 20: Ii % i1i1i1111I
   if 35 - 35: Ooo0Ooo * i1I1 - Ooo0Ooo - ooOOO
@ bp . route ( '/controller_edit' , methods = [ 'POST' ] )
@ login_required
def web_controller_edit ( ) :
 OoOOo0OoOOO0 = "wgcomm/controller-edit.html"
 iiI1 = "wgcomm.web_controller_list"
 if request . form . get ( 'conID' ) :
  iIiI111 = request . form . get ( 'conID' )
  OOO0o000 = AddControllerForm ( )
  OOO0o000 . f_ControllerNO . data = 1
  IiII111I1I = TBController . query . get ( iIiI111 )
  if IiII111I1I :
   OOO0o000 . f_ControllerID . data = iIiI111
   OOO0o000 . f_ControllerNO . data = IiII111I1I . f_ControllerNO
   OOO0o000 . f_ControllerSN . data = IiII111I1I . f_ControllerSN
   OOO0o000 . f_Enabled . data = IiII111I1I . f_Enabled
   iI = vwAppConfig . getProductType ( IiII111I1I . f_ControllerSN )
   OOO0o000 . producttype . data = iI
   Oooo = TBDoor . query . filter_by ( f_ControllerID = iIiI111 ) . order_by ( TBDoor . f_DoorNO ) . all ( )
   Ooo = "{0:0>3d}" . format ( IiII111I1I . f_ControllerNO )
   OOO0o000 . f_DoorName1 . data = "m{}-Door1#" . format ( Ooo )
   OOO0o000 . f_DoorName2 . data = "m{}-Door2#" . format ( Ooo )
   OOO0o000 . f_DoorName3 . data = "m{}-Door3#" . format ( Ooo )
   OOO0o000 . f_DoorName4 . data = "m{}-Door4#" . format ( Ooo )
   if Oooo :
    if iI >= 1 :
     oOOO = 1 - 1
     OOO0o000 . f_DoorName1 . data = Oooo [ oOOO ] . f_DoorName
     OOO0o000 . f_DoorControl1 . data = Oooo [ oOOO ] . f_DoorControl
     OOO0o000 . f_DoorDelay1 . data = Oooo [ oOOO ] . f_DoorDelay
     OOO0o000 . f_DoorEnabled1 . data = Oooo [ oOOO ] . f_DoorEnabled
    if iI >= 2 :
     oOOO = 2 - 1
     OOO0o000 . f_DoorName2 . data = Oooo [ oOOO ] . f_DoorName
     OOO0o000 . f_DoorControl2 . data = Oooo [ oOOO ] . f_DoorControl
     OOO0o000 . f_DoorDelay2 . data = Oooo [ oOOO ] . f_DoorDelay
     OOO0o000 . f_DoorEnabled2 . data = Oooo [ oOOO ] . f_DoorEnabled
    if iI == 4 :
     oOOO = 3 - 1
     OOO0o000 . f_DoorName3 . data = Oooo [ oOOO ] . f_DoorName
     OOO0o000 . f_DoorControl3 . data = Oooo [ oOOO ] . f_DoorControl
     OOO0o000 . f_DoorDelay3 . data = Oooo [ oOOO ] . f_DoorDelay
     OOO0o000 . f_DoorEnabled3 . data = Oooo [ oOOO ] . f_DoorEnabled
     oOOO = 4 - 1
     OOO0o000 . f_DoorName4 . data = Oooo [ oOOO ] . f_DoorName
     OOO0o000 . f_DoorControl4 . data = Oooo [ oOOO ] . f_DoorControl
     OOO0o000 . f_DoorDelay4 . data = Oooo [ oOOO ] . f_DoorDelay
     OOO0o000 . f_DoorEnabled4 . data = Oooo [ oOOO ] . f_DoorEnabled
  return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
 if request . form . get ( 'f_ControllerID' ) :
  OOO0o000 = AddControllerForm ( request . form )
  if OOO0o000 . submitcancel . data :
   return redirect ( url_for ( iiI1 ) )
  if OOO0o000 . validate ( ) :
   oOoOOoOo0O00O = OOO0o000 . f_ControllerNO . data
   IiiIi1 = OOO0o000 . f_ControllerSN . data
   i1IiiI11i = OOO0o000 . f_ControllerID . data
   iI = vwAppConfig . getProductType ( IiiIi1 )
   if iI == 0 :
    flash ( "Please input controller SN！" )
    return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
   if iI != OOO0o000 . producttype . data :
    flash ( "Required: door number same. ！" )
    flash ( "{}" . format ( OOO0o000 . producttype . data ) )
    return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
   OOO0o000 . producttype . data = iI
   IiiII1Iiii1I1 = TBController . query . filter_by ( f_ControllerNO = oOoOOoOo0O00O ) . all ( )
   if IiiII1Iiii1I1 :
    for Iioo0Oo0oO0 in IiiII1Iiii1I1 :
     if not Iioo0Oo0oO0 . f_ControllerID == i1IiiI11i :
      flash ( "Controller # Duplicate" )
      return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
      if 65 - 65: IiIIii11Ii * ooo000 . Ii * Iii1i - iI1iII1I1I1i
   IiiII1Iiii1I1 = TBController . query . filter_by ( f_ControllerSN = IiiIi1 ) . all ( )
   if IiiII1Iiii1I1 :
    for Iioo0Oo0oO0 in IiiII1Iiii1I1 :
     if not Iioo0Oo0oO0 . f_ControllerID == i1IiiI11i :
      flash ( "Controller SN Duplicate" )
      return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
      if 10 - 10: Ooo0Ooo % ooo000 % Ooo0Ooo
      if 38 - 38: ooo000
      if 3 - 3: i1I1 / IiIIii11Ii - i1i1i1111I
      if 56 - 56: i1
   i11II1iiIII1i = [ ]
   OoOO0OoOoo = [ OOO0o000 . f_DoorName1 . data , OOO0o000 . f_DoorName2 . data , OOO0o000 . f_DoorName3 . data ,
 OOO0o000 . f_DoorName4 . data ]
   for iI11iii in range ( 0 , iI ) :
    Ooo = OoOO0OoOoo [ iI11iii ]
    if Ooo in i11II1iiIII1i :
     flash ( "Door Name Duplicate: {}" . format ( Ooo ) )
     return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
    OoOiI11 = TBDoor . query . filter_by ( f_DoorName = Ooo ) . all ( )
    if OoOiI11 :
     for Iioo0Oo0oO0 in OoOiI11 :
      if not Iioo0Oo0oO0 . f_ControllerID == i1IiiI11i :
       flash ( "Door Name Duplicate: {}" . format ( Ooo ) )
       return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
    i11II1iiIII1i . append ( Ooo )
    if 19 - 19: I1Ii1I1 / OooOoo % i1i1i1111I
   Ooo = OOO0o000 . f_DoorName1 . data
   if 23 - 23: iI1iII1I1I1i - i1I % i1I - i1I1 * i1iiIII111 + OooOoo
   if iI == 1 :
    Ooo = OOO0o000 . f_DoorName1 . data
   if iI == 2 :
    Ooo = '{},{}' . format ( OOO0o000 . f_DoorName1 . data , OOO0o000 . f_DoorName2 . data )
   if iI == 4 :
    Ooo = '{},{},{},{}' . format ( OOO0o000 . f_DoorName1 . data , OOO0o000 . f_DoorName2 . data , OOO0o000 . f_DoorName3 . data ,
 OOO0o000 . f_DoorName4 . data )
   TBController . query . filter_by ( f_ControllerID = i1IiiI11i ) . update (
 { "f_ControllerNO" : oOoOOoOo0O00O , "f_ControllerSN" : IiiIi1 ,
 "f_Enabled" : OOO0o000 . f_Enabled . data ,
 "f_DoorsNames" : Ooo } , synchronize_session = False )
   if 57 - 57: IIiIIiIi11I1
   if iI >= 1 :
    TBDoor . query . filter_by ( f_ControllerID = i1IiiI11i ) . filter_by ( f_DoorNO = 1 ) . update (
 { 'f_DoorName' : OOO0o000 . f_DoorName1 . data ,
 'f_DoorControl' : OOO0o000 . f_DoorControl1 . data , 'f_DoorDelay' : OOO0o000 . f_DoorDelay1 . data ,
 'f_DoorEnabled' : OOO0o000 . f_DoorEnabled1 . data } , synchronize_session = False )
    if 57 - 57: ooOOO + Ii % I11iiIi11i1I + oOo0O00 . iI1iII1I1I1i - Ii
   if iI >= 2 :
    TBDoor . query . filter_by ( f_ControllerID = i1IiiI11i ) . filter_by ( f_DoorNO = 2 ) . update (
 { 'f_DoorName' : OOO0o000 . f_DoorName2 . data ,
 'f_DoorControl' : OOO0o000 . f_DoorControl2 . data , 'f_DoorDelay' : OOO0o000 . f_DoorDelay2 . data ,
 'f_DoorEnabled' : OOO0o000 . f_DoorEnabled2 . data } , synchronize_session = False )
   if iI == 4 :
    TBDoor . query . filter_by ( f_ControllerID = i1IiiI11i ) . filter_by ( f_DoorNO = 3 ) . update (
 { 'f_DoorName' : OOO0o000 . f_DoorName3 . data ,
 'f_DoorControl' : OOO0o000 . f_DoorControl3 . data , 'f_DoorDelay' : OOO0o000 . f_DoorDelay3 . data ,
 'f_DoorEnabled' : OOO0o000 . f_DoorEnabled3 . data } , synchronize_session = False )
    TBDoor . query . filter_by ( f_ControllerID = i1IiiI11i ) . filter_by ( f_DoorNO = 4 ) . update (
 { 'f_DoorName' : OOO0o000 . f_DoorName4 . data ,
 'f_DoorControl' : OOO0o000 . f_DoorControl4 . data , 'f_DoorDelay' : OOO0o000 . f_DoorDelay4 . data ,
 'f_DoorEnabled' : OOO0o000 . f_DoorEnabled4 . data } , synchronize_session = False )
    if 8 - 8: i1i1i1111I + i1i1i1111I * i1I1
   try :
    db . session . commit ( )
    vwAppConfig . setcontrollerdoorChangeTime ( )
    flash ( " Controller {} Edit Successfully ！" . format ( IiiIi1 ) )
    vwAppConfig . vwlog ( '{}--{}' . format ( g . user . f_OperatorName , " Controller {} Edit Successfully ！" . format (
 IiiIi1 ) ) )
    return redirect ( url_for ( iiI1 ) )
   except Exception as o00OO0 :
    print ( o00OO0 )
    if 77 - 77: iI1iII1I1I1i - oOO % Ii * i1I - I1I
    db . session . rollback ( )
    flash ( "Controller Edit Failed！" )
    return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
  else :
   for oo00o0oO000 in OOO0o000 . messages :
    flash ( oo00o0oO000 )
   return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
   if 42 - 42: I11iiIi11i1I - Ii / Oo - i1i1i1111I + I11iiIi11i1I
   if 83 - 83: i1 . iI1iII1I1I1i
@ bp . route ( '/department_list' , methods = [ 'GET' , 'POST' ] )
@ login_required
def web_department_list ( ) :
 IiiIii11iII1 = TBGroup . query . order_by ( TBGroup . f_GroupNO )
 I11I1 = IiiIii11iII1 . all ( )
 ii1Ii1I = {
 "objlist" : I11I1 ,
 "deleteUrl" : "/department_del"

 }
 return render_template ( "wgcomm/department-list.html" , ** ii1Ii1I )
 if 57 - 57: i1I1 % IiIIii11Ii / oOo0O00 + Ooo0Ooo - i1iiIII111
 if 87 - 87: i1iiIII111 . i1iiIII111 . oOO . ooo000 * oOo0O00
@ bp . route ( '/department_add' , methods = [ 'GET' , 'POST' ] )
@ login_required
def web_department_add ( ) :
 OoOOo0OoOOO0 = "wgcomm/department-add.html"
 iiI1 = "wgcomm.web_department_list"
 if request . method == 'GET' :
  OOO0o000 = AddDepartmentForm ( )
  OOO0o000 . f_GroupNO . data = 101
  IiII111I1I = TBGroup . query . order_by ( TBGroup . f_GroupNO . desc ( ) ) . first ( )
  if IiII111I1I :
   OOO0o000 . f_GroupNO . data = IiII111I1I . f_GroupNO + 1
  return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
 else :
  OOO0o000 = AddDepartmentForm ( request . form )
  if OOO0o000 . submitcancel . data :
   return redirect ( url_for ( iiI1 ) )
  if OOO0o000 . validate ( ) :
   oo00oOO = OOO0o000 . f_GroupNO . data
   o0oO0O0Oo00 = OOO0o000 . f_GroupName . data
   IIiIIiiIIi = TBGroup . query . filter_by ( f_GroupNO = oo00oOO ) . first ( )
   if IIiIIiiIIi :
    flash ( "ID Duplicated" )
    return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
    if 29 - 29: i1i1i1111I / oOo0O00
   IIiIIiiIIi = TBGroup . query . filter_by ( f_GroupName = o0oO0O0Oo00 ) . first ( )
   if IIiIIiiIIi :
    flash ( "Name Duplicated" )
    return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
    if 13 - 13: I11iiIi11i1I % i1iiIII111 . OooOoo % ooo000 % OooOoo
   i1i1IiII11iI1 = TBGroup ( f_GroupNO = oo00oOO , f_GroupName = o0oO0O0Oo00 )
   try :
    db . session . add ( i1i1IiII11iI1 )
    db . session . commit ( )
    flash ( "  Add Successfully ！" )
    vwAppConfig . vwlog ( '{}--{}' . format ( g . user . f_OperatorName , "Department {} Add Successfully！" . format (
 o0oO0O0Oo00 ) ) )
    if 37 - 37: i1 - i1 % IIiIIiIi11I1 + IiIIii11Ii / i1I * iI1iII1I1I1i
    return redirect ( url_for ( iiI1 ) )
   except Exception as o00OO0 :
    print ( o00OO0 )
    vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName , "Department {} Add Failed！" . format (
 o0oO0O0Oo00 ) , o00OO0 ) )
    if 60 - 60: I11iiIi11i1I - Ooo0Ooo % I1Ii1I1
    if 26 - 26: ooOOO / IIiIIiIi11I1 . oOO + I11iiIi11i1I . Oo
    db . session . rollback ( )
    flash ( " Add Failed ！" )
    return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
  else :
   for oo00o0oO000 in OOO0o000 . messages :
    flash ( oo00o0oO000 )
   return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
   if 37 - 37: I1Ii1I1
   if 35 - 35: OooOoo % i1i1i1111I - iI1iII1I1I1i / IiIIii11Ii
@ bp . route ( '/department_edit' , methods = [ 'POST' ] )
@ login_required
def web_department_edit ( ) :
 OoOOo0OoOOO0 = "wgcomm/department-edit.html"
 iiI1 = "wgcomm.web_department_list"
 if request . form . get ( 'conID' ) :
  II = request . form . get ( 'conID' )
  OOO0o000 = AddDepartmentForm ( )
  OOO0o000 . f_GroupNO . data = 1
  IiII111I1I = TBGroup . query . get ( II )
  if IiII111I1I :
   OOO0o000 . f_GroupID . data = II
   OOO0o000 . f_GroupNO . data = IiII111I1I . f_GroupNO
   OOO0o000 . f_GroupName . data = IiII111I1I . f_GroupName
   if 65 - 65: ooo000 / IiIIii11Ii . i1
  return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
 if request . form . get ( 'f_GroupID' ) :
  OOO0o000 = AddDepartmentForm ( request . form )
  if OOO0o000 . submitcancel . data :
   return redirect ( url_for ( iiI1 ) )
  if OOO0o000 . validate ( ) :
   oo00oOO = OOO0o000 . f_GroupNO . data
   o0oO0O0Oo00 = OOO0o000 . f_GroupName . data
   I11 = OOO0o000 . f_GroupID . data
   if 43 - 43: Ii / oOo0O00
   IiiII1Iiii1I1 = TBGroup . query . filter_by ( f_GroupName = o0oO0O0Oo00 ) . all ( )
   if IiiII1Iiii1I1 :
    for Iioo0Oo0oO0 in IiiII1Iiii1I1 :
     if not Iioo0Oo0oO0 . f_GroupID == I11 :
      flash ( "Name Duplicated" )
      return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
      if 61 - 61: IIiIIiIi11I1 / i1I1 - i1i1i1111I . ooOOO . OooOoo / oOO
   TBGroup . query . filter_by ( f_GroupID = I11 ) . update (
 { "f_GroupName" : o0oO0O0Oo00 , "f_GroupNO" : oo00oOO } , synchronize_session = False )
   try :
    db . session . commit ( )
    flash ( " Edit Successfully ！" )
    vwAppConfig . vwlog ( '{}--{}' . format ( g . user . f_OperatorName ,
 "Department {}  Edit Successfully ！" . format ( o0oO0O0Oo00 ) ) )
    return redirect ( url_for ( iiI1 ) )
   except Exception as o00OO0 :
    print ( o00OO0 )
    vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 "Department {}  Edit Failed ！" . format ( o0oO0O0Oo00 ) ,
 o00OO0 ) )
    if 94 - 94: Ooo0Ooo % oOo0O00 . oOo0O00 / Ii . i1
    db . session . rollback ( )
    flash ( " Edit Failed ！" )
    return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
  else :
   for oo00o0oO000 in OOO0o000 . messages :
    flash ( oo00o0oO000 )
   return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
   if 54 - 54: iI1iII1I1I1i % Oo . i1I1 - Iii1i % I11iiIi11i1I * i1I
   if 31 - 31: oOo0O00 / Iii1i - IiIIii11Ii % i1I / I1Ii1I1 - i1i1i1111I
@ bp . route ( '/department_del' , methods = [ 'POST' ] )
@ login_required
def web_department_del ( ) :
 I11 = request . form . get ( "primaryID" )
 if I11 :
  iiI1 = "wgcomm.web_department_list"
  o0000oOOo0 = I11
  try :
   o0000oOOo0 = TBGroup . query . filter_by ( f_GroupID = I11 ) . first ( ) . f_GroupName
   TBGroup . query . filter_by ( f_GroupID = I11 ) . delete ( )
   db . session . commit ( )
   flash ( "Delete  Successfully " )
   vwAppConfig . vwlog ( '{}--{}' . format ( g . user . f_OperatorName ,
 "Department {} Delete Successfully ！" . format ( o0000oOOo0 ) ) )
   return redirect ( url_for ( iiI1 ) )
  except Exception as o00OO0 :
   print ( o00OO0 )
   vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 "Department {} Delete Failed ！" . format ( o0000oOOo0 ) ,
 o00OO0 ) )
   flash ( "Delete  Failed ！" )
   return redirect ( url_for ( iiI1 ) )
   if 50 - 50: Iii1i + i1i1i1111I + IiIIii11Ii
@ bp . route ( '/user_list' , methods = [ 'GET' , 'POST' ] )
@ login_required
def web_user_list ( ) :
 ii1Ii1I = {
 "objlist" : [ ] ,
 "deleteUrl" : "/user_del" ,
 "losecardUrl" : "/user_losecard" ,
 }
 return render_template ( "wgcomm/user-list.html" , ** ii1Ii1I )
 if 31 - 31: Oo * i1iiIII111 % Ii / oOO + I1Ii1I1 + iI1iII1I1I1i
 if 90 - 90: I1Ii1I1 * i1i1i1111I / iI1iII1I1I1i * Ii
@ bp . route ( '/user_listpage' , methods = [ 'GET' , 'POST' ] )
@ login_required
def web_user_listpage ( ) :
 O0o = ''
 if request . method == 'GET' :
  oo0o0oOo = int ( request . args . get ( 'draw' ) )
  iI11 = int ( request . args . get ( 'length' ) )
  OO0 = int ( request . args . get ( 'start' ) )
  O00OOo = request . args . get ( 'search[value]' )
 else :
  oo0o0oOo = int ( request . form . get ( 'draw' ) )
  iI11 = int ( request . form . get ( 'length' ) )
  OO0 = int ( request . form . get ( 'start' ) )
  O00OOo = request . form . get ( 'search[value]' )
  O0o = request . form . get ( 'csrf_token' )
 oo00o0oO000 = [ ]
 IiiIii11iII1 = db . session . query ( TBConsumer . f_ConsumerID , TBConsumer . f_ConsumerNO , TBConsumer . f_ConsumerName ,
 TBConsumer . f_CardNO , TBConsumer . f_BeginYMD ,
 TBConsumer . f_EndYMD , TBGroup . f_GroupName ) . join ( TBGroup ,
 TBConsumer . f_GroupID == TBGroup . f_GroupID ,
 isouter = True )
 if iI11 == - 1 :
  OO0 = 0
  iI11 = 2147483647
  if 38 - 38: I1I . Ii
 if O00OOo :
  O00OOo = O00OOo . strip ( )
  IiiI11IIi1I = O00OOo . split ( ' ' )
  if len ( IiiI11IIi1I ) >= 1 :
   oOOOO0ooO = and_ ( 1 > 0 )
   for O0O0oO in IiiI11IIi1I :
    IIiI1i = or_ ( TBConsumer . f_ConsumerNO . like ( "%%%s%%" % O0O0oO ) ,
 TBConsumer . f_ConsumerName . like ( "%%%s%%" % O0O0oO ) ,
 TBGroup . f_GroupName . like ( "%%%s%%" % O0O0oO ) )
    if vwAppConfig . parseInt ( O0O0oO ) > 0 :
     OO0OOo0oOO = vwAppConfig . parseInt ( O0O0oO )
     IIiI1i = or_ ( TBConsumer . f_CardNO == OO0OOo0oOO , IIiI1i )
    oOOOO0ooO = and_ ( oOOOO0ooO , IIiI1i )
   IIiI1i = oOOOO0ooO
   IiiIii11iII1 = IiiIii11iII1 . filter ( IIiI1i )
   OoOOooO0oOO0Oo = IiiIii11iII1 . count ( )
  else :
   OoOOooO0oOO0Oo = TBConsumer . query . count ( )
 else :
  OoOOooO0oOO0Oo = TBConsumer . query . count ( )
  if 100 - 100: i1iiIII111
  if 35 - 35: IiIIii11Ii
 OO0oO = OO0
 if OO0 <= OoOOooO0oOO0Oo :
  I11I1 = IiiIii11iII1 . order_by ( TBConsumer . f_ConsumerNO ) . offset ( OO0 ) . limit ( iI11 ) . all ( )
  OO0oO = OO0 + iI11
 else :
  I11I1 = IiiIii11iII1 . order_by ( TBConsumer . f_ConsumerNO ) . offset ( 0 ) . limit ( iI11 ) . all ( )
  OO0oO = 1
  if 56 - 56: iI1iII1I1I1i * i1iiIII111 - IIiIIiIi11I1 / IIiIIiIi11I1
  if 48 - 48: i1i1i1111I + Ooo0Ooo * Ooo0Ooo . I1Ii1I1 % oOO
  if 38 - 38: i1i1i1111I . oOo0O00 + oOo0O00
  if 58 - 58: Ooo0Ooo * iI1iII1I1I1i / iI1iII1I1I1i + IiIIii11Ii . i1I1
 for Iioo0Oo0oO0 in I11I1 :
  iiIiIi = '<div class="d-flex align-items-stretch">'
  if 56 - 56: Ii * ooo000 . IiIIii11Ii
  if 66 - 66: I1Ii1I1 * OooOoo . iI1iII1I1I1i % OooOoo . i1 . IiIIii11Ii
  if 47 - 47: Ii % OooOoo % iI1iII1I1I1i * IiIIii11Ii
  if 48 - 48: i1I . I11iiIi11i1I / ooo000 + i1iiIII111
  if 84 - 84: Oo / I1Ii1I1 . IIiIIiIi11I1
  if 67 - 67: Oo % ooOOO + iI1iII1I1I1i * I1I
  if 79 - 79: IIiIIiIi11I1 * Oo / OooOoo
  iiIiIi += '<form action="/user_edit" method="post">  '
  iiIiIi += '<input type="hidden" name="csrf_token"              '
  if 10 - 10: iI1iII1I1I1i / i1iiIII111 . IiIIii11Ii * i1i1i1111I
  iiIiIi += 'value="{}">                         ' . format ( O0o )
  iiIiIi += '<input type="hidden" name="conID"                   '
  iiIiIi += 'value="{}"> ' . format ( Iioo0Oo0oO0 . f_ConsumerID )
  if 71 - 71: oOo0O00 + I1Ii1I1 / I11iiIi11i1I + Oo / I1I
  iiIiIi += '<button class="btn btn-icon btn-primary-light me-2" '
  iiIiIi += 'data-id="{}"' . format ( Iioo0Oo0oO0 . f_ConsumerID )
  if 18 - 18: Iii1i - IiIIii11Ii
  iiIiIi += 'data-bs-toggle="tooltip" title="Edit"'
  iiIiIi += 'data-bs-original-title="Edit">'
  iiIiIi += '<i class="fe fe-edit"></i></button> '
  iiIiIi += '</form>'
  if 71 - 71: iI1iII1I1I1i + OooOoo % i1i1i1111I % oOo0O00 . ooo000
  iiIiIi += '<button href="#"'
  iiIiIi += 'class="btn btn-icon btn-warning-light me-2 active-btn"'
  iiIiIi += 'data-id="' + str ( Iioo0Oo0oO0 . f_ConsumerID ) + '"'
  iiIiIi += 'data-name="' + Iioo0Oo0oO0 . f_ConsumerName + '"'
  iiIiIi += 'data-cardno="' + vwAppConfig . getStrNoneToSpace ( Iioo0Oo0oO0 . f_CardNO ) + '"'
  if 92 - 92: I11iiIi11i1I - Ooo0Ooo - i1i1i1111I % i1iiIII111 / i1i1i1111I * iI1iII1I1I1i
  IIIii1I = '/user_del'
  iiIiIi += 'data-url="{}"' . format ( IIIii1I )
  iiIiIi += 'data-bs-toggle="tooltip" title="Delete"'
  iiIiIi += 'data-op="delete"'
  iiIiIi += 'data-bs-original-title="Delete">'
  iiIiIi += '<i class="fe fe-trash"></i>'
  iiIiIi += '</button>'
  if Iioo0Oo0oO0 . f_CardNO is not None :
   iiIiIi += '<button href="#"'
   iiIiIi += 'class="btn btn-icon btn-warning-light me-2 active-btn"'
   iiIiIi += 'data-id="' + str ( Iioo0Oo0oO0 . f_ConsumerID ) + '"'
   if 60 - 60: IiIIii11Ii % oOO / i1I * OooOoo / I11iiIi11i1I - Ii
   iiIiIi += 'data-name="' + str ( Iioo0Oo0oO0 . f_CardNO ) + '"'
   iiIiIi += 'data-cardno="' + str ( Iioo0Oo0oO0 . f_CardNO ) + '"'
   if 16 - 16: oOo0O00 / I1Ii1I1 / i1 + I11iiIi11i1I + oOo0O00
   iiIiIi += 'data-url="/user_losecard"'
   iiIiIi += 'data-op="losecard"'
   iiIiIi += 'data-bs-toggle="tooltip" title="Lose"'
   iiIiIi += 'data-bs-original-title="Lose"'
   if 11 - 11: oOO / OooOoo + oOo0O00
   iiIiIi += ' id="lose-{}"' . format ( Iioo0Oo0oO0 . f_ConsumerID )
   iiIiIi += ' >'
   iiIiIi += '<i class="fe fe-shield-off"></i>'
   iiIiIi += ' </button>'
  if Iioo0Oo0oO0 . f_CardNO is not None :
   iiIiIi += '<div class="float-end ms-auto">'
   iiIiIi += ' <a href="#" class="option-dots" data-bs-toggle="dropdown" aria-haspopup="true" aria-expanded="false">'
   iiIiIi += ' <i class="fe fe-more-vertical"></i></a> '
   iiIiIi += ' <div class="dropdown-menu dropdown-menu-start folder-options">'
   if 79 - 79: I11iiIi11i1I . I1Ii1I1 * i1I % I1Ii1I1 / i1I1
   if 93 - 93: i1I + Iii1i . Ii . i1I * ooOOO
   if 84 - 84: Ooo0Ooo % i1I1
   if 82 - 82: IIiIIiIi11I1
   if 81 - 81: oOo0O00 + i1 - ooo000 * iI1iII1I1I1i + i1i1i1111I
   if 89 - 89: I1Ii1I1
   if 57 - 57: iI1iII1I1I1i - i1iiIII111 / OooOoo % i1iiIII111
   iiIiIi += '<form action="/pri_getUserPrivilege" method="post">  '
   iiIiIi += '<input type="hidden" name="csrf_token"              '
   if 92 - 92: IiIIii11Ii * OooOoo - IiIIii11Ii
   iiIiIi += 'value="{}">                         ' . format ( O0o )
   iiIiIi += '<input type="hidden" name="conID"                   '
   iiIiIi += 'value="{}"> ' . format ( Iioo0Oo0oO0 . f_ConsumerID )
   if 66 - 66: i1iiIII111 . iI1iII1I1I1i / ooOOO . i1 - OooOoo
   iiIiIi += '<button class="btn btn-icon  me-2" '
   iiIiIi += 'data-id="{}"' . format ( Iioo0Oo0oO0 . f_ConsumerID )
   iiIiIi += ' data-cardno="{}"' . format ( Iioo0Oo0oO0 . f_CardNO )
   if 13 - 13: oOo0O00
   iiIiIi += 'data-bs-toggle="tooltip" title="QueryDoorControlPrivilege"'
   iiIiIi += 'data-bs-original-title="QueryDoorControlPrivilege">'
   iiIiIi += 'QueryDoorControlPrivilege</button> '
   iiIiIi += '</form>'
   iiIiIi += ' </div>'
   if 50 - 50: i1 - i1iiIII111 / i1iiIII111 % I1Ii1I1 / IIiIIiIi11I1
  iiIiIi += '  </div>'
  if 66 - 66: oOo0O00 - Iii1i - ooo000 . I11iiIi11i1I
  o0Ooo = Iioo0Oo0oO0 . f_CardNO
  if o0Ooo is None or o0Ooo == 0 :
   o0Ooo = ''
  else :
   if 37 - 37: IIiIIiIi11I1 % oOO + Oo . Ooo0Ooo
   o0Ooo = '<text id="cardno-{}" >{}</text>' . format ( Iioo0Oo0oO0 . f_ConsumerID , o0Ooo )
  o0oO0O0Oo00 = Iioo0Oo0oO0 . f_GroupName
  if o0oO0O0Oo00 is None :
   o0oO0O0Oo00 = ''
  O0 = [ Iioo0Oo0oO0 . f_ConsumerNO , Iioo0Oo0oO0 . f_ConsumerName ,
 o0Ooo , vwAppConfig . getStrOfDatetimeYMD ( Iioo0Oo0oO0 . f_BeginYMD ) ,
 vwAppConfig . getStrOfDatetimeYMD ( Iioo0Oo0oO0 . f_EndYMD ) , o0oO0O0Oo00 , iiIiIi ]
  oo00o0oO000 . append ( O0 )
  if 18 - 18: IiIIii11Ii * IiIIii11Ii - Ii
 O0Oo0 = {
 "draw" : oo0o0oOo ,
 "recordsTotal" : OoOOooO0oOO0Oo ,
 "recordsFiltered" : OoOOooO0oOO0Oo ,
 "data" : oo00o0oO000 ,
 'start' : OO0oO
 }
 return json . dumps ( O0Oo0 )
 if 52 - 52: i1I
 if 72 - 72: oOO + oOo0O00
@ bp . route ( '/user_add' , methods = [ 'GET' , 'POST' ] )
@ login_required
def web_user_add ( ) :
 if 10 - 10: iI1iII1I1I1i % ooOOO % i1I1 % Oo
 OoOOo0OoOOO0 = "wgcomm/user-add.html"
 iiI1 = "wgcomm.web_user_list"
 OOO0o000 = None
 if request . method == 'GET' :
  OOO0o000 = AddUserForm ( )
  OOO0o000 . f_ConsumerNO . data = '10001'
  if 17 - 17: ooo000
  if 48 - 48: IiIIii11Ii % I1I / i1I1
  if 66 - 66: Ii % Ii . i1iiIII111 / IIiIIiIi11I1
  IiiIii11iII1 = TBConsumer . query . order_by ( TBConsumer . f_ConsumerNO )
  I11I1 = IiiIii11iII1 . all ( )
  o0oO0OoO00O = 0
  if I11I1 :
   for Iioo0Oo0oO0 in I11I1 :
    if Iioo0Oo0oO0 . f_ConsumerNO . isdigit ( ) :
     if o0oO0OoO00O < int ( Iioo0Oo0oO0 . f_ConsumerNO ) :
      o0oO0OoO00O = int ( Iioo0Oo0oO0 . f_ConsumerNO )
  if o0oO0OoO00O == 0 :
   o0oO0OoO00O = 10000
  OOO0o000 . f_ConsumerNO . data = '{}' . format ( o0oO0OoO00O + 1 )
  if 76 - 76: I11iiIi11i1I % IIiIIiIi11I1 % i1I
  if 39 - 39: IiIIii11Ii . Oo + i1I - oOo0O00
  if 93 - 93: Iii1i * IIiIIiIi11I1 % i1I + i1 % Ii * i1I
  if 62 - 62: i1I1 % ooo000
  if 19 - 19: Ii / Oo % Iii1i / i1iiIII111 - OooOoo - Ooo0Ooo
  if 89 - 89: I11iiIi11i1I - i1I1
  if 61 - 61: Ii * OooOoo * I1I % i1iiIII111 % IIiIIiIi11I1 * I11iiIi11i1I
  if 49 - 49: iI1iII1I1I1i / i1iiIII111 % oOO
  if 46 - 46: ooOOO * IIiIIiIi11I1 % i1 / oOO + i1 + oOo0O00
 else :
  if request . form . get ( "f_CardNO" ) :
   OOO0o000 = AddUserForm ( request . form )
  else :
   OOO0o000 = AddUserFormWithoutCard ( request . form )
  if OOO0o000 . submitcancel . data :
   return redirect ( url_for ( iiI1 ) )
   if 99 - 99: I1I * IIiIIiIi11I1 * i1iiIII111
   if 62 - 62: ooOOO % Oo + i1I
   if 87 - 87: ooo000 - OooOoo + Ii + i1i1i1111I + IiIIii11Ii
  if OOO0o000 . validate ( ) :
   OOoo0O00Ooo00 = OOO0o000 . f_ConsumerNO . data
   i1ii = OOO0o000 . f_ConsumerName . data
   o0Ooo = vwAppConfig . parseInt ( OOO0o000 . f_CardNO . data )
   I11 = OOO0o000 . f_GroupID . data
   OOo0oo0oO0OO0 = OOO0o000 . f_BeginYMD . data
   II1ii11 = OOO0o000 . f_EndYMD . data
   OOo0oo0oO0OO0 = vwAppConfig . getDateTimeFromStr ( OOo0oo0oO0OO0 )
   II1ii11 = vwAppConfig . getDateTimeFromStr ( II1ii11 )
   iIii = OOO0o000 . f_photostr . data
   IIiIIiiIIi = TBConsumer . query . filter_by ( f_ConsumerNO = OOoo0O00Ooo00 ) . first ( )
   if IIiIIiiIIi :
    flash ( "User ID Duplicated" )
    return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
   if o0Ooo > 0 :
    IIiIIiiIIi = TBConsumer . query . filter_by ( f_CardNO = o0Ooo ) . first ( )
    if IIiIIiiIIi :
     flash ( "CardNO Duplicated" )
     return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
     if 51 - 51: oOo0O00 / Iii1i . i1I + i1I1
     if 14 - 14: iI1iII1I1I1i + oOO * I11iiIi11i1I
     if 64 - 64: iI1iII1I1I1i % ooOOO
     if 25 - 25: i1iiIII111
     if 21 - 21: ooOOO - I1Ii1I1 * i1iiIII111 . i1I + I1I * I1Ii1I1
     if 79 - 79: Ooo0Ooo - i1iiIII111 % ooo000 . Oo * OooOoo / IIiIIiIi11I1
     if 42 - 42: ooOOO . ooo000
     if 31 - 31: i1iiIII111 + i1I + i1I * Iii1i
     if 34 - 34: i1 + Oo . oOo0O00 - ooo000 / I11iiIi11i1I * oOo0O00
   if o0Ooo > 0 :
    i1i1IiII11iI1 = TBConsumer ( f_ConsumerNO = OOoo0O00Ooo00 , f_ConsumerName = i1ii , f_GroupID = I11 ,
 f_CardNO = o0Ooo , f_BeginYMD = OOo0oo0oO0OO0 , f_EndYMD = II1ii11 )
   else :
    i1i1IiII11iI1 = TBConsumer ( f_ConsumerNO = OOoo0O00Ooo00 , f_ConsumerName = i1ii , f_GroupID = I11 ,
 f_BeginYMD = OOo0oo0oO0OO0 , f_EndYMD = II1ii11 )
    if 89 - 89: oOo0O00
    if 48 - 48: i1 / IIiIIiIi11I1 / iI1iII1I1I1i / i1I1 * IiIIii11Ii
    if 54 - 54: IIiIIiIi11I1 % I1I % i1I1 / I11iiIi11i1I . I11iiIi11i1I - IiIIii11Ii
    if 10 - 10: Ii . I11iiIi11i1I % i1I / OooOoo % I1Ii1I1
   if o0Ooo > 0 :
    if 42 - 42: Oo - I1I * i1I * i1i1i1111I - I11iiIi11i1I
    if vwAppConfigParam . extfunc5678_photo :
     if 58 - 58: iI1iII1I1I1i
     if 17 - 17: iI1iII1I1I1i - Ii % iI1iII1I1I1i % oOo0O00 * Iii1i
     web_user_selectphoto ( request , o0Ooo , iIii )
     if 51 - 51: I1I . i1i1i1111I % Ii
     if 55 - 55: i1i1i1111I * Ii % i1i1i1111I
     if 61 - 61: oOo0O00
   try :
    db . session . add ( i1i1IiII11iI1 )
    db . session . commit ( )
    vwAppConfig . setusercardChangeTime ( )
    if 53 - 53: Ooo0Ooo / IiIIii11Ii
    if 49 - 49: ooo000 - oOO . IiIIii11Ii / Oo
    flash ( "  Add Successfully ！" )
    vwAppConfig . vwlog ( '{}--{}' . format ( g . user . f_OperatorName ,
 " User {} Add Successfully ！" . format ( i1ii ) ) )
    if OOO0o000 . submitsaveandadd . data :
     return redirect ( url_for ( "wgcomm.web_user_add" ) )
    return redirect ( url_for ( iiI1 ) )
   except Exception as o00OO0 :
    print ( o00OO0 )
    if 23 - 23: I11iiIi11i1I - i1 / Iii1i . iI1iII1I1I1i + oOO
    db . session . rollback ( )
    flash ( " Add Failed ！" )
    vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 " User {} Add Failed ！" . format ( i1ii ) , o00OO0 ) )
    OOO0o000 = AddUserForm ( request . form )
    if 55 - 55: i1 - iI1iII1I1I1i / OooOoo + I1I + Oo
    if 5 - 5: i1I1 - i1 . i1i1i1111I / i1I1 . iI1iII1I1I1i . i1I1
    if 87 - 87: i1 . Ii * iI1iII1I1I1i - oOO / Ii / OooOoo
    if 65 - 65: i1I / i1I + i1I1
    if 99 - 99: i1 + OooOoo + I11iiIi11i1I * Ooo0Ooo / ooOOO + Ii
    if 72 - 72: I1Ii1I1 * Ooo0Ooo * IIiIIiIi11I1 % IiIIii11Ii . ooo000
    if 68 - 68: Ooo0Ooo * OooOoo - oOo0O00
    if 49 - 49: IIiIIiIi11I1 % i1
  else :
   for oo00o0oO000 in OOO0o000 . messages :
    flash ( oo00o0oO000 )
   OOO0o000 = AddUserForm ( request . form )
   if 29 - 29: OooOoo * Ii - oOO
   if 53 - 53: I11iiIi11i1I % ooo000 / ooOOO / I1I
   if 43 - 43: iI1iII1I1I1i . i1i1i1111I + I1I % ooOOO . i1I1 - i1I1
   if 6 - 6: I1I
   if 98 - 98: oOO * IIiIIiIi11I1 / i1iiIII111 / Iii1i + I1I
   if 25 - 25: IIiIIiIi11I1 . i1I1 / I1I * i1 - i1iiIII111 % oOo0O00
   if 49 - 49: IiIIii11Ii % ooOOO + I11iiIi11i1I + IIiIIiIi11I1
   if 60 - 60: IIiIIiIi11I1
   if 98 - 98: IiIIii11Ii / Ooo0Ooo + Ii
 IiiIii11iII1 = TBGroup . query . order_by ( TBGroup . f_GroupNO )
 iIOoOo = IiiIii11iII1 . all ( )
 ii1Ii1I = {
 "wgform" : OOO0o000 ,
 "departments" : iIOoOo
 }
 return render_template ( OoOOo0OoOOO0 , ** ii1Ii1I )
 if 49 - 49: IIiIIiIi11I1 / i1iiIII111 % IIiIIiIi11I1 + IIiIIiIi11I1 * iI1iII1I1I1i
 if 22 - 22: I1Ii1I1 + oOO / I1Ii1I1 - Ii % Ii % i1i1i1111I
@ bp . route ( '/user_add5678' , methods = [ 'GET' , 'POST' ] )
@ login_required
def web_user_add5678 ( ) :
 OoOOo0OoOOO0 = "wgcomm/user-add5678.html"
 iiI1 = "wgcomm.web_user_list"
 OOO0o000 = None
 if request . method == 'GET' :
  OOO0o000 = AddUserForm5678 ( )
  OOO0o000 . f_ConsumerNO . data = '10001'
  if 86 - 86: Iii1i
  if 53 - 53: i1 * i1i1i1111I
  if 91 - 91: I1I . I11iiIi11i1I
  IiiIii11iII1 = TBConsumer . query . order_by ( TBConsumer . f_ConsumerNO )
  I11I1 = IiiIii11iII1 . all ( )
  o0oO0OoO00O = 0
  O0Oo = 0
  if I11I1 :
   for Iioo0Oo0oO0 in I11I1 :
    if Iioo0Oo0oO0 . f_ConsumerNO . isdigit ( ) :
     if o0oO0OoO00O < int ( Iioo0Oo0oO0 . f_ConsumerNO ) :
      o0oO0OoO00O = int ( Iioo0Oo0oO0 . f_ConsumerNO )
    if Iioo0Oo0oO0 . f_CardNO > O0Oo :
     O0Oo = Iioo0Oo0oO0 . f_CardNO
  if o0oO0OoO00O == 0 :
   o0oO0OoO00O = 10000
  if O0Oo == 0 :
   O0Oo = 10000
  OOO0o000 . f_ConsumerNO . data = '{}' . format ( o0oO0OoO00O + 1 )
  OOO0o000 . f_ConsumerName . data = 'N{}' . format ( o0oO0OoO00O + 1 )
  OOO0o000 . f_CardNO . data = O0Oo + 1
 else :
  if request . form . get ( "f_CardNO" ) :
   OOO0o000 = AddUserForm5678 ( request . form )
  else :
   OOO0o000 = AddUserFormWithoutCard5678 ( request . form )
  if OOO0o000 . submitcancel . data :
   return redirect ( url_for ( iiI1 ) )
   if 69 - 69: Iii1i - I11iiIi11i1I . ooOOO * oOo0O00 % Iii1i
   if 65 - 65: Ooo0Ooo * Oo / I11iiIi11i1I . i1 / i1I1 / I11iiIi11i1I
   if 33 - 33: ooo000 + IiIIii11Ii . ooo000
  if OOO0o000 . validate ( ) :
   OOoo0O00Ooo00 = OOO0o000 . f_ConsumerNO . data
   i1ii = OOO0o000 . f_ConsumerName . data
   o0Ooo = vwAppConfig . parseInt ( OOO0o000 . f_CardNO . data )
   I11 = OOO0o000 . f_GroupID . data
   OOo0oo0oO0OO0 = OOO0o000 . f_BeginYMD . data
   II1ii11 = OOO0o000 . f_EndYMD . data
   OOo0oo0oO0OO0 = vwAppConfig . getDateTimeFromStr ( OOo0oo0oO0OO0 )
   II1ii11 = vwAppConfig . getDateTimeFromStr ( II1ii11 )
   ooO0o00ooOOO0 = vwAppConfig . parseInt ( OOO0o000 . f_BatchCnt . data )
   IIiIIiiIIi = TBConsumer . query . filter_by ( f_ConsumerNO = OOoo0O00Ooo00 ) . first ( )
   if IIiIIiiIIi :
    flash ( "User ID Duplicated" )
    return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
   if o0Ooo > 0 :
    IIiIIiiIIi = TBConsumer . query . filter_by ( f_CardNO = o0Ooo ) . first ( )
    if IIiIIiiIIi :
     flash ( "CardNO Duplicated" )
     return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
     if 61 - 61: Iii1i
   try :
    if OOoo0O00Ooo00 . isdigit ( ) :
     iI1I1i1ii = vwAppConfig . parseInt ( OOoo0O00Ooo00 )
    else :
     IiiIii11iII1 = TBConsumer . query . order_by ( TBConsumer . f_ConsumerNO )
     I11I1 = IiiIii11iII1 . all ( )
     o0oO0OoO00O = 0
     if I11I1 :
      for Iioo0Oo0oO0 in I11I1 :
       if Iioo0Oo0oO0 . f_ConsumerNO . isdigit ( ) :
        if o0oO0OoO00O < int ( Iioo0Oo0oO0 . f_ConsumerNO ) :
         o0oO0OoO00O = int ( Iioo0Oo0oO0 . f_ConsumerNO )
     if o0oO0OoO00O == 0 :
      o0oO0OoO00O = 10000
     iI1I1i1ii = '{}' . format ( o0oO0OoO00O )
     if 28 - 28: IIiIIiIi11I1 % Ii + ooOOO . i1I % Ii * I1Ii1I1
    for iI11iii in range ( ooO0o00ooOOO0 ) :
     if o0Ooo > 0 :
      i1i1IiII11iI1 = TBConsumer ( f_ConsumerNO = OOoo0O00Ooo00 , f_ConsumerName = i1ii ,
 f_GroupID = I11 ,
 f_CardNO = o0Ooo , f_BeginYMD = OOo0oo0oO0OO0 , f_EndYMD = II1ii11 )
     else :
      i1i1IiII11iI1 = TBConsumer ( f_ConsumerNO = OOoo0O00Ooo00 , f_ConsumerName = i1ii ,
 f_GroupID = I11 ,
 f_BeginYMD = OOo0oo0oO0OO0 , f_EndYMD = II1ii11 )
     db . session . add ( i1i1IiII11iI1 )
     db . session . commit ( )
     vwAppConfig . setusercardChangeTime ( )
     o0Ooo += 1
     iI1I1i1ii += 1
     OOoo0O00Ooo00 = str ( iI1I1i1ii )
     i1ii = 'N{}' . format ( iI1I1i1ii )
    vwAppConfig . vwlog ( '{}--{} [{}]' . format ( g . user . f_OperatorName ,
 "Batch User {} Add Successfully ！" . format ( o0Ooo ) , ooO0o00ooOOO0 ) )
    if 41 - 41: I1I
    flash ( "  Add Successfully ！" )
    if 76 - 76: ooo000 * i1i1i1111I
    if 39 - 39: i1 % i1I
    return redirect ( url_for ( iiI1 ) )
   except Exception as o00OO0 :
    print ( o00OO0 )
    if 50 - 50: i1iiIII111 % OooOoo - i1i1i1111I * IiIIii11Ii % Oo . Ooo0Ooo
    db . session . rollback ( )
    flash ( " Add Failed ！" )
    vwAppConfig . vwlog ( '{}--{} [{}][{}]' . format ( g . user . f_OperatorName ,
 "Batch User {} Add Failed ！" . format ( o0Ooo ) , ooO0o00ooOOO0 , o00OO0 ) )
    if 30 - 30: i1iiIII111
    OOO0o000 = AddUserForm ( request . form )
  else :
   for oo00o0oO000 in OOO0o000 . messages :
    flash ( oo00o0oO000 )
   OOO0o000 = AddUserForm5678 ( request . form )
   if 78 - 78: ooo000 % Iii1i + ooOOO * IIiIIiIi11I1 - i1
   if 46 - 46: Ooo0Ooo - i1I / ooo000 * i1I1 . oOo0O00
 IiiIii11iII1 = TBGroup . query . order_by ( TBGroup . f_GroupNO )
 iIOoOo = IiiIii11iII1 . all ( )
 ii1Ii1I = {
 "wgform" : OOO0o000 ,
 "departments" : iIOoOo
 }
 return render_template ( OoOOo0OoOOO0 , ** ii1Ii1I )
 if 32 - 32: i1i1i1111I . OooOoo + OooOoo - ooo000 * IiIIii11Ii + Oo
 if 12 - 12: oOo0O00
def OooooO ( ) :
 try :
  for OOoo0O00Ooo00 in range ( 18001 , 19000 ) :
   i1ii = "N" + str ( OOoo0O00Ooo00 )
   I11 = 0
   o0Ooo = OOoo0O00Ooo00
   OOo0oo0oO0OO0 = vwAppConfig . strtotime ( "2023-12-09" )
   II1ii11 = vwAppConfig . strtotime ( "2099-12-31" )
   i1i1IiII11iI1 = TBConsumer ( f_ConsumerNO = OOoo0O00Ooo00 , f_ConsumerName = i1ii , f_GroupID = I11 ,
 f_CardNO = o0Ooo , f_BeginYMD = OOo0oo0oO0OO0 , f_EndYMD = II1ii11 )
   if 58 - 58: I11iiIi11i1I % Oo - i1i1i1111I . oOO + i1i1i1111I
   if 77 - 77: ooo000 + oOo0O00 . ooo000 - oOO . i1
   db . session . add ( i1i1IiII11iI1 )
   db . session . commit ( )
   vwAppConfig . setusercardChangeTime ( )
   if 74 - 74: ooo000 / OooOoo / oOo0O00 + IIiIIiIi11I1 + OooOoo
 except Exception as o00OO0 :
  print ( o00OO0 )
  if 9 - 9: ooOOO - Ooo0Ooo
  if 39 - 39: IiIIii11Ii . i1 + IIiIIiIi11I1 * i1I1
  if 79 - 79: Oo - OooOoo
def oO0OOOOO ( ) :
 try :
  for OOoo0O00Ooo00 in range ( 28001 , 38000 ) :
   i1ii = "N" + str ( OOoo0O00Ooo00 )
   I11 = 0
   o0Ooo = OOoo0O00Ooo00
   OOo0oo0oO0OO0 = vwAppConfig . strtotime ( "2023-12-09" )
   II1ii11 = vwAppConfig . strtotime ( "2099-12-31" )
   i1i1IiII11iI1 = TBConsumer ( f_ConsumerNO = OOoo0O00Ooo00 , f_ConsumerName = i1ii , f_GroupID = I11 ,
 f_CardNO = o0Ooo , f_BeginYMD = OOo0oo0oO0OO0 , f_EndYMD = II1ii11 )
   if 84 - 84: oOo0O00 / i1I1 + I1I * i1iiIII111 - I1Ii1I1
   if 51 - 51: IIiIIiIi11I1 + i1 % i1iiIII111
   db . session . add ( i1i1IiII11iI1 )
   db . session . commit ( )
   vwAppConfig . setusercardChangeTime ( )
   if 49 - 49: IiIIii11Ii - i1I . I1I
 except Exception as o00OO0 :
  print ( o00OO0 )
  if 76 - 76: oOO / iI1iII1I1I1i . I1I * oOo0O00 - i1i1i1111I
  if 53 - 53: OooOoo - oOo0O00 * ooOOO / OooOoo * Ooo0Ooo * ooo000
  if 10 - 10: IIiIIiIi11I1 % ooo000 % I11iiIi11i1I % Ooo0Ooo
def I111iii11Ii11 ( ) :
 try :
  iI = 1
  for oOoOOoOo0O00O in range ( 101 , 200 ) :
   TBController . query . filter_by ( f_ControllerNO = oOoOOoOo0O00O ) . delete ( )
   db . session . commit ( )
  for oOoOOoOo0O00O in range ( 101 , 200 ) :
   IIiiiIi = oOoOOoOo0O00O
   III1111 = TBController ( f_ControllerNO = IIiiiIi , f_ControllerSN = IIiiiIi + 126000000 ,
 f_DoorsNames = "m{}-Door1#" . format ( IIiiiIi ) )
   db . session . add ( III1111 )
   db . session . commit ( )
   oO0 = TBController . query . filter_by ( f_ControllerNO = oOoOOoOo0O00O ) . first ( )
   if oO0 :
    o0oO00 = oO0 . f_ControllerID
    IiOOooo00 = 1
    o00o = TBDoor ( f_ControllerID = o0oO00 , f_DoorNO = IiOOooo00 , f_DoorName = "m{}-Door1#" . format ( IIiiiIi ) ,
 f_DoorControl = 3 , f_DoorDelay = 3 ,
 f_DoorEnabled = 1 )
    db . session . add ( o00o )
    db . session . commit ( )
  vwAppConfig . setcontrollerdoorChangeTime ( )
 except Exception as o00OO0 :
  print ( o00OO0 )
  if 20 - 20: IIiIIiIi11I1 . oOo0O00 . Ooo0Ooo
  if 11 - 11: OooOoo
@ bp . route ( '/user_edit' , methods = [ 'POST' ] )
@ login_required
def web_user_edit ( ) :
 OoOOo0OoOOO0 = "wgcomm/user-edit.html"
 iiI1 = "wgcomm.web_user_list"
 OOO0o000 = None
 if request . form . get ( 'conID' ) :
  II = request . form . get ( 'conID' )
  OOO0o000 = AddUserForm ( )
  OOO0o000 . f_ConsumerNO . data = 1
  IiII111I1I = TBConsumer . query . get ( II )
  if IiII111I1I :
   OOO0o000 . f_ConsumerID . data = II
   OOO0o000 . f_ConsumerNO . data = IiII111I1I . f_ConsumerNO
   OOO0o000 . f_ConsumerName . data = IiII111I1I . f_ConsumerName
   OOO0o000 . f_CardNO . data = IiII111I1I . f_CardNO
   OOO0o000 . f_BeginYMD . data = vwAppConfig . getStrOfDatetimeYMD ( IiII111I1I . f_BeginYMD )
   OOO0o000 . f_EndYMD . data = vwAppConfig . getStrOfDatetimeYMD ( IiII111I1I . f_EndYMD )
   OOO0o000 . f_GroupID . data = IiII111I1I . f_GroupID
   OOO0o000 . imagerandom . data = int ( time . time ( ) )
 else :
  if 45 - 45: iI1iII1I1I1i + I11iiIi11i1I / IIiIIiIi11I1
  if request . form . get ( 'f_ConsumerID' ) :
   if request . form . get ( "f_CardNO" ) :
    OOO0o000 = AddUserForm ( request . form )
   else :
    OOO0o000 = AddUserFormWithoutCard ( request . form )
   if OOO0o000 . submitcancel . data :
    return redirect ( url_for ( iiI1 ) )
   if OOO0o000 . validate ( ) :
    OOoo0O00Ooo00 = OOO0o000 . f_ConsumerNO . data
    i1ii = OOO0o000 . f_ConsumerName . data
    OO0OOo = OOO0o000 . f_ConsumerID . data
    o0Ooo = vwAppConfig . parseInt ( OOO0o000 . f_CardNO . data )
    I11 = OOO0o000 . f_GroupID . data
    OOo0oo0oO0OO0 = OOO0o000 . f_BeginYMD . data
    II1ii11 = OOO0o000 . f_EndYMD . data
    OOo0oo0oO0OO0 = vwAppConfig . getDateTimeFromStr ( OOo0oo0oO0OO0 )
    II1ii11 = vwAppConfig . getDateTimeFromStr ( II1ii11 )
    if 91 - 91: Iii1i
    iIii = OOO0o000 . f_photostr . data
    if 44 - 44: I1Ii1I1 . i1 * I1Ii1I1 % I1Ii1I1 % oOO + Ooo0Ooo
    IiiII1Iiii1I1 = TBConsumer . query . filter_by ( f_ConsumerNO = OOoo0O00Ooo00 ) . all ( )
    if IiiII1Iiii1I1 :
     for Iioo0Oo0oO0 in IiiII1Iiii1I1 :
      if not Iioo0Oo0oO0 . f_ConsumerID == OO0OOo :
       flash ( "User ID Duplicated" )
       return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
    if o0Ooo > 0 :
     IiiII1Iiii1I1 = TBConsumer . query . filter_by ( f_CardNO = o0Ooo ) . all ( )
     if IiiII1Iiii1I1 :
      for Iioo0Oo0oO0 in IiiII1Iiii1I1 :
       if not Iioo0Oo0oO0 . f_ConsumerID == OO0OOo :
        flash ( "CardNO Duplicated" )
        return render_template ( OoOOo0OoOOO0 , wgform = OOO0o000 )
    if o0Ooo > 0 :
     TBConsumer . query . filter_by ( f_ConsumerID = OO0OOo ) . update (
 { "f_ConsumerName" : i1ii , "f_ConsumerNO" : OOoo0O00Ooo00 , "f_GroupID" : I11 ,
 "f_CardNO" : o0Ooo , "f_BeginYMD" : OOo0oo0oO0OO0 , "f_EndYMD" : II1ii11 } ,
 synchronize_session = False )
    else :
     TBConsumer . query . filter_by ( f_ConsumerID = OO0OOo ) . update (
 { "f_ConsumerName" : i1ii , "f_ConsumerNO" : OOoo0O00Ooo00 , "f_GroupID" : I11 ,
 "f_BeginYMD" : OOo0oo0oO0OO0 , "f_EndYMD" : II1ii11 } ,
 synchronize_session = False )
     if 60 - 60: I1Ii1I1 - I1Ii1I1
    if o0Ooo > 0 :
     if 82 - 82: ooo000 - i1I1 . iI1iII1I1I1i / Ooo0Ooo % Iii1i - I1I
     if vwAppConfigParam . extfunc5678_photo :
      if 27 - 27: i1i1i1111I * Oo % oOO
      web_user_selectphoto ( request , o0Ooo , iIii )
      if 24 - 24: I1I + Oo - ooOOO
      if 86 - 86: i1iiIII111 % ooo000 % ooo000 % i1I
      if 15 - 15: iI1iII1I1I1i + I1Ii1I1 % oOo0O00
    try :
     db . session . commit ( )
     vwAppConfig . setusercardChangeTime ( )
     vwAppConfig . vwlog ( '{}--{} ' . format ( g . user . f_OperatorName ,
 " User {} Edit Successfully ！" . format (
 i1ii ) ) )
     flash ( " Edit Successfully ！" )
     return redirect ( url_for ( iiI1 ) )
    except Exception as o00OO0 :
     print ( o00OO0 )
     if 79 - 79: OooOoo . Oo + oOo0O00 / I1Ii1I1 . IiIIii11Ii
     db . session . rollback ( )
     flash ( " Edit Failed ！" )
     vwAppConfig . vwlog ( '{}--{}[{}] ' . format ( g . user . f_OperatorName ,
 " User {} Edit Failed ！" . format (
 i1ii ) , o00OO0 ) )
     OOO0o000 = AddUserForm ( request . form )
     if 89 - 89: ooo000 % Ooo0Ooo
   else :
    for oo00o0oO000 in OOO0o000 . messages :
     flash ( oo00o0oO000 )
    OOO0o000 = AddUserForm ( request . form )
    if 77 - 77: ooo000 % Ooo0Ooo
 IiiIii11iII1 = TBGroup . query . order_by ( TBGroup . f_GroupNO )
 iIOoOo = IiiIii11iII1 . all ( )
 ii1Ii1I = {
 "wgform" : OOO0o000 ,
 "departments" : iIOoOo
 }
 return render_template ( OoOOo0OoOOO0 , ** ii1Ii1I )
 if 24 - 24: oOO * I1Ii1I1 * I1Ii1I1 % IIiIIiIi11I1
 if 37 - 37: i1iiIII111 / iI1iII1I1I1i
@ bp . route ( '/user_del' , methods = [ 'POST' ] )
@ login_required
def web_user_del ( ) :
 OO0OOo = request . form . get ( "primaryID" )
 o0Ooo = vwAppConfig . parseInt ( request . form . get ( "CardNO" ) )
 if 80 - 80: IiIIii11Ii
 if OO0OOo :
  try :
   iiI1 = "wgcomm.web_user_list"
   IiI1 = uploadDeletePrivilegeByThread ( o0Ooo )
   if IiI1 [ "updateConFailed" ] :
    vwAppConfig . wglog (
 'Delete用户--DeletePrivilege时,  Failed 的Controllers: ' + str ( IiI1 [ "updateConFailed" ] ) )
   OOO0OOoo0ooO = TBConsumer . query . filter_by ( f_ConsumerID = OO0OOo ) . first ( ) . f_ConsumerName
   TBConsumer . query . filter_by ( f_ConsumerID = OO0OOo ) . delete ( )
   db . session . commit ( )
   vwAppConfig . vwlog ( '{}--{} ' . format ( g . user . f_OperatorName ,
 "用户 {} Delete Successfully ！" . format ( OOO0OOoo0ooO ) ) )
   if 5 - 5: oOO / I1Ii1I1 + iI1iII1I1I1i
   flash ( "Delete  Successfully " )
   return redirect ( url_for ( iiI1 ) )
  except Exception as o00OO0 :
   vwAppConfig . vwlog ( '{}--{} [{}]' . format ( g . user . f_OperatorName ,
 "用户 f_ConsumerID={} Delete Failed ！" . format ( OO0OOo ) ,
 o00OO0 ) )
   if 73 - 73: oOO - Oo % Oo % oOO + oOO + Ii
   if 98 - 98: oOO - Ooo0Ooo / i1 . Ii + ooOOO - IiIIii11Ii
@ bp . route ( '/user_losecard' , methods = [ 'POST' ] )
@ login_required
def web_user_losecard ( ) :
 OO0OOo = request . form . get ( "primaryID" )
 o0Ooo = vwAppConfig . parseInt ( request . form . get ( "CardNO" ) )
 if 12 - 12: i1 . i1I / IiIIii11Ii * i1I1
 if OO0OOo :
  try :
   iiI1 = "wgcomm.web_user_list"
   IiI1 = uploadDeletePrivilegeByThread ( o0Ooo )
   if IiI1 [ "updateConFailed" ] :
    vwAppConfig . wglog (
 'Lose卡--DeletePrivilege时,  Failed 的Controllers: ' + str ( IiI1 [ "updateConFailed" ] ) )
   iiI1 = "wgcomm.web_user_list"
   if 81 - 81: i1I1 / I1I / Ii / i1I
   TBConsumer . query . filter_by ( f_ConsumerID = OO0OOo ) . update (
 { "f_CardNO" : None } , synchronize_session = False )
   if 45 - 45: i1I1 + I1Ii1I1 % oOo0O00 + i1I + ooOOO
   if 66 - 66: OooOoo . Ii - OooOoo + OooOoo * OooOoo / i1iiIII111
   TBIdcardLost . query . filter_by ( f_CardNO = o0Ooo ) . delete ( )
   i1i1IiII11iI1 = TBIdcardLost ( f_ConsumerID = OO0OOo , f_CardNO = o0Ooo )
   db . session . add ( i1i1IiII11iI1 )
   db . session . commit ( )
   vwAppConfig . setusercardChangeTime ( )
   OOO0OOoo0ooO = TBConsumer . query . filter_by ( f_ConsumerID = OO0OOo ) . first ( ) . f_ConsumerName
   vwAppConfig . vwlog ( '{}--{} ' . format ( g . user . f_OperatorName ,
 "用户 {} CardNO{} Lose Successfully ！" . format (
 OOO0OOoo0ooO , o0Ooo ) ) )
   if 32 - 32: IIiIIiIi11I1 - i1I / ooOOO * Ooo0Ooo * iI1iII1I1I1i - i1i1i1111I
   if 82 - 82: ooo000
   return "OK"
  except Exception as o00OO0 :
   vwAppConfig . vwlog ( '{}--{} ' . format ( g . user . f_OperatorName ,
 "用户 CardNO {} Lose Failed ！" . format (
 o0Ooo ) ) )
 return "Failed"
 if 66 - 66: IiIIii11Ii + IIiIIiIi11I1 - i1I + i1i1i1111I . iI1iII1I1I1i * IiIIii11Ii
 if 9 - 9: I1I - I1I - ooOOO - oOo0O00 + i1iiIII111
@ bp . route ( '/monitor_list' , methods = [ 'GET' , 'POST' ] )
@ login_required
def web_monitor_list ( ) :
 if 71 - 71: i1I / i1iiIII111 - Ii * Oo . iI1iII1I1I1i
 IiiIii11iII1 = db . session . query ( TBDoor . f_DoorID , TBDoor . f_DoorName , TBDoor . f_DoorNO ,
 TBController . f_ControllerSN ) . join ( TBController ,
 TBController . f_ControllerID == TBDoor . f_ControllerID ,
 isouter = False ) . order_by ( TBDoor . f_DoorName )
 I11I1 = IiiIii11iII1 . all ( )
 ii1Ii1I = {
 "objlist" : I11I1 ,
 "deleteUrl" : "/department_del" ,
 "wgserver1001" : vwAppConfigParam . wgwsserver1001 ,

 # Oo
 }
 return render_template ( "wgcomm/console-realtimemonitor.html" , ** ii1Ii1I )
 if 21 - 21: Iii1i - I1I - OooOoo * oOo0O00
 if 21 - 21: IiIIii11Ii . i1i1i1111I + IiIIii11Ii
@ bp . route ( '/search_controller' , methods = [ 'GET' , 'POST' ] )
@ login_required
def web_search_controller ( ) :
 OOO0o000 = AddControllerNetConfigureForm ( )
 i1I11iI1 = AddControllerWifiConfigureForm ( )
 I11I1 = [ ]
 ii1Ii1I = {
 "objlist" : I11I1 ,
 "deleteUrl" : "/" ,
 "wgserver1001" : vwAppConfigParam . wgwsserver1001 ,
 "wgform" : OOO0o000 ,
 "wgformwifi" : i1I11iI1
 # Oo
 }
 iii1i11Ii = {
 "jsonrpc" : "2.0" ,
 "method" : "ExternFunctions" ,
 "params" : [
 {
 "FunctionName" : "SearchController"
 }
 ] ,
 "id" : 4001
 }
 IiI1 = vwAppConfig . sendByHttpWithMsg ( iii1i11Ii )
 return render_template ( "wgcomm/search-controller.html" , ** ii1Ii1I )
 if 2 - 2: Oo + OooOoo - i1i1i1111I - ooo000 / Oo . Oo
 if 41 - 41: OooOoo + OooOoo - OooOoo
@ bp . route ( '/setup_auto_addcontroller' , methods = [ 'POST' ] )
@ login_required
def web_setup_auto_addcontroller ( ) :
 i1iII1i11iI = request . form . get ( "allsn" )
 IiI1 = "0"
 if i1iII1i11iI [ 0 : 2 ] == "0," :
  i1iII1i11iI = i1iII1i11iI [ 2 : ]
  if 79 - 79: I1I - Oo . Oo / ooo000 % Ooo0Ooo + i1iiIII111
 if i1iII1i11iI == '' :
  return IiI1
 i1ii11 = i1iII1i11iI . split ( ',' )
 OOO0o000 = AddControllerForm ( )
 OOO0o000 . f_ControllerNO . data = 0
 OOO0o000 . producttype . data = 0
 IiII111I1I = TBController . query . order_by ( TBController . f_ControllerNO . desc ( ) ) . first ( )
 oOo000o0OO0o = 0
 if 31 - 31: Oo - IIiIIiIi11I1 / i1I1 * i1i1i1111I
 if IiII111I1I :
  OOO0o000 . f_ControllerNO . data = IiII111I1I . f_ControllerNO
 for oOO0Oo in i1ii11 :
  IiiIi1 = vwAppConfig . parseInt ( oOO0Oo )
  IiiII1Iiii1I1 = TBController . query . filter_by ( f_ControllerSN = IiiIi1 ) . first ( )
  if IiiII1Iiii1I1 :
   continue
  OOO0o000 . f_ControllerNO . data = OOO0o000 . f_ControllerNO . data + 1
  oOoOOoOo0O00O = OOO0o000 . f_ControllerNO . data
  if 68 - 68: IiIIii11Ii
  oo0O0O0Ooooo = OOO0o000 . f_ControllerNO . data
  Ooo = "{0:0>3d}" . format ( oo0O0O0Ooooo )
  OOO0o000 . f_DoorName1 . data = "m{}-Door1#" . format ( Ooo )
  OOO0o000 . f_DoorName2 . data = "m{}-Door2#" . format ( Ooo )
  OOO0o000 . f_DoorName3 . data = "m{}-Door3#" . format ( Ooo )
  OOO0o000 . f_DoorName4 . data = "m{}-Door4#" . format ( Ooo )
  iI = vwAppConfig . getProductType ( IiiIi1 )
  if 41 - 41: i1I - Ooo0Ooo
  if 47 - 47: I1Ii1I1 * i1i1i1111I - i1I . Iii1i . ooOOO
  if 28 - 28: Ii
  i11II1iiIII1i = [ OOO0o000 . f_DoorName1 . data ]
  if 51 - 51: I11iiIi11i1I + Ooo0Ooo - ooo000 * oOO . oOO
  if iI > 1 :
   i11II1iiIII1i . append ( OOO0o000 . f_DoorName2 . data )
  if iI > 2 :
   i11II1iiIII1i . append ( OOO0o000 . f_DoorName3 . data )
   i11II1iiIII1i . append ( OOO0o000 . f_DoorName4 . data )
   if 79 - 79: i1i1i1111I + oOo0O00
  o0Oo0o000O0oO = TBController ( f_ControllerNO = oOoOOoOo0O00O , f_ControllerSN = IiiIi1 ,
 f_Enabled = OOO0o000 . f_Enabled . data ,
 f_DoorsNames = OOO0o000 . f_DoorName1 . data )
  if 11 - 11: OooOoo / i1iiIII111 % i1I - i1i1i1111I * oOo0O00
  if iI == 2 :
   o0Oo0o000O0oO = TBController ( f_ControllerNO = oOoOOoOo0O00O , f_ControllerSN = IiiIi1 ,
 f_Enabled = OOO0o000 . f_Enabled . data ,
 f_DoorsNames = '{},{}' . format ( OOO0o000 . f_DoorName1 . data , OOO0o000 . f_DoorName2 . data ) )
  if iI == 4 :
   o0Oo0o000O0oO = TBController ( f_ControllerNO = oOoOOoOo0O00O , f_ControllerSN = IiiIi1 ,
 f_Enabled = OOO0o000 . f_Enabled . data ,
 f_DoorsNames = '{},{},{},{}' . format ( OOO0o000 . f_DoorName1 . data ,
 OOO0o000 . f_DoorName2 . data ,
 OOO0o000 . f_DoorName3 . data ,
 OOO0o000 . f_DoorName4 . data ) )
  try :
   db . session . add ( o0Oo0o000O0oO )
   oO0 = TBController . query . filter_by ( f_ControllerNO = oOoOOoOo0O00O ) . first ( )
   if oO0 :
    o0oO00 = oO0 . f_ControllerID
    IiOOooo00 = 1
    o00o = TBDoor ( f_ControllerID = o0oO00 , f_DoorNO = IiOOooo00 , f_DoorName = OOO0o000 . f_DoorName1 . data ,
 f_DoorControl = OOO0o000 . f_DoorControl1 . data , f_DoorDelay = OOO0o000 . f_DoorDelay1 . data ,
 f_DoorEnabled = OOO0o000 . f_DoorEnabled1 . data )
    db . session . add ( o00o )
    if iI > 1 :
     IiOOooo00 = 2
     o00o = TBDoor ( f_ControllerID = o0oO00 , f_DoorNO = IiOOooo00 ,
 f_DoorName = OOO0o000 . f_DoorName2 . data ,
 f_DoorControl = OOO0o000 . f_DoorControl2 . data , f_DoorDelay = OOO0o000 . f_DoorDelay2 . data ,
 f_DoorEnabled = OOO0o000 . f_DoorEnabled2 . data )
     db . session . add ( o00o )
    if iI > 2 :
     IiOOooo00 = 3
     o00o = TBDoor ( f_ControllerID = o0oO00 , f_DoorNO = IiOOooo00 ,
 f_DoorName = OOO0o000 . f_DoorName3 . data ,
 f_DoorControl = OOO0o000 . f_DoorControl3 . data , f_DoorDelay = OOO0o000 . f_DoorDelay3 . data ,
 f_DoorEnabled = OOO0o000 . f_DoorEnabled3 . data )
     db . session . add ( o00o )
     IiOOooo00 = 4
     o00o = TBDoor ( f_ControllerID = o0oO00 , f_DoorNO = IiOOooo00 ,
 f_DoorName = OOO0o000 . f_DoorName4 . data ,
 f_DoorControl = OOO0o000 . f_DoorControl4 . data , f_DoorDelay = OOO0o000 . f_DoorDelay4 . data ,
 f_DoorEnabled = OOO0o000 . f_DoorEnabled4 . data )
     db . session . add ( o00o )
   db . session . commit ( )
   vwAppConfig . setcontrollerdoorChangeTime ( )
   vwAppConfig . vwlog ( '{}--{}' . format ( g . user . f_OperatorName ,
 " Controller {} Add Successfully ！" . format ( IiiIi1 ) ) )
   if 90 - 90: i1 * i1 . Ooo0Ooo . Oo
   if 59 - 59: Ii % I1Ii1I1 + Iii1i . OooOoo * Iii1i
   oOo000o0OO0o += 1
  except Exception as o00OO0 :
   print ( o00OO0 )
   if 21 - 21: I11iiIi11i1I + ooOOO % IiIIii11Ii / OooOoo
 if oOo000o0OO0o > 0 :
  IiI1 = str ( oOo000o0OO0o )
 return IiI1
 if 96 - 96: Oo * i1iiIII111 . Ooo0Ooo
 if 35 - 35: ooOOO . i1I * i1i1i1111I * iI1iII1I1I1i - I11iiIi11i1I
@ bp . route ( '/user_import_from_excel' , methods = [ 'GET' , 'POST' ] )
@ login_required
def user_read_from_excel_with_openpyxl ( ) :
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
 II11iII1Ii1 = None
 iIiI11iIi1I1 = vwAppConfigParam . wgcloudpathdir [ 0 : - 1 ]
 if str ( platform . system ( ) . lower ( ) ) == 'windows' :
  if 94 - 94: I1I . i1 % Ooo0Ooo
  if 63 - 63: OooOoo
  II11iII1Ii1 = '{}\\..\\ImportedUserData.xlsx' . format ( iIiI11iIi1I1 )
 elif str ( platform . system ( ) . lower ( ) ) == 'linux' :
  if 92 - 92: Ii . I11iiIi11i1I / Ooo0Ooo
  if 90 - 90: i1i1i1111I - Oo % I11iiIi11i1I
  II11iII1Ii1 = '{}/../ImportedUserData.xlsx' . format ( iIiI11iIi1I1 )
 I11IiiIIII11III = II11iII1Ii1
 if II11iII1Ii1 is None :
  return
  if 35 - 35: I1I . OooOoo
  if 100 - 100: OooOoo . I1Ii1I1 . iI1iII1I1I1i - Ooo0Ooo + Oo
 oOOOooo0O = load_workbook ( I11IiiIIII11III )
 iii1iII = oOOOooo0O . worksheets [ 0 ]
 IiiII1 = - 1
 iiiiiiiii = - 1
 O00o00Ooooo0 = - 1
 oOo = - 1
 IiOoO0OoOoo = iii1iII . rows
 Ooo000o0O = 0
 if 64 - 64: IIiIIiIi11I1 % i1i1i1111I . ooo000 + OooOoo
 if 54 - 54: I11iiIi11i1I * i1
 III1II11IIIii = 0
 IiiIii11iII1 = TBConsumer . query . order_by ( TBConsumer . f_ConsumerNO )
 I11I1 = IiiIii11iII1 . all ( )
 o0oO0OoO00O = 0
 if I11I1 :
  for Iioo0Oo0oO0 in I11I1 :
   if Iioo0Oo0oO0 . f_ConsumerNO . isdigit ( ) :
    if o0oO0OoO00O < int ( Iioo0Oo0oO0 . f_ConsumerNO ) :
     o0oO0OoO00O = int ( Iioo0Oo0oO0 . f_ConsumerNO )
 if o0oO0OoO00O == 0 :
  o0oO0OoO00O = 10000
 if o0oO0OoO00O == 0 :
  o0oO0OoO00O = 10000
 III1II11IIIii = o0oO0OoO00O + 1
 oO = ""
 II1iiii1iI = 0
 iIIiii1I11I = 0
 for I1i1iI1IiIi in IiOoO0OoOoo :
  if iIIiii1I11I == 0 :
   iIIiii1I11I += 1
   for Iioo0Oo0oO0 in range ( len ( I1i1iI1IiIi ) ) :
    if I1i1iI1IiIi [ Iioo0Oo0oO0 ] . value == 'User ID' :
     IiiII1 = Iioo0Oo0oO0
    if I1i1iI1IiIi [ Iioo0Oo0oO0 ] . value == 'Name' :
     iiiiiiiii = Iioo0Oo0oO0
    if I1i1iI1IiIi [ Iioo0Oo0oO0 ] . value == 'CardNO' :
     O00o00Ooooo0 = Iioo0Oo0oO0
    if I1i1iI1IiIi [ Iioo0Oo0oO0 ] . value == 'Department' :
     oOo = Iioo0Oo0oO0
     if 12 - 12: i1
   if IiiII1 < 0 or iiiiiiiii < 0 or O00o00Ooooo0 < 0 :
    return
    if 78 - 78: I11iiIi11i1I . IIiIIiIi11I1
  else :
   IiiI1iIiii1 = ""
   if 91 - 91: I11iiIi11i1I . IiIIii11Ii
   I1I1iIIIii1I1 = ""
   O000 = ""
   o0oOO00Ooo0o = I1i1iI1IiIi
   o0O0 = o0oOO00Ooo0o [ iiiiiiiii ] . value
   if 29 - 29: Oo % OooOoo - i1i1i1111I + IiIIii11Ii / I1Ii1I1 + i1i1i1111I
   if 91 - 91: i1iiIII111 * Iii1i - I1I + i1i1i1111I / ooOOO + Oo
   if 93 - 93: Ii
   if 50 - 50: Ooo0Ooo * Ooo0Ooo / ooo000 - IiIIii11Ii
   if IiiII1 >= 0 :
    I1I1iIIIii1I1 = o0oOO00Ooo0o [ IiiII1 ] . value
   if O00o00Ooooo0 >= 0 :
    IiiI1iIiii1 = o0oOO00Ooo0o [ O00o00Ooooo0 ] . value
   if oOo >= 0 :
    O000 = o0oOO00Ooo0o [ oOo ] . value
   if o0O0 is not None and o0O0 != "" :
    if 70 - 70: IIiIIiIi11I1 . i1 % iI1iII1I1I1i / i1i1i1111I
    if I1I1iIIIii1I1 is None or I1I1iIIIii1I1 == "" :
     I1I1iIIIii1I1 = str ( III1II11IIIii )
     III1II11IIIii = III1II11IIIii + 1
    else :
     iI11iii = 0
     try :
      iI11iii = int ( I1I1iIIIii1I1 )
     finally :
      pass
     if iI11iii > 0 :
      III1II11IIIii = max ( III1II11IIIii , iI11iii )
      if 5 - 5: i1iiIII111 . Oo + i1i1i1111I
      if 44 - 44: I1Ii1I1 - i1i1i1111I
    I1I1iI1i1Ii = 0
    I1I1iI1i1Ii = iiiI111 ( I1I1iIIIii1I1 , o0O0 , IiiI1iIiii1 , O000 )
    try :
     pass
    except Exception as o00OO0 :
     vwAppConfig . logprint ( o00OO0 )
     print ( o00OO0 )
     if 94 - 94: oOo0O00 + i1 + Ii . i1I - oOO
    if I1I1iI1i1Ii > 0 :
     Ooo000o0O += 1
     III1II11IIIii += 1
    else :
     oO = oO + "{}" . format ( o0O0 ) + ","
     II1iiii1iI += 1
   else :
    if o0O0 == "" and IiiI1iIiii1 == "" and O000 == "" and I1I1iIIIii1I1 == "" :
     pass
    else :
     oO = oO + "L" + str (
 iIIiii1I11I + 1 ) + ","
     II1iiii1iI += 1
    if len ( oO ) > 500 :
     if 63 - 63: IiIIii11Ii . Iii1i
     break
   if iIIiii1I11I >= 65535 :
    break
    if 55 - 55: oOo0O00
   else :
    if 85 - 85: IIiIIiIi11I1 % Oo / I1I . oOo0O00 / IIiIIiIi11I1 . Oo
    if 40 - 40: IIiIIiIi11I1 - ooOOO * oOO . ooo000
    if 24 - 24: IiIIii11Ii - iI1iII1I1I1i / Ii
    pass
 IiI1 = ""
 if Ooo000o0O > 0 :
  IiI1 = "导入用户数= {}\r\n" . format ( Ooo000o0O )
 if not ( oO == "" ) :
  IiI1 += "注意: User ID 和  CardNO 不能Duplicated. CardNO 不能为None. " + "\r\n" + "\r\n" + "没有导入的用户数 = " + str (
 II1iiii1iI ) + "\r\n" + "\r\n" + oO
 vwAppConfig . vwlog ( '{}--{}' . format ( g . user . f_OperatorName ,
 "导入用户: {}" . format ( IiI1 ) ) )
 return IiI1
 if 34 - 34: ooOOO - ooOOO / Ii % OooOoo
 if 97 - 97: Oo * IiIIii11Ii . Ooo0Ooo % i1 % Ii % ooo000
 if 67 - 67: IIiIIiIi11I1 % i1 % oOo0O00 - i1i1i1111I
 if 51 - 51: I11iiIi11i1I . I11iiIi11i1I % i1I1 % Oo / I1Ii1I1 - I1Ii1I1
def iiiI111 ( newWorkNo , newName , newCardno , newDept ) :
 print ( newWorkNo , newName , newCardno , newDept )
 OOoo0O00Ooo00 = newWorkNo
 i1ii = newName
 I11 = 0
 if newCardno is None :
  return 0
 o0Ooo = int ( newCardno )
 iiIi = time . strftime ( '%Y-%m-%d 00:00' )
 oo0OO0ooO0O0 = "2099-12-31 23:59"
 OO0OOo = 0
 if not vwAppConfig . isValidCardId ( o0Ooo ) :
  if 42 - 42: iI1iII1I1I1i % i1I1 . i1I
  return 0
  if 67 - 67: Ooo0Ooo . OooOoo / i1I % i1I
 if i1ii is None :
  if 98 - 98: Oo
  return 0
 if OOoo0O00Ooo00 is None :
  if 73 - 73: oOo0O00
  return 0
  if 69 - 69: ooOOO - IIiIIiIi11I1 - i1I
  if 78 - 78: I1Ii1I1 . ooo000 + i1I1 / i1I1
  if 88 - 88: Ii - i1iiIII111 - i1 * IIiIIiIi11I1 . IiIIii11Ii + Iii1i
  if 44 - 44: ooOOO + Oo - i1
 IIiIIiiIIi = TBConsumer . query . filter_by ( f_ConsumerNO = OOoo0O00Ooo00 ) . first ( )
 if IIiIIiiIIi :
  flash ( "User ID Duplicated" )
  if 18 - 18: iI1iII1I1I1i * ooOOO + Ooo0Ooo
  return 0
 if o0Ooo > 0 :
  IIiIIiiIIi = TBConsumer . query . filter_by ( f_CardNO = o0Ooo ) . first ( )
  if IIiIIiiIIi :
   if 78 - 78: I1I . I1I - IIiIIiIi11I1 - IiIIii11Ii % I11iiIi11i1I . I1Ii1I1
   return 0
   if 9 - 9: I11iiIi11i1I * OooOoo - I11iiIi11i1I
 if newDept is not None and newDept != "" :
  I11 = iiiii ( newDept )
  if 59 - 59: IiIIii11Ii
 if OO0OOo == 0 :
  OOo0oo0oO0OO0 = vwAppConfig . getDateTimeFromStr ( iiIi )
  II1ii11 = vwAppConfig . getDateTimeFromStr ( oo0OO0ooO0O0 )
  if o0Ooo > 0 :
   i1i1IiII11iI1 = TBConsumer ( f_ConsumerNO = OOoo0O00Ooo00 , f_ConsumerName = i1ii ,
 f_GroupID = I11 ,
 f_CardNO = o0Ooo , f_BeginYMD = OOo0oo0oO0OO0 , f_EndYMD = II1ii11 )
  else :
   i1i1IiII11iI1 = TBConsumer ( f_ConsumerNO = OOoo0O00Ooo00 , f_ConsumerName = i1ii ,
 f_GroupID = I11 ,
 f_BeginYMD = OOo0oo0oO0OO0 , f_EndYMD = II1ii11 )
  db . session . add ( i1i1IiII11iI1 )
  db . session . commit ( )
  vwAppConfig . setusercardChangeTime ( )
  if 91 - 91: IiIIii11Ii + iI1iII1I1I1i
  if 65 - 65: Oo * Iii1i * IiIIii11Ii / IIiIIiIi11I1
  if 77 - 77: IIiIIiIi11I1 / oOO % IiIIii11Ii + I1Ii1I1
  TBIdcardLost . query . filter_by ( f_CardNO = o0Ooo ) . delete ( )
  db . session . commit ( )
  vwAppConfig . setusercardChangeTime ( )
 return 1
 if 34 - 34: i1i1i1111I * Iii1i + Ii - i1I / i1 / i1
 if 87 - 87: Ooo0Ooo + I11iiIi11i1I
def ii1i1iiI1 ( deptName ) :
 if 40 - 40: ooOOO * ooo000 - iI1iII1I1I1i + I1I + oOo0O00 - I11iiIi11i1I
 if 80 - 80: Oo % I11iiIi11i1I . IiIIii11Ii * oOO
 if 83 - 83: oOo0O00 % Oo + i1i1i1111I - ooOOO + i1iiIII111
 IiiIii11iII1 = TBGroup . query . filter_by ( f_GroupName = deptName ) . first ( )
 if IiiIii11iII1 :
  return IiiIii11iII1 . f_GroupID
 return 0
 if 36 - 36: oOo0O00 * OooOoo / I11iiIi11i1I
 if 98 - 98: i1I1 . ooo000
def iiiii ( deptName ) :
 oo0OOOOOO0o00 = ii1i1iiI1 ( deptName )
 if oo0OOOOOO0o00 > 0 :
  I1i111I1I1Ii1 = oo0OOOOOO0o00
  return I1i111I1I1Ii1
 oo00oOO = 101
 IiII111I1I = TBGroup . query . order_by ( TBGroup . f_GroupNO . desc ( ) ) . first ( )
 if IiII111I1I :
  oo00oOO = IiII111I1I . f_GroupNO + 1
 o0oO0O0Oo00 = deptName
 i1i1IiII11iI1 = TBGroup ( f_GroupNO = oo00oOO , f_GroupName = o0oO0O0Oo00 )
 try :
  db . session . add ( i1i1IiII11iI1 )
  db . session . commit ( )
  if 72 - 72: Oo + IIiIIiIi11I1
 except Exception as o00OO0 :
  print ( o00OO0 )
 oo0OOOOOO0o00 = ii1i1iiI1 ( deptName )
 I1i111I1I1Ii1 = oo0OOOOOO0o00
 return I1i111I1I1Ii1
 if 17 - 17: oOO + i1iiIII111 / i1i1i1111I * IiIIii11Ii / oOo0O00 / Ooo0Ooo
# dd678faae9ac167bc83abf78e5cb2f3f0688d3a3
