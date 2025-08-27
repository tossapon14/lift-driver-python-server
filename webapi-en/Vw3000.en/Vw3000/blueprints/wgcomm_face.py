import datetime
import json
import os
import subprocess
import sys
import threading
import time
if 82 - 82: Iii1i
from flask import Blueprint , render_template , request , g , redirect , url_for , flash
import http
# from PIL import Image
import vwAppConfig
from blueprints . wgcomm_pri import WGControllerPri2023
from decorators import login_required
from forms . wgcommform import AddThirdpartynetdeviceForm
from exts import db
from sqlalchemy import or_ , and_
import re
if 87 - 87: Ii % i1i1i1111I . Oo / OooOoo * I1Ii1I1 - I1I
__all__ = [
 "bp" ,
 "web_user_selectphoto" ,
 "web_user_selectphotoByOpenCV" ,
 "uploadFace_clearByHttp" ,
 "uploadFace_DeleteByHttp" ,
 "web_thirdpartynetdevice_list" ,
 "web_thirdpartynetdevice_add" ,
 "web_thirdpartynetdevice_edit" ,
 "web_thirdpartynetdevice_del" ,
 "web_thirdpartynetdevice_uploadface" ,
 "web_face_allowselected" ,
 "web_face_disallowselected" ,
 "web_face_clearselected" ,
 "web_face_adjusttimeselected" ,

 "uploadFace_clearByHttp" , "uploadFace_DeleteByHttp" , "uploadFaceByHttp" ,
# ooo0oOoooOOO0 % Ii1I111 + iIII . IiIIii11Ii * OOoOoo000O00 * Ooo0Ooo
# iI1iII1I1I1i
]
if 88 - 88: OOO . o0O0o0o0O000o / o0o0OOooOO / iii1Ii1ii1I / I1Ii111i1I % O0OooooOo
from models . iccard import TBThirdpartynetdevice , TBDoor , TBController , TBConsumer , TBGroup
if 76 - 76: I1Ii111i1I / Iii1i / Ii . i1i1i1111I / Ii
from vwAppConfigParam import vwAppConfigParam
if 43 - 43: o0o0OOooOO
bp = Blueprint ( 'wgcomm_face' , __name__ , url_prefix = '/' )
if 31 - 31: o0O0o0o0O000o * iii1Ii1ii1I / OooOoo
if 93 - 93: o0O0o0o0O000o % o0O0o0o0O000o / I1I - Oo . iI1iII1I1I1i
def OO0o000o ( filename ) :
 return '.' in filename and filename . rsplit ( '.' , 1 ) [ 1 ] . lower ( ) in set ( [ 'jpg' , 'png' ] )
 if 8 - 8: IiIIii11Ii * ooo0oOoooOOO0 . I1I / iii1Ii1ii1I
 if 58 - 58: I1Ii1I1 - Ii1I111
def oO0 ( ) :
 if vwAppConfigParam . extfunc5678_photo and vwAppConfigParam . loadImageLibLoaded == 0 :
  if 13 - 13: iii1Ii1ii1I
  if 2 - 2: ooo0oOoooOOO0
  if 22 - 22: o0O0o0o0O000o - Ooo0Ooo / I1Ii1I1 . Ooo0Ooo
  if 1 - 1: OOO + iI1iII1I1I1i + iii1Ii1ii1I * o0O0o0o0O000o
  if 20 - 20: I1I + Ii
  if 75 - 75: Ii % IiIIii11Ii * Ii . o0O0o0o0O000o % o0o0OOooOO % I1Ii1I1
  try :
   from PIL import Image
   if 8 - 8: I1Ii1I1 . O0OooooOo . ooo0oOoooOOO0 . Oo - I1Ii111i1I
   if 32 - 32: Ii % i1i1i1111I % I1Ii111i1I - o0o0OOooOO % IiIIii11Ii
  except Exception as o0OoOOo00OOO :
   print ( o0OoOOo00OOO )
   vwAppConfig . vwlog ( '{}--{}' . format ( "PIL Image" , o0OoOOo00OOO ) )
   if 97 - 97: Iii1i
   if vwAppConfigParam . loadImageLibLoaded == 0 :
    vwAppConfigParam . loadImageLibLoaded = 1
    try :
     subprocess . check_call ( [ sys . executable , '-m' , 'pip' , 'install' , 'Pillow' ] )
     print ( "Pillow successfully installed." )
     vwAppConfig . vwlog ( 'Pillow successfully installed' )
    except subprocess . CalledProcessError as o0o :
     print ( "Error occurred during installation: {}" . format ( o0o ) )
     vwAppConfig . vwlog ( "Error occurred during installation: {}" . format ( o0o ) )
     if 65 - 65: OOoOoo000O00 / ooo0oOoooOOO0 . OOoOoo000O00
     if 37 - 37: iii1Ii1ii1I - iIII
def IiiIii11iII1 ( filename ) :
 if os . path . exists ( filename ) :
  os . remove ( filename )
  if 27 - 27: I1I + Ii1I111 * o0O0o0o0O000o % Ii + iI1iII1I1I1i . Ii1I111
 else :
  pass
  if 6 - 6: IiIIii11Ii
  if 99 - 99: Ii1I111 * I1Ii1I1
  if 95 - 95: iI1iII1I1I1i % Iii1i % i1i1i1111I . OooOoo
def web_user_selectphoto ( request , f_CardNO , f_photostr ) :
 try :
  if len ( f_photostr ) > 10 :
   I1iIiiIIiIi = f_photostr
   I1iIiiIIiIi = I1iIiiIIiIi . replace ( "data:image/jpeg;base64," , '' )
   i1I11ii = 4 - len ( I1iIiiIIiIi ) % 4
   I1iIiiIIiIi += '=' * i1I11ii
   iii1II11 = base64 . b64decode ( I1iIiiIIiIi )
   if 32 - 32: Oo / Ii - o0O0o0o0O000o
   iIIiii1iI = "{}{}.{}" . format ( vwAppConfigParam . wgcloudphotodir , f_CardNO , "jpg" )
   IiiIii11iII1 ( iIIiii1iI )
   if 43 - 43: Ii1I111 . o0o0OOooOO + Ooo0Ooo
   with open ( iIIiii1iI , "wb" ) as oOo :
    oOo . write ( iii1II11 )
   oOo . close ( )
   return
   if 75 - 75: Oo . iI1iII1I1I1i % OOoOoo000O00
 except Exception as O0oO0oOo0Oo :
  print ( O0oO0oOo0Oo )
 try :
  if 67 - 67: I1I * iI1iII1I1I1i + IiIIii11Ii . IiIIii11Ii % Oo
  OOOO0O0ooO0O = request . files [ 'file' ]
  if OOOO0O0ooO0O and OO0o000o ( OOOO0O0ooO0O . filename ) and f_CardNO > 0 :
   if 87 - 87: O0OooooOo / iIII % iii1Ii1ii1I - iIII . I1I + iI1iII1I1I1i
   if 75 - 75: IiIIii11Ii * OOO - I1I - o0O0o0o0O000o % I1Ii1I1
   if 85 - 85: iIII
   if 66 - 66: O0OooooOo * i1i1i1111I + iIII / I1I / Iii1i / Ii
   if 32 - 32: i1i1i1111I % iI1iII1I1I1i - I1Ii111i1I * I1I
   iIIiii1iI = "{}{}.{}" . format ( vwAppConfigParam . wgcloudphotodir , f_CardNO , "jpg" )
   IiiIii11iII1 ( iIIiii1iI )
   OOOO0O0ooO0O . save ( iIIiii1iI )
   if 92 - 92: o0O0o0o0O000o - ooo0oOoooOOO0 - Iii1i / iI1iII1I1I1i . I1Ii1I1 / o0o0OOooOO
   if 60 - 60: iii1Ii1ii1I
   if 32 - 32: OOO
   if 18 - 18: o0o0OOooOO * O0OooooOo % OOO + O0OooooOo
   if 93 - 93: iii1Ii1ii1I - I1Ii1I1 - o0O0o0o0O000o * Ii1I111 - ooo0oOoooOOO0
   if 82 - 82: o0O0o0o0O000o % ooo0oOoooOOO0 * Ii1I111
   if 57 - 57: iIII
   if 31 - 31: IiIIii11Ii + i1i1i1111I % OooOoo
   if 20 - 20: OooOoo - I1I
   if 9 - 9: IiIIii11Ii - OOO % Ii - I1I
   if 54 - 54: Iii1i % Ooo0Ooo % Iii1i - OOoOoo000O00
   if 39 - 39: iii1Ii1ii1I - iii1Ii1ii1I * ooo0oOoooOOO0 % o0O0o0o0O000o
   if 29 - 29: o0O0o0o0O000o - Ooo0Ooo . IiIIii11Ii
   if 86 - 86: I1Ii1I1 - OooOoo - iii1Ii1ii1I % Ooo0Ooo . I1Ii111i1I % Iii1i
   if 11 - 11: OooOoo - I1Ii1I1 - Ii1I111 . IiIIii11Ii - OOO / IiIIii11Ii
   if 44 - 44: iI1iII1I1I1i + i1i1i1111I + Iii1i - iii1Ii1ii1I
   if 7 - 7: i1i1i1111I / Ii * Iii1i
   if 32 - 32: O0OooooOo . OooOoo
   if 31 - 31: Oo - I1Ii111i1I
   if 28 - 28: Ii1I111 * I1Ii1I1 + O0OooooOo % Oo
   if 100 - 100: Oo + I1Ii111i1I
   if 4 - 4: Ooo0Ooo % I1I - i1i1i1111I
   if 76 - 76: ooo0oOoooOOO0 * iIII . O0OooooOo * I1Ii111i1I . OOoOoo000O00 . iii1Ii1ii1I
   if 55 - 55: i1i1i1111I + IiIIii11Ii % iI1iII1I1I1i . Oo - OOoOoo000O00 - OOO
   if 91 - 91: I1Ii1I1 - o0o0OOooOO
   if 84 - 84: iii1Ii1ii1I % OOO - iI1iII1I1I1i
   if 94 - 94: IiIIii11Ii + i1i1i1111I / OOO + OOO / I1Ii111i1I
   if 79 - 79: IiIIii11Ii - o0O0o0o0O000o . I1Ii1I1 + I1I - Ii1I111 + IiIIii11Ii
   if 36 - 36: Ii1I111 * Iii1i % I1I % ooo0oOoooOOO0 . iI1iII1I1I1i
   if 63 - 63: o0O0o0o0O000o / o0O0o0o0O000o * Iii1i - iIII . ooo0oOoooOOO0
   if 52 - 52: iIII / I1Ii111i1I * o0O0o0o0O000o + o0o0OOooOO % iI1iII1I1I1i + iii1Ii1ii1I
   if 43 - 43: OOO * iIII + Ii1I111
   if 30 - 30: I1I
   if 41 - 41: iii1Ii1ii1I
   if 98 - 98: I1I / o0O0o0o0O000o / I1Ii111i1I + O0OooooOo % Oo + I1I
   if 38 - 38: I1Ii1I1 + iIII
   if 2 - 2: OooOoo % Ii + iii1Ii1ii1I . OooOoo + o0O0o0o0O000o * Oo
   if 2 - 2: o0O0o0o0O000o + OOO - I1Ii1I1 + Ii1I111 . o0O0o0o0O000o
   if 15 - 15: Ooo0Ooo
   if 63 - 63: I1Ii111i1I
   if 81 - 81: OooOoo . I1Ii111i1I / i1i1i1111I + Oo / iI1iII1I1I1i % O0OooooOo
   if 77 - 77: o0o0OOooOO / OOO - iIII - iI1iII1I1I1i % iIII
   if 73 - 73: O0OooooOo . Oo * I1I / i1i1i1111I + I1Ii1I1
   if 31 - 31: i1i1i1111I % I1Ii1I1
   if 1 - 1: O0OooooOo - iIII - ooo0oOoooOOO0 . iIII
   if 91 - 91: OOO * ooo0oOoooOOO0 . Ii1I111
   if 81 - 81: I1I * Oo - ooo0oOoooOOO0 % OooOoo * Ii1I111
   if 19 - 19: Ii
   if 22 - 22: I1Ii111i1I % OOO + Oo
   if 60 - 60: Ooo0Ooo + o0o0OOooOO + o0O0o0o0O000o % i1i1i1111I - Ii % iI1iII1I1I1i
 except Exception as O0oO0oOo0Oo :
  print ( O0oO0oOo0Oo )
  if 95 - 95: Ii1I111 % i1i1i1111I . ooo0oOoooOOO0
  if 87 - 87: Iii1i % Ii1I111 * Ii % o0O0o0o0O000o / o0o0OOooOO
