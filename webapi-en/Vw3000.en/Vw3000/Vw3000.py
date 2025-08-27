import configparser
import datetime
import json
import threading
import time
from queue import Queue
if 82 - 82: Iii1i
from flask import Flask
if 87 - 87: Ii % i1i1i1111I . Oo / OooOoo * I1Ii1I1 - I1I
import vwAppConfig
# import config
from vwAppConfigParam import vwAppConfigParam
from exts import db , csrf
from blueprints . wgcomm import bp as wgcomm_bp
from blueprints . wgcomm_pri import bp as wgcomm_priv_bp
from blueprints . wgcomm_console import bp as wgcomm_console_bp
from blueprints . wgcomm_center import bp as wgcomm_center_bp
from blueprints . wgcomm_swipe import bp as wgcomm_swipe_bp
from blueprints . wgcomm_timeprofile import bp as wgcomm_timeprofile_bp
from blueprints . wgcomm_help import bp as wgcomm_help_bp
from blueprints . wgcomm_realtimegetswipe import background_task_realtimegetswipe , background_task_wsudp
from blueprints . wgcomm_realtimegetswipe import bp as wgcomm_realtimeswipe_bp
if 81 - 81: i1 + ooOOO / oOo0O00 * i1iiIII111 * IiIIii11Ii
import hooks
from flask_wtf import CSRFProtect
from flask_cors import CORS
from flask import Flask
import platform
import os
from waitress import serve
if 84 - 84: ooo000 - Ooo0Ooo + iI1iII1I1I1i . IIiIIiIi11I1
from blueprints . wgcomm_face import bp as wgcomm_face_bp
if 98 - 98: I11iiIi11i1I % oOO
if 31 - 31: i1I
if 9 - 9: IiI11Ii111 / oOo0O00 / IiIIii11Ii - I11iiIi11i1I - iI1iII1I1I1i
def fmtyyyymmdd ( val ) :
 return val . strftime ( "%Y-%m-%d" )
 if 16 - 16: i1i1i1111I / i1iiIII111
 if 3 - 3: i1 % i1 % i1i1i1111I . Ii * i1
 if 9 - 9: i1iiIII111
def fmtyyyymmddhhmmss ( val ) :
 return val . strftime ( "%Y-%m-%d %H:%M:%S" )
 if 10 - 10: ooOOO / IIiIIiIi11I1 * oOO / i1I / i1I
 if 61 - 61: Ooo0Ooo - I1I
def fmthhmmss ( val ) :
 return val . strftime ( "%H:%M:%S" )
 if 13 - 13: Ooo0Ooo
 if 46 - 46: iI1iII1I1I1i - Ii * Oo * Ii
def fmthhmm ( val ) :
 return val . strftime ( "%H:%M" )
 if 52 - 52: Oo + I1I / oOO / OooOoo - I1Ii1I1 - ooOOO
def fmtOneToFlag ( val ) :
 if val == 1 :
  oO0 = '√'
 else :
  oO0 = '-'
 return oO0
 if 13 - 13: oOO
 if 2 - 2: i1
vwAppConfigParam . bkrunning = 0
class FlaskApp ( Flask ) :
 def __init__ ( self , * args , ** kwargs ) :
  super ( FlaskApp , self ) . __init__ ( * args , ** kwargs )
  if 22 - 22: IIiIIiIi11I1 - ooo000 / I1Ii1I1 . ooo000
  if 1 - 1: iI1iII1I1I1i + Ooo0Ooo + oOO * IIiIIiIi11I1
 def activate_background_job ( self ) :
  if 20 - 20: I1I + Ii
  print ( '启用 实时提取\r\n' )
  vwAppConfig . vwlog ( '启用 实时提取' )
  Iio0 = threading . Thread ( target = background_task_realtimegetswipe )
  Iio0 . start ( )
  i1i = threading . Thread ( target = background_task_wsudp )
  i1i . start ( )
  if 87 - 87: Oo - i1I
  if 32 - 32: Ii % i1i1i1111I % i1I - I11iiIi11i1I % i1iiIII111