def web_user_selectphotoByOpenCV ( request , f_CardNO ) :
 try :
  if 84 - 84: I1Ii1I1 + iI1iII1I1I1i % o0O0o0o0O000o * i1i1i1111I
  OOOO0O0ooO0O = request . files [ 'file' ]
  if OOOO0O0ooO0O and OO0o000o ( OOOO0O0ooO0O . filename ) and f_CardNO > 0 :
   if 61 - 61: IiIIii11Ii - Oo + I1Ii1I1
   if 43 - 43: o0O0o0o0O000o * Ooo0Ooo + Ii % OOO
   if 12 - 12: IiIIii11Ii + Ooo0Ooo . o0o0OOooOO
   if 1 - 1: OOO % Ii - o0o0OOooOO / O0OooooOo + OOO - Ii
   iIIiii1iI = "{}{}.{}" . format ( vwAppConfigParam . wgcloudphotodir , f_CardNO , "jpg" )
   OOOO0O0ooO0O . save ( iIIiii1iI )
   if 27 - 27: OooOoo % OOO + o0O0o0o0O000o
   import cv2
   if OOOO0O0ooO0O . filename . rsplit ( '.' , 1 ) [ 1 ] == 'png' :
    if 16 - 16: O0OooooOo
    if 31 - 31: iIII / Iii1i % iI1iII1I1I1i % ooo0oOoooOOO0 . OOO . Oo
    II11IIIIiI1iI = cv2 . imread ( iIIiii1iI , cv2 . IMREAD_UNCHANGED )
    if 25 - 25: OooOoo % Ii1I111 . IiIIii11Ii - Ii1I111 % Iii1i
    if 37 - 37: I1Ii111i1I + o0O0o0o0O000o % OOO / o0O0o0o0O000o % IiIIii11Ii + iii1Ii1ii1I
    Oo0o0Oo = cv2 . cvtColor ( II11IIIIiI1iI , cv2 . COLOR_RGBA2BGR )
    if 100 - 100: IiIIii11Ii . o0O0o0o0O000o * Ooo0Ooo * Ooo0Ooo
    cv2 . imwrite ( iIIiii1iI , Oo0o0Oo , [ int ( cv2 . IMWRITE_JPEG_QUALITY ) , 90 ] )
    if 85 - 85: o0O0o0o0O000o / OooOoo . I1Ii111i1I % Oo + Oo - o0o0OOooOO
    if 59 - 59: OooOoo
   oOO = iIIiii1iI
   OoO00OO00O0o = iIIiii1iI
   if 80 - 80: ooo0oOoooOOO0
   ooOo00oOo0Ooo = cv2 . imread ( oOO )
   if 42 - 42: iIII
   if 46 - 46: OooOoo - o0o0OOooOO / iI1iII1I1I1i
   if 73 - 73: I1Ii1I1 / i1i1i1111I / Ooo0Ooo % ooo0oOoooOOO0 % I1Ii111i1I - OooOoo
   if 30 - 30: Ii1I111 * Ii1I111 - Iii1i * OOO
   if 37 - 37: I1Ii1I1 % OOO . I1Ii111i1I + iI1iII1I1I1i + Ii1I111 * OOO
   oOooO0O0 , O0 = ooOo00oOo0Ooo . shape [ : 2 ]
   if 51 - 51: I1Ii111i1I . Ii * O0OooooOo
   O0Oo0 = oOooO0O0
   I111i1i11iII = O0
   IiiII1Iiii1I1 = 300
   oOO0Oo = 300
   oo00 = oOooO0O0
   OOo = O0
   if 34 - 34: OOO . Ii1I111 + Ooo0Ooo % OOoOoo000O00 * Oo
   print ( oOooO0O0 , O0 )
   if O0Oo0 > I111i1i11iII :
    if O0Oo0 > IiiII1Iiii1I1 :
     oo00 = IiiII1Iiii1I1
     OOo = I111i1i11iII / ( O0Oo0 / oo00 )
   elif I111i1i11iII > oOO0Oo :
    OOo = oOO0Oo
    oo00 = O0Oo0 / ( I111i1i11iII / OOo )
   if ( O0Oo0 == oo00 ) and ( I111i1i11iII == OOo ) :
    if 87 - 87: Iii1i - O0OooooOo
    pass
   else :
    if 72 - 72: ooo0oOoooOOO0 % i1i1i1111I * OOO
    Ooo = cv2 . resize ( ooOo00oOo0Ooo , ( int ( oo00 ) , int ( OOo ) ) , cv2 . INTER_LINEAR )
    Ooo . save ( OoO00OO00O0o )
    if 5 - 5: Oo - ooo0oOoooOOO0 . iii1Ii1ii1I
    if 18 - 18: OOoOoo000O00 - iii1Ii1ii1I * I1Ii111i1I - OooOoo
    if 54 - 54: o0O0o0o0O000o . iI1iII1I1I1i % Ii + OOoOoo000O00 * OOO / OOO
    if 31 - 31: OOoOoo000O00 . OOoOoo000O00 % Ii
    if 51 - 51: Oo / i1i1i1111I - I1I
    if 83 - 83: Iii1i % IiIIii11Ii . OooOoo / I1I % iii1Ii1ii1I . I1I
   ooOo00oOo0Ooo . close ( )
 except Exception as O0oO0oOo0Oo :
  print ( O0oO0oOo0Oo )
  if 76 - 76: IiIIii11Ii / OooOoo
  if 77 - 77: Ii1I111
import base64
if 19 - 19: Ii1I111 % I1Ii1I1
if 15 - 15: OooOoo . OOoOoo000O00 . I1Ii111i1I / Iii1i + Ii1I111 / Ii
if 17 - 17: o0o0OOooOO - i1i1i1111I . OOO - o0o0OOooOO + Oo % OOO
def i11II1iiIII1i ( image_path ) :
 try :
  with open ( image_path , 'rb' ) as OoO :
   iI11 = base64 . b64encode ( OoO . read ( ) )
  return iI11 . decode ( 'utf-8' )
 except Exception as o0OoOOo00OOO :
  print ( o0OoOOo00OOO )
  return None
  if 75 - 75: IiIIii11Ii * O0OooooOo - iIII % o0o0OOooOO - O0OooooOo
  if 56 - 56: Oo
  if 84 - 84: I1I % OOO - iI1iII1I1I1i / OOO + iI1iII1I1I1i - Oo
  if 41 - 41: Ii1I111 + OooOoo + o0O0o0o0O000o * i1i1i1111I
  if 12 - 12: i1i1i1111I
  if 56 - 56: OOoOoo000O00
  if 17 - 17: I1Ii111i1I . iii1Ii1ii1I % Oo + OOoOoo000O00 - iI1iII1I1I1i
  if 93 - 93: iIII
  if 77 - 77: Oo + o0o0OOooOO % I1I
  if 20 - 20: ooo0oOoooOOO0 - OOoOoo000O00 . OOoOoo000O00 % Ii1I111 . ooo0oOoooOOO0 % iI1iII1I1I1i
  if 72 - 72: iii1Ii1ii1I % O0OooooOo . Ii1I111 * I1Ii1I1 . Ii1I111
  if 90 - 90: OOoOoo000O00 + I1Ii1I1 . OooOoo
  if 73 - 73: i1i1i1111I - Iii1i / o0o0OOooOO . Ooo0Ooo / OOO - IiIIii11Ii
  if 21 - 21: IiIIii11Ii + O0OooooOo % i1i1i1111I
  if 7 - 7: O0OooooOo / Ii
  if 87 - 87: Ii1I111
  if 57 - 57: o0O0o0o0O000o - OOO % Ii1I111 - o0o0OOooOO / OOoOoo000O00 . iI1iII1I1I1i
  if 15 - 15: I1Ii111i1I * o0o0OOooOO - iIII
  if 6 - 6: O0OooooOo - Ii
  if 1 - 1: I1I + OooOoo
  if 98 - 98: IiIIii11Ii + Iii1i . o0O0o0o0O000o
  if 96 - 96: OooOoo / iii1Ii1ii1I - ooo0oOoooOOO0 * o0o0OOooOO
  if 72 - 72: i1i1i1111I + Ii - Iii1i - i1i1i1111I - I1Ii111i1I + iI1iII1I1I1i
  if 74 - 74: iI1iII1I1I1i * Oo + Iii1i - IiIIii11Ii
  if 22 - 22: OOoOoo000O00 - iI1iII1I1I1i . ooo0oOoooOOO0 . I1Ii111i1I - Ooo0Ooo
  if 68 - 68: Ooo0Ooo
  if 40 - 40: ooo0oOoooOOO0 + I1Ii1I1 + o0o0OOooOO . Oo * o0o0OOooOO % I1I
  if 100 - 100: OooOoo + Oo / OooOoo
  if 33 - 33: O0OooooOo / OooOoo
  if 98 - 98: I1Ii1I1 . o0O0o0o0O000o * I1Ii111i1I - OOO % I1Ii111i1I * O0OooooOo
  if 42 - 42: OooOoo + i1i1i1111I - OOO - iIII * I1Ii111i1I + Ii
  if 46 - 46: iIII . OOO - Ii . iIII + i1i1i1111I
  if 83 - 83: O0OooooOo
  if 77 - 77: OOO - iii1Ii1ii1I % Ii * I1Ii111i1I - I1I
  if 42 - 42: o0o0OOooOO - Ii / Oo - i1i1i1111I + o0o0OOooOO
  if 83 - 83: ooo0oOoooOOO0 . OOO
  if 57 - 57: O0OooooOo % OOoOoo000O00 / iIII + iI1iII1I1I1i - IiIIii11Ii
  if 87 - 87: IiIIii11Ii . IiIIii11Ii . iii1Ii1ii1I . Ooo0Ooo * iIII
  if 33 - 33: O0OooooOo * IiIIii11Ii / I1Ii111i1I . OooOoo * iIII + Ooo0Ooo
  if 17 - 17: i1i1i1111I * iii1Ii1ii1I + IiIIii11Ii - o0o0OOooOO / i1i1i1111I
  if 83 - 83: o0o0OOooOO - Iii1i + iIII + I1I / o0O0o0o0O000o + I1I
  if 29 - 29: i1i1i1111I / iIII
  if 13 - 13: o0o0OOooOO % IiIIii11Ii . OooOoo % Ooo0Ooo % OooOoo
  if 21 - 21: O0OooooOo * I1Ii1I1
  if 93 - 93: iI1iII1I1I1i . ooo0oOoooOOO0 + O0OooooOo - iIII
  if 97 - 97: ooo0oOoooOOO0 - ooo0oOoooOOO0 % o0O0o0o0O000o + OOoOoo000O00 / I1Ii111i1I * OOO
  if 60 - 60: o0o0OOooOO - iI1iII1I1I1i % I1Ii1I1
  if 26 - 26: Ii1I111 / o0O0o0o0O000o . iii1Ii1ii1I + o0o0OOooOO . Oo
  if 37 - 37: I1Ii1I1
  if 35 - 35: OooOoo % i1i1i1111I - OOO / OOoOoo000O00
  if 4 - 4: Ooo0Ooo . OOoOoo000O00 % Ooo0Ooo / i1i1i1111I
  if 48 - 48: IiIIii11Ii . Oo
  if 92 - 92: OooOoo + Ii / o0O0o0o0O000o + OooOoo * o0O0o0o0O000o * OOO
  if 79 - 79: i1i1i1111I
  if 3 - 3: OooOoo / O0OooooOo % o0o0OOooOO
  if 55 - 55: iIII
  if 31 - 31: Ii . iI1iII1I1I1i / O0OooooOo
  if 59 - 59: Oo
  if 64 - 64: Iii1i % o0o0OOooOO * ooo0oOoooOOO0 % OooOoo * iIII
  if 55 - 55: O0OooooOo
  if 46 - 46: iI1iII1I1I1i % I1Ii1I1
  if 86 - 86: o0o0OOooOO . i1i1i1111I + iii1Ii1ii1I % o0o0OOooOO % Iii1i % Ooo0Ooo
  if 61 - 61: Ooo0Ooo
  if 48 - 48: Iii1i * i1i1i1111I + OOoOoo000O00
  if 31 - 31: Oo * IiIIii11Ii % Ii / iii1Ii1ii1I + I1Ii1I1 + OOO
  if 90 - 90: I1Ii1I1 * i1i1i1111I / OOO * Ii
  if 38 - 38: I1I . Ii
  if 41 - 41: Ooo0Ooo % o0O0o0o0O000o % Ii1I111
  if 5 - 5: iIII / Ii + IiIIii11Ii * Oo + iI1iII1I1I1i + Ooo0Ooo
  if 96 - 96: IiIIii11Ii - o0O0o0o0O000o / o0O0o0o0O000o * OOoOoo000O00
def uploadFace_DeleteByHttp ( cardID = - 1 , timeoutSec = 3 ) :
 oOoO0o0OOooO0 = None
 try :
  if 38 - 38: O0OooooOo - iI1iII1I1I1i * I1Ii1I1
  if 89 - 89: OOO + OOoOoo000O00 . iI1iII1I1I1i % Ii1I111
  if 82 - 82: i1i1i1111I
  if 86 - 86: OOoOoo000O00 - I1Ii1I1 % OooOoo . OOO % OooOoo . i1i1i1111I
  if 31 - 31: OOoOoo000O00 + I1Ii111i1I - O0OooooOo . OOO / OOoOoo000O00 + OOO
  if 98 - 98: I1Ii111i1I
  II1Iiii1 = "192.168.3.52"
  II1iII1Ii1 = "/person/delete"
  OoooO = 8090
  I1Io0OOo0000o = http . client . HTTPConnection ( host = II1Iiii1 , port = OoooO , timeout = 3 )
  if 47 - 47: Oo / OooOoo / o0O0o0o0O000o / OOoOoo000O00 . iii1Ii1ii1I
  Oo0ooOO00O = "pass={}&id={}" . format ( "" , cardID )
  OooO0oOO00O = { "Content-type" : "application/x-www-form-urlencoded" , "Accept" : "application/json" }
  I1Io0OOo0000o . timeout = timeoutSec
  I1Io0OOo0000o . request ( "POST" , II1iII1Ii1 , Oo0ooOO00O , OooO0oOO00O )
  iI1i = I1Io0OOo0000o . getresponse ( )
  iiiI1i = iI1i . read ( )
  I1Io0OOo0000o . close ( )
  try :
   OOooO00o00o00oo = json . loads ( iiiI1i . decode ( "utf-8" ) )
   oOoO0o0OOooO0 = OOooO00o00o00oo [ 'result' ]
   print ( oOoO0o0OOooO0 )
  except Exception as o0o :
   vwAppConfig . wglog ( o0o )
   oOoO0o0OOooO0 = None
   return oOoO0o0OOooO0
  return oOoO0o0OOooO0
 except Exception as o0o :
  pass
  print ( o0o )
 return None
 if 85 - 85: O0OooooOo * I1Ii111i1I + Iii1i . Ii . I1Ii111i1I
 if 34 - 34: I1Ii111i1I / O0OooooOo - Iii1i * iii1Ii1ii1I - iIII + o0O0o0o0O000o
def uploadFace_clearByHttp ( timeoutSec = 3 ) :
 oOoO0o0OOooO0 = None
 try :
  if 32 - 32: iIII - i1i1i1111I - Ii * OOO / o0O0o0o0O000o - OOO
  if 27 - 27: OooOoo % IiIIii11Ii + OOoOoo000O00
  if 52 - 52: o0o0OOooOO + iii1Ii1ii1I
  if 14 - 14: OOO / Ii1I111 . OOO
  if 32 - 32: Ii . iIII
  if 50 - 50: ooo0oOoooOOO0 - IiIIii11Ii / IiIIii11Ii % I1Ii1I1 / o0O0o0o0O000o
  II1Iiii1 = "192.168.3.52"
  II1iII1Ii1 = "/person/delete"
  OoooO = 8090
  I1Io0OOo0000o = http . client . HTTPConnection ( host = II1Iiii1 , port = OoooO , timeout = 3 )
  if 66 - 66: iIII - Iii1i - Ooo0Ooo . o0o0OOooOO
  Oo0ooOO00O = "pass={}&id={}" . format ( "" , - 1 )
  OooO0oOO00O = { "Content-type" : "application/x-www-form-urlencoded" , "Accept" : "application/json" }
  I1Io0OOo0000o . timeout = timeoutSec
  I1Io0OOo0000o . request ( "POST" , II1iII1Ii1 , Oo0ooOO00O , OooO0oOO00O )
  iI1i = I1Io0OOo0000o . getresponse ( )
  iiiI1i = iI1i . read ( )
  I1Io0OOo0000o . close ( )
  try :
   OOooO00o00o00oo = json . loads ( iiiI1i . decode ( "utf-8" ) )
   oOoO0o0OOooO0 = OOooO00o00o00oo [ 'result' ]
   print ( oOoO0o0OOooO0 )
  except Exception as o0o :
   vwAppConfig . wglog ( o0o )
   oOoO0o0OOooO0 = None
   return oOoO0o0OOooO0
  return oOoO0o0OOooO0
 except Exception as o0o :
  pass
  print ( o0o )
 return None
 if 59 - 59: I1Ii111i1I / OOoOoo000O00
 if 7 - 7: iIII
@ bp . route ( '/thirdpartynetdevicelist' , methods = [ 'GET' , 'POST' ] )
@ login_required
def web_thirdpartynetdevice_list ( ) :
 if 64 - 64: o0O0o0o0O000o * iii1Ii1ii1I + Oo . OooOoo - Ii1I111
 OoOo00o = TBThirdpartynetdevice . query
 OO0 = OoOo00o . all ( )
 if 58 - 58: O0OooooOo + O0OooooOo * OooOoo . Ooo0Ooo . OOoOoo000O00
 Oo00 = {
 "objlist" : OO0 ,
 "deleteUrl" : "/thirdpartynetdevice_del"
 }
 return render_template ( 'wgcomm/thirdpartynetdevice-list.html' , ** Oo00 )
 if 52 - 52: Ii . OooOoo . IiIIii11Ii * o0o0OOooOO - OOO
 if 20 - 20: OooOoo % O0OooooOo + I1Ii1I1 + O0OooooOo - iIII
@ bp . route ( '/thirdpartynetdevice_listpage' , methods = [ 'GET' , 'POST' ] )
@ login_required
def O0OOoOO0oO0O0 ( ) :
 I111i1 = ''
 if request . method == 'GET' :
  I111 = int ( request . args . get ( 'draw' ) )
  ooo00oooOOOo = int ( request . args . get ( 'length' ) )
  o00O00o0 = int ( request . args . get ( 'start' ) )
  iI1I1IIiI1 = request . args . get ( 'search[value]' )
 else :
  I111 = int ( request . form . get ( 'draw' ) )
  ooo00oooOOOo = int ( request . form . get ( 'length' ) )
  o00O00o0 = int ( request . form . get ( 'start' ) )
  iI1I1IIiI1 = request . form . get ( 'search[value]' )
  I111i1 = request . form . get ( 'csrf_token' )
 O0000O0OooO0 = [ ]
 OoOo00o = TBThirdpartynetdevice . query
 if 39 - 39: iIII + I1I
 if ooo00oooOOOo == - 1 :
  o00O00o0 = 0
  ooo00oooOOOo = 2147483647
  if 89 - 89: IiIIii11Ii - OOoOoo000O00 - Ii1I111 % Oo + iii1Ii1ii1I % Ooo0Ooo
 if iI1I1IIiI1 :
  iI1I1IIiI1 = iI1I1IIiI1 . strip ( )
  OOoO = iI1I1IIiI1 . split ( ' ' )
  if len ( OOoO ) >= 1 :
   I1I1Iii1I = and_ ( 1 > 0 )
   for o00 in OOoO :
    i1 = or_ ( TBThirdpartynetdevice . f_DeviceIP . like ( "%%%s%%" % o00 ) ,
 TBThirdpartynetdevice . f_DeviceName . like ( "%%%s%%" % o00 ) )
    I1I1Iii1I = and_ ( I1I1Iii1I , i1 )
   i1 = I1I1Iii1I
   OoOo00o = OoOo00o . filter ( i1 )
   ii = OoOo00o . count ( )
  else :
   ii = TBThirdpartynetdevice . query . count ( )
 else :
  ii = TBThirdpartynetdevice . query . count ( )
  if 53 - 53: o0O0o0o0O000o * OooOoo . Iii1i
  if 71 - 71: o0O0o0o0O000o - o0O0o0o0O000o
 II1ii11 = o00O00o0
 if o00O00o0 <= ii :
  OO0 = OoOo00o . order_by ( TBThirdpartynetdevice . f_DeviceName ) . offset ( o00O00o0 ) . limit ( ooo00oooOOOo ) . all ( )
  II1ii11 = o00O00o0 + ooo00oooOOOo
 else :
  OO0 = OoOo00o . order_by ( TBThirdpartynetdevice . f_DeviceName ) . offset ( 0 ) . limit ( ooo00oooOOOo ) . all ( )
  II1ii11 = 1
  if 30 - 30: Ii * iI1iII1I1I1i / Ii / o0O0o0o0O000o - I1Ii1I1
  if 96 - 96: Iii1i . I1Ii111i1I + O0OooooOo
  if 14 - 14: OOO + iii1Ii1ii1I * o0o0OOooOO
  if 64 - 64: OOO % Ii1I111
 for ii1I1I1 in OO0 :
  iII11ii11II1I = '<div class="d-flex align-items-stretch">'
  iII11ii11II1I += '<form action="/thirdpartynetdevice_edit" method="post">  '
  iII11ii11II1I += '<input type="hidden" name="csrf_token"              '
  if 12 - 12: Oo * OooOoo / IiIIii11Ii - ooo0oOoooOOO0
  iII11ii11II1I += 'value="{}">                         ' . format ( I111i1 )
  iII11ii11II1I += '<input type="hidden" name="conID"                   '
  iII11ii11II1I += 'value="{}"> ' . format ( ii1I1I1 . f_DeviceId )
  iII11ii11II1I += '<button class="btn btn-icon btn-primary-light me-2" '
  iII11ii11II1I += 'data-id="{}"' . format ( ii1I1I1 . f_DeviceId )
  if 1 - 1: ooo0oOoooOOO0 - Ii1I111 - IiIIii11Ii
  iII11ii11II1I += 'data-bs-toggle="tooltip" title="Edit"'
  iII11ii11II1I += 'data-bs-original-title="Edit">'
  iII11ii11II1I += '<i class="fe fe-edit"></i></button> '
  iII11ii11II1I += '</form>'
  if 39 - 39: I1Ii111i1I * Ii1I111 . OOoOoo000O00 * ooo0oOoooOOO0 * Ii
  iII11ii11II1I += '<button href="#"'
  iII11ii11II1I += 'class="btn btn-icon btn-warning-light me-2 active-btn"'
  iII11ii11II1I += 'data-id="' + str ( ii1I1I1 . f_DeviceId ) + '"'
  iII11ii11II1I += 'data-name="' + str ( ii1I1I1 . f_DeviceName ) + '"'
  if 86 - 86: OOO
  if 40 - 40: o0o0OOooOO - iIII
  I1iiiIi = '/thirdpartynetdevice_del'
  iII11ii11II1I += 'data-url="{}"' . format ( I1iiiIi )
  iII11ii11II1I += 'data-bs-toggle="tooltip" title="Delete"'
  iII11ii11II1I += 'data-op="delete"'
  iII11ii11II1I += 'data-bs-original-title="Delete">'
  iII11ii11II1I += '<i class="fe fe-trash"></i>'
  iII11ii11II1I += '</button>'
  iII11ii11II1I += '  </div>'
  if 59 - 59: OOoOoo000O00 % iii1Ii1ii1I - iii1Ii1ii1I - I1I * O0OooooOo / i1i1i1111I
  if 68 - 68: OOoOoo000O00 % I1Ii111i1I . Ii . iii1Ii1ii1I
  if 65 - 65: iii1Ii1ii1I % OooOoo
  if 22 - 22: OOO % I1I . I1Ii111i1I
  if 63 - 63: o0o0OOooOO
  if 58 - 58: OOO
  if 17 - 17: OOO - Ii % OOO % iIII * Iii1i
  O0iI = [ ii1I1I1 . f_DeviceName , ii1I1I1 . f_DeviceIP ,
 ii1I1I1 . f_ReaderID , iII11ii11II1I ]
  O0000O0OooO0 . append ( O0iI )
  if 45 - 45: iii1Ii1ii1I . i1i1i1111I . Ii - iI1iII1I1I1i + OooOoo / iI1iII1I1I1i
 OOOo000o0 = {
 "draw" : I111 ,
 "recordsTotal" : ii ,
 "recordsFiltered" : ii ,
 "data" : O0000O0OooO0 ,
 'start' : II1ii11
 }
 return json . dumps ( OOOo000o0 )
 if 45 - 45: I1Ii1I1
 if 69 - 69: OooOoo % ooo0oOoooOOO0 * Iii1i . iIII