app = FlaskApp ( __name__ )
if 34 - 34: i1iiIII111 * i1
vwAppConfigParam . application = app
if 34 - 34: oOo0O00 / i1iiIII111 - Iii1i . iI1iII1I1I1i
if 80 - 80: i1i1i1111I . I1I % ooOOO % IiIIii11Ii / i1i1i1111I
if 32 - 32: I1Ii1I1 + oOO - oOo0O00
if 79 - 79: Iii1i % oOO * Oo + ooOOO / Oo . oOO
if 20 - 20: IiI11Ii111 + i1iiIII111 / I1I
if 88 - 88: I11iiIi11i1I + ooOOO - i1i1i1111I . Ooo0Ooo * Ii + Iii1i
app . config [ 'SECRET_KEY' ] = "www.wiegand.com.cn"
app . config [ 'SQLALCHEMY_TRACE_MODIFICATIONS' ] = False
app . config [ 'PER_PAGE_COUNT' ] = 100
if 43 - 43: ooOOO * I1Ii1I1
if 95 - 95: Ooo0Ooo % Iii1i % i1i1i1111I . OooOoo
if 70 - 70: IiIIii11Ii
if 75 - 75: Ooo0Ooo / Ii / IiIIii11Ii + IiIIii11Ii . I1I
if 88 - 88: Oo * IiIIii11Ii
import os
try :
 vwAppConfigParam . wgcloudpathdir = os . path . dirname ( os . path . abspath ( __file__ ) )
 if 100 - 100: IiI11Ii111 - OooOoo * I1Ii1I1 / Ooo0Ooo / Iii1i
 if '/' in vwAppConfigParam . wgcloudpathdir :
  vwAppConfigParam . wgcloudpathdir = vwAppConfigParam . wgcloudpathdir + "/"
  vwAppConfigParam . wgcloudphotodir = vwAppConfigParam . wgcloudpathdir + "static/photo/"
 else :
  vwAppConfigParam . wgcloudpathdir = vwAppConfigParam . wgcloudpathdir + "\\"
  vwAppConfigParam . wgcloudphotodir = vwAppConfigParam . wgcloudpathdir + "static\\photo\\"
 vwAppConfigParam . wgcloudpath1001configfileName = '{}wgconfig.ini' . format ( vwAppConfigParam . wgcloudpathdir )
 vwAppConfigParam . wgcloudpath1001vw_logName = '{}vw_log.log' . format ( vwAppConfigParam . wgcloudpathdir )
except Exception as ex2 :
 print ( ex2 )
 if 23 - 23: Ooo0Ooo + i1 * I1Ii1I1 + Oo * Ii - IIiIIiIi11I1
 if 29 - 29: IiIIii11Ii - oOo0O00
 if 30 - 30: I1I . ooo000
 if 43 - 43: ooOOO . I11iiIi11i1I + ooo000
 if 87 - 87: Iii1i + ooOOO . i1I / Ii + Oo
if vwAppConfigParam . bmysql :
 if 77 - 77: i1iiIII111 + IiI11Ii111 - Oo % ooo000
 app . config [ 'SQLALCHEMY_DATABASE_URI' ] = "mysql+pymysql://root:root@127.0.0.1:3306/iccard?charset=utf8mb4"