def OOooOOoOo0 ( address ) :
 if not address :
  return False
  if 98 - 98: Ii
 oooo0 = "^((2[0-4]\d|25[0-5]|[01]?\d\d?)\.){3}(2[0-4]\d|25[0-5]|[01]?\d\d?)$"
 if not re . match ( oooo0 , address ) :
  return False
 return True
 if 5 - 5: Ii % Ii / OOO - ooo0oOoooOOO0
 if 70 - 70: OooOoo . o0o0OOooOO
@ bp . route ( '/thirdpartynetdevice_add' , methods = [ 'GET' , 'POST' ] )
@ login_required
def web_thirdpartynetdevice_add ( ) :
 o0O000OoOo00o = "wgcomm/thirdpartynetdevice-add.html"
 Oo000o = "wgcomm_face.web_thirdpartynetdevice_list"
 if request . method == 'GET' :
  OO = AddThirdpartynetdeviceForm ( )
  return render_template ( o0O000OoOo00o , wgform = OO )
 else :
  if 83 - 83: o0o0OOooOO - iI1iII1I1I1i + OooOoo - Ooo0Ooo + iii1Ii1ii1I / o0O0o0o0O000o
  OO = AddThirdpartynetdeviceForm ( request . form )
  if 31 - 31: OooOoo + OOO
  if OO . submitcancel . data :
   return redirect ( url_for ( Oo000o ) )
  if OO . validate ( ) :
   I11iIiIi = OO . f_DeviceName . data
   oOo00ooOO = OO . f_DeviceIP . data
   if 87 - 87: Ii % I1I . iii1Ii1ii1I % o0O0o0o0O000o / I1I
   OoiIi111iIi1III = TBThirdpartynetdevice . query . filter_by ( f_DeviceName = I11iIiIi ) . first ( )
   if OoiIi111iIi1III :
    flash ( "Device Name Duplicated" )
    return render_template ( o0O000OoOo00o , wgform = OO )
    if 60 - 60: OOoOoo000O00 * Ii1I111 + o0o0OOooOO + OOO - Oo
   if not OOooOOoOo0 ( oOo00ooOO ) :
    OOOOo = ( "IP {}  invalid. please input valid value" . format ( oOo00ooOO ) )
    flash ( OOOOo )
    return render_template ( o0O000OoOo00o , wgform = OO )
   OoiIi111iIi1III = TBThirdpartynetdevice . query . filter_by ( f_DeviceIP = oOo00ooOO ) . first ( )
   if OoiIi111iIi1III :
    flash ( "IP Address Duplicated" )
    return render_template ( o0O000OoOo00o , wgform = OO )
    if 73 - 73: OooOoo * Iii1i
    if 34 - 34: I1Ii111i1I % iI1iII1I1I1i * OooOoo + IiIIii11Ii / ooo0oOoooOOO0
   o000OOO00 = TBThirdpartynetdevice ( f_DeviceName = I11iIiIi , f_DeviceIP = oOo00ooOO ,
 f_Enabled = 1 ,
 f_DevicePort = OO . f_DevicePort . data ,
 f_DeviceType = 0 , f_Factory = '' , f_CardNOWorkNODiff = 0 , f_Notes = '' )
   if 95 - 95: I1Ii1I1 - OOoOoo000O00 * OooOoo / iii1Ii1ii1I
   try :
    db . session . add ( o000OOO00 )
    db . session . commit ( )
    vwAppConfig . setcontrollerdoorChangeTime ( )
    flash ( "Face Device {}  Add Successfully ！" . format ( I11iIiIi ) )
    vwAppConfig . vwlog ( '{}--{}' . format ( g . user . f_OperatorName , "Face Device {}  Add Successfully ！" . format (
 I11iIiIi ) ) )
    if 63 - 63: Ii % o0o0OOooOO
    if OO . submitsaveandadd . data :
     return redirect ( url_for ( "wgcomm.thirdpartynetdevice_add" ) )
    return redirect ( url_for ( Oo000o ) )
   except Exception as o0o :
    print ( o0o )
    vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName , "Face Device {}  Add Failed ！" . format (
 I11iIiIi ) , o0o ) )
    if 5 - 5: Ii
    db . session . rollback ( )
    flash ( "Face Device Add Failed ！" )
    return render_template ( o0O000OoOo00o , wgform = OO )
  else :
   for O0000O0OooO0 in OO . messages :
    flash ( O0000O0OooO0 )
   return render_template ( o0O000OoOo00o , wgform = OO )
   if 98 - 98: iI1iII1I1I1i
   if 18 - 18: i1i1i1111I / OooOoo * I1I . OOO % Ii + O0OooooOo
@ bp . route ( '/thirdpartynetdevice_edit' , methods = [ 'GET' , 'POST' ] )
@ login_required
def web_thirdpartynetdevice_edit ( ) :
 o0O000OoOo00o = "wgcomm/thirdpartynetdevice-edit.html"
 Oo000o = "wgcomm_face.web_thirdpartynetdevice_list"
 if 82 - 82: o0O0o0o0O000o % o0O0o0o0O000o * Iii1i . iii1Ii1ii1I % Iii1i - Iii1i
 if request . form . get ( 'conID' ) :
  O0oo0 = request . form . get ( 'conID' )
  OO = AddThirdpartynetdeviceForm ( )
  i11II = TBThirdpartynetdevice . query . get ( O0oo0 )
  if i11II :
   OO . f_DeviceId . data = O0oo0
   OO . f_DeviceName . data = i11II . f_DeviceName
   OO . f_DeviceIP . data = i11II . f_DeviceIP
  return render_template ( o0O000OoOo00o , wgform = OO )
  if 35 - 35: OOoOoo000O00 . OOO - ooo0oOoooOOO0 % ooo0oOoooOOO0
 if request . form . get ( 'f_DeviceId' ) :
  if 39 - 39: Ii . Ooo0Ooo . Ooo0Ooo - o0O0o0o0O000o % Iii1i . I1Ii1I1
  OO = AddThirdpartynetdeviceForm ( request . form )
  if 11 - 11: IiIIii11Ii - Oo % Ii % ooo0oOoooOOO0
  if OO . submitcancel . data :
   return redirect ( url_for ( Oo000o ) )
  if OO . validate ( ) :
   I11iIiIi = OO . f_DeviceName . data
   oOo00ooOO = OO . f_DeviceIP . data
   Iii1I1 = OO . f_DeviceId . data
   if 73 - 73: I1Ii1I1 . Iii1i + I1Ii111i1I / Ooo0Ooo / iIII . I1Ii1I1
   OoiIi111iIi1III = TBThirdpartynetdevice . query . filter_by (
 f_DeviceName = I11iIiIi ) . all ( )
   if 73 - 73: Ooo0Ooo % iii1Ii1ii1I
   if 43 - 43: OooOoo * i1i1i1111I * OOoOoo000O00 % Ii
   if 13 - 13: i1i1i1111I / O0OooooOo + O0OooooOo % Ooo0Ooo
   if OoiIi111iIi1III :
    for ii1I1I1 in OoiIi111iIi1III :
     if not ii1I1I1 . f_DeviceId == Iii1I1 :
      flash ( "Device Name Duplicated" )
      return render_template ( o0O000OoOo00o , wgform = OO )
   if not OOooOOoOo0 ( oOo00ooOO ) :
    OOOOo = ( "IP {}  invalid. please input valid value" . format ( oOo00ooOO ) )
    flash ( OOOOo )
    return render_template ( o0O000OoOo00o , wgform = OO )
    if 100 - 100: Ii1I111 . o0O0o0o0O000o - ooo0oOoooOOO0
   OoiIi111iIi1III = TBThirdpartynetdevice . query . filter_by (
 f_DeviceIP = oOo00ooOO ) . all ( )
   if 46 - 46: iI1iII1I1I1i - I1Ii111i1I / Ooo0Ooo * O0OooooOo . iIII
   if 32 - 32: i1i1i1111I . OooOoo + OooOoo - Ooo0Ooo * OOoOoo000O00 + Oo
   if 12 - 12: iIII
   if OoiIi111iIi1III :
    for ii1I1I1 in OoiIi111iIi1III :
     if not ii1I1I1 . f_DeviceId == Iii1I1 :
      flash ( "IP Address Duplicated" )
      return render_template ( o0O000OoOo00o , wgform = OO )
      if 57 - 57: Oo + i1i1i1111I / I1Ii1I1
   TBThirdpartynetdevice . query . filter_by ( f_DeviceId = Iii1I1 ) . update (
 { "f_DeviceName" : I11iIiIi , "f_DeviceIP" : oOo00ooOO } , synchronize_session = False )
   try :
    if 56 - 56: iii1Ii1ii1I % iI1iII1I1I1i % Iii1i . i1i1i1111I
    db . session . commit ( )
    vwAppConfig . setcontrollerdoorChangeTime ( )
    flash ( "Face Device {}  Edit Successfully ！" . format ( I11iIiIi ) )
    vwAppConfig . vwlog ( '{}--{}' . format ( g . user . f_OperatorName , "Face Device {}  Edit Successfully ！" . format (
 I11iIiIi ) ) )
    if 46 - 46: O0OooooOo . IiIIii11Ii % Iii1i - iI1iII1I1I1i + Ooo0Ooo
    if OO . submitsaveandadd . data :
     return redirect ( url_for ( "wgcomm.thirdpartynetdevice_add" ) )
    return redirect ( url_for ( Oo000o ) )
   except Exception as o0o :
    print ( o0o )
    vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName , "Face Device {}  Edit Failed ！" . format (
 I11iIiIi ) , o0o ) )
    if 100 - 100: iii1Ii1ii1I
    db . session . rollback ( )
    flash ( "Face Device Edit Failed ！" )
    return render_template ( o0O000OoOo00o , wgform = OO )
  else :
   for O0000O0OooO0 in OO . messages :
    flash ( O0000O0OooO0 )
   return render_template ( o0O000OoOo00o , wgform = OO )
   if 32 - 32: I1Ii1I1 % Ooo0Ooo * OooOoo / iIII + Ii1I111
   if 64 - 64: I1Ii1I1 . iI1iII1I1I1i
@ bp . route ( '/thirdpartynetdevice_del' , methods = [ 'POST' ] )
@ login_required
def web_thirdpartynetdevice_del ( ) :
 OOoOOo = request . form . get ( "primaryID" )
 if OOoOOo :
  Oo000o = "wgcomm_face.web_thirdpartynetdevice_list"
  OoiIi111iIi1III = TBThirdpartynetdevice . query . filter_by ( f_DeviceId = OOoOOo ) . first ( )
  oooOoOO0O = OoiIi111iIi1III . f_DeviceName
  TBThirdpartynetdevice . query . filter_by ( f_DeviceId = OOoOOo ) . delete ( )
  db . session . commit ( )
  flash ( "DeleteFace Device {} Successfully " . format ( oooOoOO0O ) )
  vwAppConfig . vwlog ( '{}--{}' . format ( g . user . f_OperatorName ,
 "Face Device {} Delete Successfully ！" . format ( oooOoOO0O ) ) )
  if 43 - 43: iI1iII1I1I1i + O0OooooOo * iIII / IiIIii11Ii
  return redirect ( url_for ( Oo000o ) )
  if 78 - 78: o0O0o0o0O000o / I1Ii1I1 + IiIIii11Ii - o0O0o0o0O000o + ooo0oOoooOOO0 % IiIIii11Ii
  if 49 - 49: OOoOoo000O00 - I1Ii111i1I . I1I
@ bp . route ( '/thirdpartynetdevice_uploadface' , methods = [ 'GET' , 'POST' ] )
@ login_required
def web_thirdpartynetdevice_uploadface ( ) :
 iI1iII1iI1Ii1 = TBThirdpartynetdevice . query . order_by ( TBThirdpartynetdevice . f_DeviceName ) . all ( )
 OoOo00o = db . session . query ( TBConsumer . f_ConsumerID , TBConsumer . f_ConsumerNO , TBConsumer . f_ConsumerName ,
 TBConsumer . f_CardNO , TBConsumer . f_BeginYMD ,
 TBConsumer . f_EndYMD , TBGroup . f_GroupName ) . join ( TBGroup ,
 TBConsumer . f_GroupID == TBGroup . f_GroupID ,
 isouter = True ) . order_by (
 TBConsumer . f_ConsumerNO )
 if 39 - 39: OooOoo + iI1iII1I1I1i
 OO0 = OoOo00o . all ( )
 if 49 - 49: OOO
 Oo00 = {
 "objlist" : OO0 ,
 "objlistNetdevice" : iI1iII1iI1Ii1 ,
 "deleteUrl" : "/user_del" ,
 "losecardUrl" : "/user_losecard"
 }
 return render_template ( "wgcomm/thirdpartynetdevice-uploadface.html" , ** Oo00 )
 if 77 - 77: Ooo0Ooo % o0o0OOooOO % iI1iII1I1I1i * iii1Ii1ii1I
 if 5 - 5: iii1Ii1ii1I * i1i1i1111I % Oo
@ bp . route ( '/face_allowselected' , methods = [ 'POST' ] )
@ login_required
def web_face_allowselected ( ) :
 if 99 - 99: OOoOoo000O00 * I1Ii1I1
 if 83 - 83: I1Ii111i1I . Ooo0Ooo * iI1iII1I1I1i + Iii1i . Oo
 if 34 - 34: o0o0OOooOO % iii1Ii1ii1I
 III1111 = request . form . get ( "selecteddoor" )
 if 20 - 20: o0O0o0o0O000o . iIII . iI1iII1I1I1i
 iiIIIIi1IIIiI = request . form . get ( "selecteduser" )
 if 93 - 93: IiIIii11Ii - iIII . Oo . IiIIii11Ii . Oo * I1Ii1I1
 if 95 - 95: I1Ii1I1 % iii1Ii1ii1I
 if 21 - 21: iI1iII1I1I1i % ooo0oOoooOOO0 - Ooo0Ooo
 if 81 - 81: iI1iII1I1I1i / Ooo0Ooo
 if len ( III1111 ) == 0 or len ( iiIIIIi1IIIiI ) == 0 :
  return "OK"
  if 4 - 4: I1I % I1Ii111i1I - Ooo0Ooo - I1I . Ii1I111 / i1i1i1111I
 III1111 = III1111 . split ( "," )
 III1111 = [ int ( x ) for x in III1111 ]
 III1111 . sort ( )
 iiIIIIi1IIIiI = iiIIIIi1IIIiI . split ( "," )
 iiIIIIi1IIIiI = [ int ( x ) for x in iiIIIIi1IIIiI ]
 iiIIIIi1IIIiI . sort ( )
 if 74 - 74: iii1Ii1ii1I
 if 24 - 24: I1I + Oo - Ii1I111
 vwAppConfig . vwlog ( '{}--{}' . format ( g . user . f_OperatorName ,
 "上传 设备数={}-用户数={}" . format ( len ( III1111 ) ,
 len ( iiIIIIi1IIIiI ) ) ) )
 if 86 - 86: IiIIii11Ii % Ooo0Ooo % Ooo0Ooo % I1Ii111i1I
 if 15 - 15: OOO + I1Ii1I1 % iIII
 if 79 - 79: OooOoo . Oo + iIII / I1Ii1I1 . OOoOoo000O00
 OOOOo = I1i1IIiI ( doorDst = III1111 , userDst = iiIIIIi1IIIiI , opMode = 'btnAddPass_Click' )
 if 82 - 82: I1Ii1I1 * I1Ii1I1 % iIII - I1Ii1I1 / IiIIii11Ii
 if 58 - 58: OOoOoo000O00 . o0O0o0o0O000o . I1I / iii1Ii1ii1I - o0o0OOooOO
 OOO0OOoo0ooO = ""
 if OOOOo [ "updateConFailed" ] :
  I1IiI = """设备Communication不上:"""
  vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 I1IiI , OOOOo [ "updateConFailed" ] ) )
  if 73 - 73: iii1Ii1ii1I - Oo % Oo % iii1Ii1ii1I + iii1Ii1ii1I + Ii
  I1IiI = I1IiI + ( "," . join ( x for x in OOOOo [ "uploadFailedDeviceInfo" ] ) )
  OOO0OOoo0ooO = "" . join ( [ OOO0OOoo0ooO , "\r\n" , I1IiI ] )
 if OOOOo [ "errphoto_1" ] :
  I1IiI = """相片不合规: """
  vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 I1IiI , OOOOo [ "updateConFailed" ] ) )
  vwAppConfig . vwlog ( OOOOo [ "errphoto_1" ] )
  I1IiI = I1IiI + ( "," . join ( x for x in OOOOo [ "errphoto_1" ] ) )
  OOO0OOoo0ooO = "" . join ( [ OOO0OOoo0ooO , "\r\n" , I1IiI ] )
 if OOOOo [ "errphoto_2" ] :
  I1IiI = """两人的相片有Mon样的: """
  vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 I1IiI , OOOOo [ "updateConFailed" ] ) )
  vwAppConfig . vwlog ( OOOOo [ "errphoto_2" ] )
  I1IiI = I1IiI + ( "," . join ( x for x in OOOOo [ "errphoto_2" ] ) )
  OOO0OOoo0ooO = "" . join ( [ OOO0OOoo0ooO , "\r\n" , I1IiI ] )
 if len ( OOO0OOoo0ooO ) > 0 :
  return OOO0OOoo0ooO
 return "OK"
 if 98 - 98: iii1Ii1ii1I - iI1iII1I1I1i / ooo0oOoooOOO0 . Ii + Ii1I111 - OOoOoo000O00
 if 12 - 12: ooo0oOoooOOO0 . I1Ii111i1I / OOoOoo000O00 * O0OooooOo
@ bp . route ( '/face_disallowselected' , methods = [ 'POST' ] )
@ login_required
def web_face_disallowselected ( ) :
 III1111 = request . form . get ( "selecteddoor" )
 iiIIIIi1IIIiI = request . form . get ( "selecteduser" )
 if 81 - 81: O0OooooOo / I1I / Ii / I1Ii111i1I
 if 45 - 45: O0OooooOo + I1Ii1I1 % iIII + I1Ii111i1I + Ii1I111
 if len ( III1111 ) == 0 or len ( iiIIIIi1IIIiI ) == 0 :
  return "OK"
  if 66 - 66: OooOoo . Ii - OooOoo + OooOoo * OooOoo / IiIIii11Ii
 III1111 = III1111 . split ( "," )
 III1111 = [ int ( x ) for x in III1111 ]
 III1111 . sort ( )
 iiIIIIi1IIIiI = iiIIIIi1IIIiI . split ( "," )
 iiIIIIi1IIIiI = [ int ( x ) for x in iiIIIIi1IIIiI ]
 iiIIIIi1IIIiI . sort ( )
 vwAppConfig . vwlog ( '{}--{}' . format ( g . user . f_OperatorName ,
 "从 设备数={} Delete 用户数={}" . format ( len ( III1111 ) ,
 len ( iiIIIIi1IIIiI ) ) ) )
 if 32 - 32: o0O0o0o0O000o - I1Ii111i1I / Ii1I111 * iI1iII1I1I1i * OOO - i1i1i1111I
 OOOOo = I1i1IIiI ( doorDst = III1111 , userDst = iiIIIIi1IIIiI , opMode = 'disallowselected_Click' )
 if 82 - 82: Ooo0Ooo
 if OOOOo [ "updateConFailed" ] :
  I1IiI = """设备Communication不上:"""
  vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 I1IiI , OOOOo [ "updateConFailed" ] ) )
  if 66 - 66: OOoOoo000O00 + o0O0o0o0O000o - I1Ii111i1I + i1i1i1111I . OOO * OOoOoo000O00
  I1IiI = I1IiI + ( "," . join ( x for x in OOOOo [ "uploadFailedDeviceInfo" ] ) )
  return I1IiI
 return "OK"
 if 9 - 9: I1I - I1I - Ii1I111 - iIII + IiIIii11Ii
 if 71 - 71: I1Ii111i1I / IiIIii11Ii - Ii * Oo . OOO