else :
 if 74 - 74: Ii + Ooo0Ooo
 if 1 - 1: I1I % Ooo0Ooo + i1iiIII111 . i1iiIII111 % Oo
 if 93 - 93: oOo0O00 % Ooo0Ooo * i1iiIII111
 if 52 - 52: oOO + I1I / ooo000 - I1Ii1I1 * i1I % oOo0O00
 dbfilename = vwAppConfigParam . wgcloudpathdir
 pathdir = vwAppConfigParam . wgcloudpathdir [ 0 : - 1 ]
 sql3iccard20231215 = pathdir
 if str ( platform . system ( ) . lower ( ) ) == 'windows' :
  if 52 - 52: oOo0O00 . I1I + i1I - i1iiIII111 % iI1iII1I1I1i
  if 57 - 57: I1I * IIiIIiIi11I1 % I1Ii1I1 * i1i1i1111I
  app . config [ 'SQLALCHEMY_DATABASE_URI' ] = 'sqlite:///{}\\db\\sql3iccard.db?check_same_thread=False' . format ( pathdir )
  if 37 - 37: IiI11Ii111 * i1i1i1111I + oOo0O00 / I1I / OooOoo
  dbfilename = '{}\\db\\sql3iccard.db' . format ( pathdir )
  sql3iccard20231215 = '{}\\static\\wgcomm\\sql3iccard20231215.db' . format ( pathdir )
 elif str ( platform . system ( ) . lower ( ) ) == 'linux' :
  if 4 - 4: i1
  if 61 - 61: iI1iII1I1I1i . i1I - ooo000 / ooo000 - i1
  app . config [ 'SQLALCHEMY_DATABASE_URI' ] = 'sqlite:///{}/db/sql3iccard.db?check_same_thread=False' . format ( pathdir )
  if 19 - 19: Iii1i * Ooo0Ooo . I1Ii1I1 / I11iiIi11i1I * Ii - oOO
  dbfilename = '{}/db/sql3iccard.db' . format ( pathdir )
  sql3iccard20231215 = '{}/static/wgcomm/sql3iccard20231215.db' . format ( pathdir )
 app . config [ 'SQLALCHEMY_TRACK_MODIFICATIONS' ] = False
 import shutil
 try :
  shutil . copyfile ( dbfilename , dbfilename [ 0 : len ( dbfilename ) - 3 ] + (
 datetime . datetime . now ( ) . strftime ( "%Y%m%d_%H%M%S" ) ) + ".bak" )
 except Exception as ex :
  if 32 - 32: iI1iII1I1I1i
  try :
   shutil . copyfile ( sql3iccard20231215 , dbfilename )
  except Exception as ex2 :
   print ( ex2 )
   if 18 - 18: I11iiIi11i1I * IiI11Ii111 % iI1iII1I1I1i + IiI11Ii111
   if 93 - 93: oOO - I1Ii1I1 - IIiIIiIi11I1 * ooOOO - i1
   if 82 - 82: IIiIIiIi11I1 % i1 * ooOOO