def iIIi ( sn , conid , wgcondata ) :
 wgcondata . uploadedSNConnectedOK . append ( sn )
 wgcondata . uploadedIdConnectedOK . append ( conid )
 wgcondata . recvsnpri . append ( conid )
 if 55 - 55: OooOoo * iIII
 if 21 - 21: OOoOoo000O00 . i1i1i1111I + OOoOoo000O00
 if 86 - 86: Ii / iIII - ooo0oOoooOOO0 * i1i1i1111I - Oo * Iii1i
 if 28 - 28: OooOoo . ooo0oOoooOOO0 % OOO % Iii1i
 if 2 - 2: Oo + OooOoo - i1i1i1111I - Ooo0Ooo / Oo . Oo
 if 41 - 41: OooOoo + OooOoo - OooOoo
 if 9 - 9: Iii1i % I1Ii1I1 % OOoOoo000O00 - I1I * OooOoo
 if 53 - 53: OOO * i1i1i1111I / OooOoo . I1Ii111i1I . Ooo0Ooo
 if 45 - 45: OooOoo + Ii1I111 / i1i1i1111I * ooo0oOoooOOO0
 if 71 - 71: O0OooooOo % Iii1i + iIII * o0o0OOooOO / O0OooooOo
 if 66 - 66: Ooo0Ooo * iIII
 if 83 - 83: ooo0oOoooOOO0
 if 64 - 64: ooo0oOoooOOO0 . O0OooooOo - o0o0OOooOO . Iii1i
 if 47 - 47: Ooo0Ooo / iI1iII1I1I1i % OOoOoo000O00
 if 70 - 70: o0O0o0o0O000o / Iii1i . i1i1i1111I % Ii1I111 . Ii / Ii
def uploadFaceByHttp ( cardID = - 1 , timeoutSec = 3 ) :
 uploadFace_DeleteByHttp ( cardID )
 try :
  if 51 - 51: o0o0OOooOO + iI1iII1I1I1i - Ooo0Ooo * iii1Ii1ii1I . iii1Ii1ii1I
  if 79 - 79: i1i1i1111I + iIII
  if 11 - 11: OooOoo / IiIIii11Ii % I1Ii111i1I - i1i1i1111I * iIII
  if 90 - 90: ooo0oOoooOOO0 * ooo0oOoooOOO0 . iI1iII1I1I1i . Oo
  if 59 - 59: Ii % I1Ii1I1 + Iii1i . OooOoo * Iii1i
  if 21 - 21: o0o0OOooOO + Ii1I111 % OOoOoo000O00 / OooOoo
  II1Iiii1 = "192.168.3.52"
  II1iII1Ii1 = "/person/create"
  OoooO = 8090
  I1Io0OOo0000o = http . client . HTTPConnection ( host = II1Iiii1 , port = OoooO , timeout = 3 )
  if 96 - 96: Oo * IiIIii11Ii . iI1iII1I1I1i
  o000oO = 1
  OOIIi1 = "csn"
  i1iiiiiIIIiii = '{{"id":"{}","idcardNum":"{}","name":"{}"}}' . format ( o000oO , cardID , OOIIi1 )
  Oo0ooOO00O = "pass={}&person={}" . format ( "" , i1iiiiiIIIiii )
  if 71 - 71: iI1iII1I1I1i * IiIIii11Ii / iI1iII1I1I1i / IiIIii11Ii * i1i1i1111I + I1Ii111i1I
  if 48 - 48: o0o0OOooOO
  if 87 - 87: I1Ii1I1
  if 29 - 29: Ooo0Ooo . OOO . iIII + i1i1i1111I + iii1Ii1ii1I
  OooO0oOO00O = { "Content-type" : "application/x-www-form-urlencoded" , "Accept" : "application/json" }
  I1Io0OOo0000o . timeout = timeoutSec
  I1Io0OOo0000o . request ( "POST" , II1iII1Ii1 , Oo0ooOO00O , OooO0oOO00O )
  iI1i = I1Io0OOo0000o . getresponse ( )
  iiiI1i = iI1i . read ( )
  if 59 - 59: OOoOoo000O00
  try :
   OOooO00o00o00oo = json . loads ( iiiI1i . decode ( "utf-8" ) )
   oOoO0o0OOooO0 = OOooO00o00o00oo [ 'result' ]
   print ( OOooO00o00o00oo )
  except Exception as o0o :
   vwAppConfig . wglog ( o0o )
   oOoO0o0OOooO0 = None
   I1Io0OOo0000o . close ( )
   return oOoO0o0OOooO0
   if 26 - 26: iIII % O0OooooOo * ooo0oOoooOOO0
   if 60 - 60: o0O0o0o0O000o % iii1Ii1ii1I / ooo0oOoooOOO0
  II1iII1Ii1 = "/face/create"
  if 20 - 20: iI1iII1I1I1i
  iIIiii1iI = "{}{}.{}" . format ( vwAppConfigParam . wgcloudphotodir , cardID , "jpg" )
  if 4 - 4: OOoOoo000O00 % Iii1i
  oO00Ooo0oOOo = i11II1iiIII1i ( iIIiii1iI )
  oO00Ooo0oOOo = oO00Ooo0oOOo . replace ( "/" , "%2F" )
  oO00Ooo0oOOo = oO00Ooo0oOOo . replace ( "+" , "%2B" )
  Oo0ooOO00O = "pass={}&personId={}&faceId=&imgBase64={}" . format ( "" , o000oO , oO00Ooo0oOOo )
  I1Io0OOo0000o . request ( "POST" , II1iII1Ii1 , Oo0ooOO00O , OooO0oOO00O )
  iI1i = I1Io0OOo0000o . getresponse ( )
  iiiI1i = iI1i . read ( )
  if 19 - 19: i1i1i1111I + ooo0oOoooOOO0 . iI1iII1I1I1i % OOoOoo000O00 * i1i1i1111I - I1Ii111i1I
  try :
   OOooO00o00o00oo = json . loads ( iiiI1i . decode ( "utf-8" ) )
   oOoO0o0OOooO0 = OOooO00o00o00oo [ 'result' ]
   print ( OOooO00o00o00oo )
  except Exception as o0o :
   vwAppConfig . wglog ( o0o )
   oOoO0o0OOooO0 = None
   I1Io0OOo0000o . close ( )
   return oOoO0o0OOooO0
   if 13 - 13: Ooo0Ooo / I1Ii111i1I . Ii % OooOoo - ooo0oOoooOOO0
  I1Io0OOo0000o . close ( )
  return oOoO0o0OOooO0
 except Exception as o0o :
  pass
  print ( o0o )
 return None
 if 38 - 38: Ooo0Ooo + IiIIii11Ii * IiIIii11Ii
 if 58 - 58: i1i1i1111I / OooOoo / I1Ii111i1I
def iiI ( sn , wgcondata ) :
 vwAppConfig . wglog ( "uploadSingle face sn={}  start" . format ( sn ) )
 Oo0OoOOO = wgcondata . selectedUser4Face
 II1Iiii1 = sn
 if 34 - 34: i1i1i1111I
 OoooO = 8090
 I1Io0OOo0000o = http . client . HTTPConnection ( host = II1Iiii1 , port = OoooO , timeout = 3 )
 I11iiIii1iII1 = 3
 IiiII1 = True
 iiiiiiiii = "12345678"
 if wgcondata . faceOpertateMode == 3 :
  try :
   if 52 - 52: i1i1i1111I * I1Ii111i1I % Ii1I111
   II1iII1Ii1 = "/setTime"
   if 10 - 10: i1i1i1111I
   if 26 - 26: OooOoo - IiIIii11Ii . Ii . Ii - I1Ii111i1I / iI1iII1I1I1i
   if 93 - 93: Iii1i - iI1iII1I1I1i - OOoOoo000O00 / I1I
   if 24 - 24: OOO + Ii / O0OooooOo
   if 80 - 80: iIII / iI1iII1I1I1i - o0O0o0o0O000o % i1i1i1111I . Ii1I111
   oo00o00o = int ( round ( time . time ( ) * 1000 ) )
   Oo0ooOO00O = "pass={}&timestamp={}" . format ( iiiiiiiii , oo00o00o )
   OooO0oOO00O = { "Content-type" : "application/x-www-form-urlencoded" , "Accept" : "application/json" }
   if 49 - 49: o0O0o0o0O000o + o0O0o0o0O000o % I1Ii111i1I + IiIIii11Ii % Ii1I111 - I1Ii1I1
   I1Io0OOo0000o . timeout = I11iiIii1iII1
   I1Io0OOo0000o . request ( "POST" , II1iII1Ii1 , Oo0ooOO00O , OooO0oOO00O )
   iI1i = I1Io0OOo0000o . getresponse ( )
   iiiI1i = iI1i . read ( )
   I1Io0OOo0000o . close ( )
   try :
    OOooO00o00o00oo = json . loads ( iiiI1i . decode ( "utf-8" ) )
    oOoO0o0OOooO0 = OOooO00o00o00oo [ 'result' ]
    if 4 - 4: ooo0oOoooOOO0 % Ii1I111 . Ii
   except Exception as o0o :
    vwAppConfig . wglog ( o0o )
    oOoO0o0OOooO0 = None
    IiiII1 = False
  except Exception as O0oO0oOo0Oo :
   vwAppConfig . wglog ( O0oO0oOo0Oo )
   oOoO0o0OOooO0 = None
   IiiII1 = False
 elif wgcondata . faceOpertateMode == 4 :
  if 61 - 61: I1Ii111i1I + I1Ii1I1 / ooo0oOoooOOO0 . ooo0oOoooOOO0 * Ii1I111
  try :
   if 69 - 69: ooo0oOoooOOO0 . Ooo0Ooo % I1Ii1I1 + ooo0oOoooOOO0 / IiIIii11Ii % OOoOoo000O00
   II1iII1Ii1 = "/person/delete"
   if 76 - 76: OOoOoo000O00
   Oo0ooOO00O = "pass={}&id={}" . format ( iiiiiiiii , - 1 )
   OooO0oOO00O = { "Content-type" : "application/x-www-form-urlencoded" , "Accept" : "application/json" }
   if 73 - 73: I1Ii111i1I / o0O0o0o0O000o / iIII % o0O0o0o0O000o / Ii
   I1Io0OOo0000o . timeout = I11iiIii1iII1
   I1Io0OOo0000o . request ( "POST" , II1iII1Ii1 , Oo0ooOO00O , OooO0oOO00O )
   iI1i = I1Io0OOo0000o . getresponse ( )
   iiiI1i = iI1i . read ( )
   I1Io0OOo0000o . close ( )
   try :
    OOooO00o00o00oo = json . loads ( iiiI1i . decode ( "utf-8" ) )
    oOoO0o0OOooO0 = OOooO00o00o00oo [ 'result' ]
    if 12 - 12: ooo0oOoooOOO0
   except Exception as o0o :
    vwAppConfig . wglog ( o0o )
    oOoO0o0OOooO0 = None
    IiiII1 = False
  except Exception as O0oO0oOo0Oo :
   vwAppConfig . wglog ( O0oO0oOo0Oo )
   oOoO0o0OOooO0 = None
   IiiII1 = False
   if 78 - 78: o0o0OOooOO . o0O0o0o0O000o
 else :
  for i11II in Oo0OoOOO :
   IiiI1iIiii1 = i11II [ "CardNO" ]
   OOIIi1 = i11II [ "Name" ]
   iIiI11I1iI = i11II [ "相片正常" ]
   o000oO = i11II [ "id" ]
   Oo0O = IiiI1iIiii1
   O000 = i11II [ "Delete" ]
   if iIiI11I1iI == 1 or iIiI11I1iI == 0 :
    try :
     II1iII1Ii1 = "/person/delete"
     if 79 - 79: I1Ii111i1I / Ooo0Ooo / iIII
     Oo0ooOO00O = "pass={}&id={}" . format ( iiiiiiiii , o000oO )
     OooO0oOO00O = { "Content-type" : "application/x-www-form-urlencoded" , "Accept" : "application/json" }
     if 94 - 94: OooOoo + Iii1i / I1Ii111i1I * I1Ii111i1I - I1Ii1I1 . O0OooooOo
     I1Io0OOo0000o . timeout = I11iiIii1iII1
     I1Io0OOo0000o . request ( "POST" , II1iII1Ii1 , Oo0ooOO00O , OooO0oOO00O )
     iI1i = I1Io0OOo0000o . getresponse ( )
     iiiI1i = iI1i . read ( )
     I1Io0OOo0000o . close ( )
     try :
      OOooO00o00o00oo = json . loads ( iiiI1i . decode ( "utf-8" ) )
      oOoO0o0OOooO0 = OOooO00o00o00oo [ 'result' ]
      if 41 - 41: I1Ii111i1I / o0O0o0o0O000o . IiIIii11Ii / i1i1i1111I * ooo0oOoooOOO0
     except Exception as o0o :
      vwAppConfig . wglog ( o0o )
      oOoO0o0OOooO0 = None
      IiiII1 = False
      if 45 - 45: i1i1i1111I / IiIIii11Ii * OOO
     if not IiiII1 :
      break
     if O000 :
      continue
     if wgcondata . faceOpertateMode == 2 :
      continue
      if 2 - 2: ooo0oOoooOOO0 / i1i1i1111I * OOoOoo000O00
     II1iII1Ii1 = "/person/create"
     if 33 - 33: Iii1i
     if 7 - 7: iI1iII1I1I1i - iI1iII1I1I1i / Ooo0Ooo - OOoOoo000O00
     if 70 - 70: o0O0o0o0O000o . ooo0oOoooOOO0 % OOO / i1i1i1111I
     if 5 - 5: IiIIii11Ii . Oo + i1i1i1111I
     i1iiiiiIIIiii = '{{"id":"{}","idcardNum":"{}","name":"{}"}}' . format ( o000oO , Oo0O , OOIIi1 )
     Oo0ooOO00O = "pass={}&person={}" . format ( iiiiiiiii , i1iiiiiIIIiii )
     Oo0ooOO00O = Oo0ooOO00O . encode ( 'utf-8' )
     if 44 - 44: I1Ii1I1 - i1i1i1111I
     if 71 - 71: IiIIii11Ii
     if 77 - 77: Iii1i - I1Ii1I1 - iI1iII1I1I1i % Ii / Oo
     if 43 - 43: iI1iII1I1I1i / iii1Ii1ii1I
     OooO0oOO00O = { "Content-type" : "application/x-www-form-urlencoded" , "Accept" : "application/json" }
     if 93 - 93: Ii1I111 % iIII * ooo0oOoooOOO0 + Ii . I1Ii111i1I - iii1Ii1ii1I
     I1Io0OOo0000o . timeout = I11iiIii1iII1
     I1Io0OOo0000o . request ( "POST" , II1iII1Ii1 , Oo0ooOO00O , OooO0oOO00O )
     iI1i = I1Io0OOo0000o . getresponse ( )
     iiiI1i = iI1i . read ( )
     if 63 - 63: OOoOoo000O00 . Iii1i
     try :
      OOooO00o00o00oo = json . loads ( iiiI1i . decode ( "utf-8" ) )
      oOoO0o0OOooO0 = OOooO00o00o00oo [ 'result' ]
      if 55 - 55: iIII
     except Exception as o0o :
      vwAppConfig . wglog ( o0o )
      oOoO0o0OOooO0 = None
      if 85 - 85: o0O0o0o0O000o % Oo / I1I . iIII / o0O0o0o0O000o . Oo
      IiiII1 = False
      if 40 - 40: o0O0o0o0O000o - Ii1I111 * iii1Ii1ii1I . Ooo0Ooo
     if not IiiII1 :
      break
      if 24 - 24: OOoOoo000O00 - OOO / Ii
     if iIiI11I1iI == 0 :
      continue
      if 34 - 34: Ii1I111 - Ii1I111 / Ii % OooOoo
     II1iII1Ii1 = "/face/create"
     if 97 - 97: Oo * OOoOoo000O00 . iI1iII1I1I1i % ooo0oOoooOOO0 % Ii % Ooo0Ooo
     iIIiii1iI = "{}{}.{}" . format ( vwAppConfigParam . wgcloudphotodir , Oo0O , "jpg" )
     if 67 - 67: o0O0o0o0O000o % ooo0oOoooOOO0 % iIII - i1i1i1111I
     oO00Ooo0oOOo = i11II1iiIII1i ( iIIiii1iI )
     if oO00Ooo0oOOo is None :
      i11II [ "相片正常" ] = 0
      continue
     oO00Ooo0oOOo = oO00Ooo0oOOo . replace ( "/" , "%2F" )
     oO00Ooo0oOOo = oO00Ooo0oOOo . replace ( "+" , "%2B" )
     Oo0ooOO00O = "pass={}&personId={}&faceId=&imgBase64={}" . format ( iiiiiiiii , o000oO ,
 oO00Ooo0oOOo )
     I1Io0OOo0000o . request ( "POST" , II1iII1Ii1 , Oo0ooOO00O , OooO0oOO00O )
     iI1i = I1Io0OOo0000o . getresponse ( )
     iiiI1i = iI1i . read ( )
     if 51 - 51: o0o0OOooOO . o0o0OOooOO % O0OooooOo % Oo / I1Ii1I1 - I1Ii1I1
     try :
      OOooO00o00o00oo = json . loads ( iiiI1i . decode ( "utf-8" ) )
      oOoO0o0OOooO0 = OOooO00o00o00oo [ 'result' ]
      if 28 - 28: Ii / iI1iII1I1I1i
      if oOoO0o0OOooO0 == 0 :
       if 'msg' in OOooO00o00o00oo :
        if OOooO00o00o00oo [ 'msg' ] == '人脸已被注册' :
         i11II [ "相片正常" ] = - 2
        elif OOooO00o00o00oo [ 'msg' ] == 'FaceSDK 无法从照片中提到特征' :
         i11II [ "相片正常" ] = - 1
        else :
         i11II [ "相片正常" ] = - 1
         if 11 - 11: I1I - OooOoo * Ii1I111 % i1i1i1111I + Ooo0Ooo . iii1Ii1ii1I
     except Exception as o0o :
      vwAppConfig . wglog ( o0o )
      oOoO0o0OOooO0 = None
      IiiII1 = False
      if 51 - 51: Ii1I111 + OOO % O0OooooOo . o0o0OOooOO % iI1iII1I1I1i
      if 15 - 15: OooOoo / I1Ii111i1I % Oo % Oo
     if not IiiII1 :
      break
    except Exception as o0o :
     pass
     print ( o0o )
     IiiII1 = False
     if 73 - 73: iIII
     if 69 - 69: Ii1I111 - o0O0o0o0O000o - I1Ii111i1I
 I1Io0OOo0000o . close ( )
 if IiiII1 :
  wgcondata . uploadedSNOK . append ( sn )
  vwAppConfig . wglog ( "uploadSingleController faces {} end OK" . format ( sn ) )
  wgcondata . recvsnpri . append ( sn )
 else :
  wgcondata . uploadedSNFailed . append ( sn )
  vwAppConfig . wglog ( "uploadSingleController faces {} end Failed" . format ( sn ) )
 if not IiiII1 :
  return None
 else :
  return True
  if 78 - 78: I1Ii1I1 . Ooo0Ooo + O0OooooOo / O0OooooOo
  if 88 - 88: Ii - IiIIii11Ii - ooo0oOoooOOO0 * o0O0o0o0O000o . OOoOoo000O00 + Iii1i
  if 44 - 44: Ii1I111 + Oo - ooo0oOoooOOO0
  if 18 - 18: OOO * Ii1I111 + iI1iII1I1I1i
  if 78 - 78: I1I . I1I - o0O0o0o0O000o - OOoOoo000O00 % o0o0OOooOO . I1Ii1I1
  if 9 - 9: o0o0OOooOO * OooOoo - o0o0OOooOO
  if 73 - 73: I1Ii1I1
  if 25 - 25: ooo0oOoooOOO0 . Ii
  if 59 - 59: OOoOoo000O00
  if 91 - 91: OOoOoo000O00 + OOO
  if 65 - 65: Oo * Iii1i * OOoOoo000O00 / o0O0o0o0O000o
  if 77 - 77: o0O0o0o0O000o / iii1Ii1ii1I % OOoOoo000O00 + I1Ii1I1
  if 34 - 34: i1i1i1111I * Iii1i + Ii - I1Ii111i1I / ooo0oOoooOOO0 / ooo0oOoooOOO0
  if 87 - 87: iI1iII1I1I1i + o0o0OOooOO
  if 3 - 3: o0O0o0o0O000o . I1Ii1I1 / Iii1i % Ii1I111 / iIII % Ii1I111
  if 55 - 55: OOO + I1I + iIII - o0o0OOooOO
  if 80 - 80: Oo % o0o0OOooOO . OOoOoo000O00 * iii1Ii1ii1I
  if 83 - 83: iIII % Oo + i1i1i1111I - Ii1I111 + IiIIii11Ii
  if 36 - 36: iIII * OooOoo / o0o0OOooOO
  if 98 - 98: O0OooooOo . Ooo0Ooo
  if 85 - 85: OooOoo * Iii1i * o0O0o0o0O000o