app . add_template_filter ( fmtyyyymmdd , 'ymd' )
app . add_template_filter ( fmtyyyymmddhhmmss , 'ymdhms' )
app . add_template_filter ( fmthhmmss , 'hms' )
app . add_template_filter ( fmthhmm , 'hm' )
app . add_template_filter ( fmtOneToFlag , 'OneToFlag' )
if 57 - 57: oOo0O00
db . init_app ( app )
if 31 - 31: i1iiIII111 + i1i1i1111I % OooOoo
if 20 - 20: OooOoo - I1I
if 9 - 9: i1iiIII111 - iI1iII1I1I1i % Ii - I1I
if 54 - 54: Iii1i % ooo000 % Iii1i - IiIIii11Ii
if 39 - 39: oOO - oOO * i1 % IIiIIiIi11I1
csrf . init_app ( app )
if 29 - 29: IIiIIiIi11I1 - ooo000 . i1iiIII111
if 86 - 86: I1Ii1I1 - OooOoo - oOO % ooo000 . i1I % Iii1i
CORS ( app )
if 11 - 11: OooOoo - I1Ii1I1 - ooOOO . i1iiIII111 - iI1iII1I1I1i / i1iiIII111
if 44 - 44: Ooo0Ooo + i1i1i1111I + Iii1i - oOO
app . register_blueprint ( wgcomm_bp )
app . register_blueprint ( wgcomm_priv_bp )
app . register_blueprint ( wgcomm_console_bp )
app . register_blueprint ( wgcomm_center_bp )
app . register_blueprint ( wgcomm_swipe_bp )
app . register_blueprint ( wgcomm_timeprofile_bp )
app . register_blueprint ( wgcomm_help_bp )
app . register_blueprint ( wgcomm_realtimeswipe_bp )
app . register_blueprint ( wgcomm_face_bp )
if 7 - 7: i1i1i1111I / Ii * Iii1i
if 32 - 32: IiI11Ii111 . OooOoo
if 31 - 31: Oo - i1I
if 28 - 28: ooOOO * I1Ii1I1 + IiI11Ii111 % Oo
if 100 - 100: Oo + i1I
if 4 - 4: ooo000 % I1I - i1i1i1111I
if 76 - 76: i1 * oOo0O00 . IiI11Ii111 * i1I . IiIIii11Ii . oOO
app . before_request ( hooks . wgcomm_before_request )
app . errorhandler ( 401 ) ( hooks . wgcomm_401_error )
app . errorhandler ( 404 ) ( hooks . wgcomm_404_error )
app . errorhandler ( 500 ) ( hooks . wgcomm_500_error )
if 55 - 55: i1i1i1111I + i1iiIII111 % Ooo0Ooo . Oo - IiIIii11Ii - iI1iII1I1I1i
if 91 - 91: I1Ii1I1 - I11iiIi11i1I
CSRFProtect ( app )
if 84 - 84: oOO % iI1iII1I1I1i - Ooo0Ooo
print ( "启动 专业门禁管理软件" )
print ( "http://localhost:61085" )
vwAppConfigParam . extfunc5678_timeprofile = 0
vwAppConfigParam . extfunc5678_photo = 0
vwAppConfigParam . extfunc5678_face = 0
if 94 - 94: i1iiIII111 + i1i1i1111I / iI1iII1I1I1i + iI1iII1I1I1i / i1I
if 79 - 79: i1iiIII111 - IIiIIiIi11I1 . I1Ii1I1 + I1I - ooOOO + i1iiIII111
if 36 - 36: ooOOO * Iii1i % I1I % i1 . Ooo0Ooo
if 63 - 63: IIiIIiIi11I1 / IIiIIiIi11I1 * Iii1i - oOo0O00 . i1
if 52 - 52: oOo0O00 / i1I * IIiIIiIi11I1 + I11iiIi11i1I % Ooo0Ooo + oOO
if 43 - 43: iI1iII1I1I1i * oOo0O00 + ooOOO
if 30 - 30: I1I
if 41 - 41: oOO
if 98 - 98: I1I / IIiIIiIi11I1 / i1I + IiI11Ii111 % Oo + I1I
if 38 - 38: I1Ii1I1 + oOo0O00
if 2 - 2: OooOoo % Ii + oOO . OooOoo + IIiIIiIi11I1 * Oo
if 2 - 2: IIiIIiIi11I1 + iI1iII1I1I1i - I1Ii1I1 + ooOOO . IIiIIiIi11I1
if 15 - 15: ooo000
if 63 - 63: i1I
if 81 - 81: OooOoo . i1I / i1i1i1111I + Oo / Ooo0Ooo % IiI11Ii111
if 77 - 77: I11iiIi11i1I / iI1iII1I1I1i - oOo0O00 - Ooo0Ooo % oOo0O00
if 73 - 73: IiI11Ii111 . Oo * I1I / i1i1i1111I + I1Ii1I1
if 31 - 31: i1i1i1111I % I1Ii1I1
vwAppConfigParam . ver = "Vw3000 v9.27 2024-08-29"
if 1 - 1: IiI11Ii111 - oOo0O00 - i1 . oOo0O00
vwAppConfigParam . ver = "Vw3000 v9.28 2024-09-17"
vwAppConfigParam . ver = "Vw3000 v9.28 2024-09-22"
if 91 - 91: iI1iII1I1I1i * i1 . ooOOO
if 81 - 81: I1I * Oo - i1 % OooOoo * ooOOO
if 19 - 19: Ii
if 22 - 22: i1I % iI1iII1I1I1i + Oo
if 60 - 60: ooo000 + I11iiIi11i1I + IIiIIiIi11I1 % i1i1i1111I - Ii % Ooo0Ooo
if 95 - 95: ooOOO % i1i1i1111I . i1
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
if 91 - 91: IIiIIiIi11I1 - i1 - iI1iII1I1I1i
if 71 - 71: I1I - IiI11Ii111
if 66 - 66: i1i1i1111I / Ooo0Ooo + I11iiIi11i1I + Iii1i + oOo0O00 + i1I
if 75 - 75: OooOoo - oOO - IiIIii11Ii - oOO + ooo000 % iI1iII1I1I1i
if 42 - 42: i1 * i1I
if 50 - 50: Ii - i1iiIII111
if 96 - 96: ooo000 * OooOoo - Ii - OooOoo
cp = configparser . ConfigParser ( allow_no_value = True )
cp . read ( vwAppConfigParam . wgcloudpath1001configfileName , encoding = "utf-8-sig" )
if cp . has_section ( 'wgconf' ) :
 config = cp . items ( "wgconf" )
 if 65 - 65: Oo + Oo - iI1iII1I1I1i % OooOoo . Ooo0Ooo
 if 84 - 84: IIiIIiIi11I1 . ooOOO
 if 44 - 44: ooo000 * i1i1i1111I * oOO + i1iiIII111 - IIiIIiIi11I1
 if 70 - 70: IiI11Ii111
 if 9 - 9: oOo0O00 * i1
 if 96 - 96: Ooo0Ooo
 if 13 - 13: Oo * I1Ii1I1 - oOo0O00 * Ii . Ii + oOo0O00
 if cp . has_option ( 'wgconf' , 'extfunc5678_forceopenWarn' ) :
  vwAppConfigParam . extfunc5678_forceopenWarn = int ( cp [ 'wgconf' ] [ 'extfunc5678_forceopenWarn' ] ) > 0
  if 46 - 46: OooOoo - I11iiIi11i1I / Ooo0Ooo
 if cp . has_option ( 'wgconf' , 'extfunc5678_RealtimeGetSwipe' ) :
  vwAppConfigParam . extfunc5678_RealtimeGetSwipe = int ( cp [ 'wgconf' ] [ 'extfunc5678_RealtimeGetSwipe' ] ) > 0
  if 73 - 73: I1Ii1I1 / i1i1i1111I / ooo000 % i1 % i1I - OooOoo
 if cp . has_option ( 'wgconf' , 'cloudserverPort' ) :
  vwAppConfigParam . dataserverPort = int ( cp [ 'wgconf' ] [ 'cloudserverPort' ] )
 if cp . has_option ( 'wgconf' , 'device_face' ) :
  value = int ( cp [ 'wgconf' ] [ 'device_face' ] )
  if value == 1 :
   vwAppConfigParam . extfunc5678_photo = 1
   vwAppConfigParam . extfunc5678_face = 1
   if 30 - 30: ooOOO * ooOOO - Iii1i * iI1iII1I1I1i
if vwAppConfigParam . extfunc5678_RealtimeGetSwipe :
 app . activate_background_job ( )
 if 37 - 37: I1Ii1I1 % iI1iII1I1I1i . i1I + Ooo0Ooo + ooOOO * iI1iII1I1I1i
if 1 > 0 :
 if 39 - 39: IIiIIiIi11I1 - Oo
 if 31 - 31: IiIIii11Ii % oOo0O00 % oOo0O00 * Iii1i
 if 85 - 85: Iii1i + Ii % IIiIIiIi11I1 % oOo0O00
 serve ( app , host = '0.0.0.0' , port = 61085 , threads = 50 )
# dd678faae9ac167bc83abf78e5cb2f3f0688d3a3