def I1i1IIiI ( doorDst , userDst , opMode , bUploadAllUser = False ) :
 print ( "uploadSelectedPrivilege" )
 OOO0o000 = WGControllerPri2023 ( )
 if 25 - 25: ooo0oOoooOOO0 * iii1Ii1ii1I * o0O0o0o0O000o
 if 86 - 86: iIII % iii1Ii1ii1I / I1Ii1I1
 oo0O00o0O = ""
 for ii1I1I1 in doorDst :
  oo0O00o0O += str ( ii1I1I1 ) + ","
 oo0O00o0O += '0'
 ii1IIII = ""
 if userDst :
  for ii1I1I1 in userDst :
   ii1IIII += str ( ii1I1I1 ) + ","
 ii1IIII += '0'
 if 34 - 34: OOO + o0O0o0o0O000o . I1Ii111i1I . O0OooooOo % i1i1i1111I
 oo0O0OOooo = [ ]
 if userDst :
  oo0O0OOooo = db . session . query ( TBConsumer . f_ConsumerID , TBConsumer . f_CardNO ,
 TBConsumer . f_ConsumerName ) . filter ( TBConsumer . f_CardNO is not None ) . filter (
 TBConsumer . f_ConsumerID . in_ ( userDst ) ) . all ( )
  if 26 - 26: I1Ii111i1I - OooOoo - IiIIii11Ii
 OoOo00o = db . session . query ( TBThirdpartynetdevice . f_DeviceId , TBThirdpartynetdevice . f_DeviceIP ,
 TBThirdpartynetdevice . f_DeviceName ) . filter (
 TBThirdpartynetdevice . f_DeviceId . in_ ( doorDst ) )
 OO0 = OoOo00o . all ( )
 for ii1I1I1 in OO0 :
  oooOoOO0O = ii1I1I1 . f_DeviceIP
  if oooOoOO0O not in OOO0o000 . uploadedSN :
   iI1iI1iiI = ii1I1I1 . f_DeviceId
   OOO0o000 . uploadedSN . append ( oooOoOO0O )
   o0oO = threading . Thread ( target = iIIi , args = ( oooOoOO0O , iI1iI1iiI , OOO0o000 ) )
   o0oO . start ( )
 iI1IIIIIii1 = time . time ( )
 while time . time ( ) < iI1IIIIIii1 + 10 :
  if len ( OOO0o000 . uploadedSNConnectedOK ) + len ( OOO0o000 . uploadedSNFailed ) == len ( OOO0o000 . uploadedSN ) :
   break
  time . sleep ( 0.1 )
 print ( "uploadedSNConnectedOK" )
 print ( OOO0o000 . uploadedSNConnectedOK )
 II = 0
 ii11ii1IIiiI = False
 if 65 - 65: I1Ii1I1 + Ii . iIII + o0o0OOooOO - O0OooooOo
 if 68 - 68: OooOoo - o0O0o0o0O000o + OOoOoo000O00
 if bUploadAllUser :
  ii11ii1IIiiI = True
  if 97 - 97: Ooo0Ooo / Iii1i
 Oo0OoOOO = [ ]
 O000 = 0
 OOO0o000 . faceOpertateMode = 1
 if opMode == 'disallowselected_Click' :
  O000 = 1
  OOO0o000 . faceOpertateMode = 2
 if opMode == 'btnadjusttime_Click' :
  OOO0o000 . faceOpertateMode = 3
 if opMode == 'btnClear_Click' :
  O000 = 1
  OOO0o000 . faceOpertateMode = 4
 if len ( OOO0o000 . uploadedSNConnectedOK ) > 0 :
  for i11II in oo0O0OOooo :
   IiiI1iIiii1 = i11II . f_CardNO
   OOIIi1 = i11II . f_ConsumerName
   iii1i11iiI11i = i11II . f_ConsumerID
   Oo0OoOOO . append ( {
 "id" : iii1i11iiI11i ,
 "CardNO" : IiiI1iIiii1 ,
 "Name" : OOIIi1 ,
 "相片正常" : 1 ,
   "Delete" : O000
 } )
  OOO0o000 . selectedUser4Face = Oo0OoOOO
  if 49 - 49: iii1Ii1ii1I + Ii % Ii % Oo * Iii1i * Ii
  for IIi1II1ii in range ( len ( OOO0o000 . uploadedSNConnectedOK ) ) :
   if 89 - 89: Iii1i * iI1iII1I1I1i + Oo * o0o0OOooOO * O0OooooOo + O0OooooOo
   oooOoOO0O = OOO0o000 . uploadedSNConnectedOK [ IIi1II1ii ]
   o0oO = threading . Thread ( target = iiI ,
 args = ( oooOoOO0O , OOO0o000 ) )
   o0oO . start ( )
   if 90 - 90: Oo - o0o0OOooOO
 IiI = time . time ( ) + vwAppConfigParam . uploadpri_timeout_second + ( II / 1000 ) * 2
 while time . time ( ) < IiI :
  if len ( OOO0o000 . recvsnpri ) > 0 :
   OOO0o000 . recvsnpri . clear ( )
   if 26 - 26: Ii1I111 / I1I % iI1iII1I1I1i + I1Ii1I1 + Ii
   oOOooo0oo00Oo = time . time ( ) + vwAppConfigParam . uploadpri_timeout_second
   if oOOooo0oo00Oo > IiI :
    IiI = oOOooo0oo00Oo
  if len ( OOO0o000 . uploadedSNOK ) + len ( OOO0o000 . uploadedSNFailed ) == len ( OOO0o000 . uploadedSN ) and len (
 OOO0o000 . uploadedSNOK_Delete ) + len (
 OOO0o000 . uploadedSNFailed_Delete ) == len ( OOO0o000 . uploadedSN_Delete ) :
   break
   if 12 - 12: Oo . ooo0oOoooOOO0 + iIII - OOO + Ii
 OoOo00o = db . session . query ( TBController . f_ControllerID , TBController . f_ControllerSN , TBDoor . f_DoorNO ,
 TBDoor . f_DoorID ) . join ( TBDoor ,
 TBDoor . f_ControllerID == TBController . f_ControllerID )
 iI = OoOo00o . all ( )
 if 47 - 47: iI1iII1I1I1i + Oo * Ii . OooOoo . I1Ii1I1 * IiIIii11Ii
 OO0oOOooOOO = [ ]
 OOO0ooo00oooO = [ ]
 O0OO = [ ]
 iIiIIiiI1 = [ ]
 for o000000o0O000 in doorDst :
  oo0O00o0O += str ( o000000o0O000 ) + ","
  for ii1I1I1 in iI :
   oooOoOO0O = ii1I1I1 . f_ControllerSN
   if 90 - 90: iI1iII1I1I1i . ooo0oOoooOOO0 * OOoOoo000O00 - Ooo0Ooo * OooOoo
   if 72 - 72: Iii1i . I1Ii1I1 * o0O0o0o0O000o % I1Ii1I1 - i1i1i1111I
   if o000000o0O000 == ii1I1I1 . f_DoorID :
    OOOo0 = - 1
    try :
     OOOo0 = OOO0o000 . uploadedSNOK . index ( oooOoOO0O )
    except :
     OOOo0 = - 1
     if 29 - 29: Ooo0Ooo * ooo0oOoooOOO0 - OOO . I1Ii111i1I - OOO
    if OOOo0 >= 0 :
     OO0oOOooOOO . append ( o000000o0O000 )
     if 12 - 12: IiIIii11Ii - o0O0o0o0O000o . Iii1i * Oo
    else :
     try :
      OOOo0 = OOO0o000 . uploadedSNConnectedOK . index ( oooOoOO0O )
     except :
      OOOo0 = - 1
     if OOOo0 < 0 :
      O0OO . append ( o000000o0O000 )
     else :
      iIiIIiiI1 . append ( o000000o0O000 )
 O0i11I11i11II = [ ]
 oOO00 = [ ]
 Oo0OoOOO = OOO0o000 . selectedUser4Face
 for i11II in Oo0OoOOO :
  if 77 - 77: OOoOoo000O00 * OOO * Oo . ooo0oOoooOOO0
  if 1 - 1: iIII + o0o0OOooOO % OOoOoo000O00
  iIiI11I1iI = i11II [ "相片正常" ]
  if 90 - 90: Ii
  if 22 - 22: iI1iII1I1I1i / Ii1I111 . I1I % I1I
  if 16 - 16: OOO / IiIIii11Ii / iI1iII1I1I1i . Ii
  if not ( iIiI11I1iI == 1 or iIiI11I1iI == 0 ) :
   OOIIi1 = i11II [ "Name" ]
   if iIiI11I1iI == - 2 :
    oOO00 . append ( OOIIi1 )
   else :
    O0i11I11i11II . append ( OOIIi1 )
 if len ( O0i11I11i11II ) == 0 :
  O0i11I11i11II = None
 if len ( oOO00 ) == 0 :
  oOO00 = None
 I111iIi11 = None
 if len ( OOO0o000 . uploadedSNFailed ) > 0 :
  I111iIi11 = [ ]
  for ii1I1I1 in OO0 :
   oooOoOO0O = ii1I1I1 . f_DeviceIP
   if oooOoOO0O in OOO0o000 . uploadedSNFailed :
    II1i11i1iiI = ii1I1I1 . f_DeviceName
    I111iIi11 . append ( II1i11i1iiI )
    if 85 - 85: IiIIii11Ii % Ooo0Ooo % O0OooooOo - ooo0oOoooOOO0 * Ii1I111
 return { "updateConOK" : OOO0o000 . uploadedSNOK , "updateConFailed" : OOO0o000 . uploadedSNFailed ,
 "doorID_OK" : OO0oOOooOOO ,
 "doorID_NotConnected" : O0OO , "doorID_Fail" : iIiIIiiI1 ,
 "errphoto_1" : O0i11I11i11II , "errphoto_2" : oOO00 ,
 "uploadFailedDeviceInfo" : I111iIi11
 }
 if 51 - 51: OOO + OooOoo / iI1iII1I1I1i
 if 78 - 78: o0o0OOooOO * iii1Ii1ii1I + iii1Ii1ii1I + I1I * I1I / O0OooooOo
@ bp . route ( '/face_clearselected' , methods = [ 'POST' ] )
@ login_required
def web_face_clearselected ( ) :
 if 92 - 92: OOoOoo000O00 * OooOoo * I1Ii1I1
 III1111 = request . form . get ( "selecteddoor" )
 if 65 - 65: IiIIii11Ii * Oo * iii1Ii1ii1I + I1Ii111i1I - I1Ii111i1I
 if len ( III1111 ) == 0 :
  return "OK"
  if 86 - 86: iii1Ii1ii1I - iI1iII1I1I1i + o0o0OOooOO . Iii1i . OooOoo - Ii
 III1111 = III1111 . split ( "," )
 III1111 = [ int ( x ) for x in III1111 ]
 III1111 . sort ( )
 if 86 - 86: I1I
 vwAppConfig . vwlog ( '{}--{}' . format ( g . user . f_OperatorName ,
 "清None所有用户Information 设备数={}" . format ( len ( III1111 ) ) ) )
 if 35 - 35: Ii1I111 + OooOoo
 OOOOo = I1i1IIiI ( doorDst = III1111 , userDst = None , opMode = 'btnClear_Click' )
 if 8 - 8: I1I + Ii % OOO + O0OooooOo . iii1Ii1ii1I * ooo0oOoooOOO0
 OOO0OOoo0ooO = ""
 if OOOOo [ "updateConFailed" ] :
  I1IiI = """设备Communication不上:"""
  vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 I1IiI , OOOOo [ "updateConFailed" ] ) )
  if 96 - 96: Ooo0Ooo % o0o0OOooOO / iIII * Ii * Ooo0Ooo - iI1iII1I1I1i
  I1IiI = I1IiI + ( "," . join ( x for x in OOOOo [ "uploadFailedDeviceInfo" ] ) )
  OOO0OOoo0ooO = "" . join ( [ OOO0OOoo0ooO , "\r\n" , I1IiI ] )
 if len ( OOO0OOoo0ooO ) > 0 :
  return OOO0OOoo0ooO
 return "OK"
 if 88 - 88: Ii % Ii1I111 . I1I
 if 80 - 80: OOoOoo000O00 / iii1Ii1ii1I % O0OooooOo * I1I
@ bp . route ( '/face_adjusttimeselected' , methods = [ 'POST' ] )
@ login_required
def web_face_adjusttimeselected ( ) :
 III1111 = request . form . get ( "selecteddoor" )
 if len ( III1111 ) == 0 :
  return "OK"
  if 100 - 100: iIII / I1Ii1I1 - i1i1i1111I * I1Ii1I1 / o0o0OOooOO * Oo
 III1111 = III1111 . split ( "," )
 III1111 = [ int ( x ) for x in III1111 ]
 III1111 . sort ( )
 vwAppConfig . vwlog ( '{}--{}' . format ( g . user . f_OperatorName ,
 "校准Time 设备数={}" . format ( len ( III1111 ) ) ) )
 if 49 - 49: iI1iII1I1I1i
 OOOOo = I1i1IIiI ( doorDst = III1111 , userDst = None , opMode = 'btnadjusttime_Click' )
 if 36 - 36: OooOoo + I1Ii111i1I / Iii1i + OOO + OooOoo
 if 6 - 6: O0OooooOo + Ii
 OOO0OOoo0ooO = ""
 if OOOOo [ "updateConFailed" ] :
  I1IiI = """设备Communication不上:"""
  vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 I1IiI , OOOOo [ "updateConFailed" ] ) )
  if 100 - 100: iIII % I1Ii111i1I - OOoOoo000O00 % IiIIii11Ii . ooo0oOoooOOO0 % I1Ii1I1
  I1IiI = I1IiI + ( "," . join ( x for x in OOOOo [ "uploadFailedDeviceInfo" ] ) )
  OOO0OOoo0ooO = "" . join ( [ OOO0OOoo0ooO , "\r\n" , I1IiI ] )
  if 67 - 67: o0o0OOooOO
 if len ( OOO0OOoo0ooO ) > 0 :
  return OOO0OOoo0ooO
 return "OK"
# dd678faae9ac167bc83abf78e5cb2f3f0688d3a3
