import json
import threading
import time
from queue import Queue
if 82 - 82: Iii1i
# from autobahn.twisted import WebSocketServerFactory, WebSocketClientProtocol, WebSocketClientFactory
from flask import Blueprint , render_template , request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import or_ , and_
if 87 - 87: Ii % i1i1i1111I . Oo / OooOoo * I1Ii1I1 - I1I
if 81 - 81: i1 + ooOOO / oOo0O00 * i1iiIII111 * IiIIii11Ii
from vwAppConfigParam import vwAppConfigParam
from blueprints . wgcomm_console import WGControllerCenter2023 , checkConnectedSingle
from exts import db
from decorators import login_required
from models . iccard import *
import vwAppConfig
__all__ = [
 "bp" ,
 "background_task_realtimegetswipe" ,
 "background_task_wsudp" ,
 "background_task_checkControllerConnected" ,

# OOoo - OOOoo0Ooooo * IiII1I1I1i1 * IIiIIiIi11I1 * I11iiIi11i1I / oOO
]
bp = Blueprint ( 'wgcomm_realtimegetswipe' , __name__ , url_prefix = '/' )
if 31 - 31: i1I
if 9 - 9: IiI11Ii111 / oOo0O00 / IiIIii11Ii - I11iiIi11i1I - IiII1I1I1i1
if 16 - 16: i1i1i1111I / i1iiIII111
if 3 - 3: i1 % i1 % i1i1i1111I . Ii * i1
if 9 - 9: i1iiIII111
if 10 - 10: ooOOO / IIiIIiIi11I1 * oOO / i1I / i1I
if 61 - 61: OOOoo0Ooooo - I1I
if 13 - 13: OOOoo0Ooooo
if 46 - 46: IiII1I1I1i1 - Ii * Oo * Ii
if 52 - 52: Oo + I1I / oOO / OooOoo - I1Ii1I1 - ooOOO
if 60 - 60: IiII1I1I1i1 . oOO
if 13 - 13: oOO
if 2 - 2: i1
if 22 - 22: IIiIIiIi11I1 - OOoo / I1Ii1I1 . OOoo
if 1 - 1: IiII1I1I1i1 + OOOoo0Ooooo + oOO * IIiIIiIi11I1
if 20 - 20: I1I + Ii
if 75 - 75: Ii % i1iiIII111 * Ii . IIiIIiIi11I1 % I11iiIi11i1I % I1Ii1I1
if 8 - 8: I1Ii1I1 . IiI11Ii111 . i1 . Oo - i1I
if 32 - 32: Ii % i1i1i1111I % i1I - I11iiIi11i1I % i1iiIII111
if 34 - 34: i1iiIII111 * i1
if 34 - 34: oOo0O00 / i1iiIII111 - Iii1i . IiII1I1I1i1
if 80 - 80: i1i1i1111I . I1I % ooOOO % IiIIii11Ii / i1i1i1111I
if 32 - 32: I1Ii1I1 + oOO - oOo0O00
if 79 - 79: Iii1i % oOO * Oo + ooOOO / Oo . oOO
if 20 - 20: IiI11Ii111 + i1iiIII111 / I1I
if 88 - 88: I11iiIi11i1I + ooOOO - i1i1i1111I . OOOoo0Ooooo * Ii + Iii1i
if 43 - 43: ooOOO * I1Ii1I1
if 95 - 95: OOOoo0Ooooo % Iii1i % i1i1i1111I . OooOoo
if 70 - 70: IiIIii11Ii
if 75 - 75: OOOoo0Ooooo / Ii / IiIIii11Ii + IiIIii11Ii . I1I
if 88 - 88: Oo * IiIIii11Ii
if 100 - 100: IiI11Ii111 - OooOoo * I1Ii1I1 / OOOoo0Ooooo / Iii1i
if 23 - 23: OOOoo0Ooooo + i1 * I1Ii1I1 + Oo * Ii - IIiIIiIi11I1
if 29 - 29: IiIIii11Ii - oOo0O00
if 30 - 30: I1I . OOoo
if 43 - 43: ooOOO . I11iiIi11i1I + OOoo
if 87 - 87: Iii1i + ooOOO . i1I / Ii + Oo
if 77 - 77: i1iiIII111 + IiI11Ii111 - Oo % OOoo
if 74 - 74: Ii + OOOoo0Ooooo
if 1 - 1: I1I % OOOoo0Ooooo + i1iiIII111 . i1iiIII111 % Oo
if 93 - 93: oOo0O00 % OOOoo0Ooooo * i1iiIII111
if 52 - 52: oOO + I1I / OOoo - I1Ii1I1 * i1I % oOo0O00
if 52 - 52: oOo0O00 . I1I + i1I - i1iiIII111 % IiII1I1I1i1
if 57 - 57: I1I * IIiIIiIi11I1 % I1Ii1I1 * i1i1i1111I
if 37 - 37: IiI11Ii111 * i1i1i1111I + oOo0O00 / I1I / OooOoo
if 4 - 4: i1
if 61 - 61: IiII1I1I1i1 . i1I - OOoo / OOoo - i1
iIi = Queue ( )
class I1 :
 arrf_RecordFlashLocmax = dict ( )
 arrusersByCardNO = None
 arrdoorcontollersBySNDoor = None
 arrusercardChangeTimeLoadTime = 0
 arrdoorcontollersBySNDoorLoadTime = 0
 arrcontrollerSN = [ ]
 if 32 - 32: IiII1I1I1i1
def background_task_realtimegetswipe ( ) :
 if 18 - 18: I11iiIi11i1I * IiI11Ii111 % IiII1I1I1i1 + IiI11Ii111
 if 93 - 93: oOO - I1Ii1I1 - IIiIIiIi11I1 * ooOOO - i1
 if 82 - 82: IIiIIiIi11I1 % i1 * ooOOO
 if 57 - 57: oOo0O00
 if 31 - 31: i1iiIII111 + i1i1i1111I % OooOoo
 if 20 - 20: OooOoo - I1I
 if 9 - 9: i1iiIII111 - IiII1I1I1i1 % Ii - I1I
 if 54 - 54: Iii1i % OOoo % Iii1i - IiIIii11Ii
 if 39 - 39: oOO - oOO * i1 % IIiIIiIi11I1
 if 29 - 29: IIiIIiIi11I1 - OOoo . i1iiIII111
 if 86 - 86: I1Ii1I1 - OooOoo - oOO % OOoo . i1I % Iii1i
 if 11 - 11: OooOoo - I1Ii1I1 - ooOOO . i1iiIII111 - IiII1I1I1i1 / i1iiIII111
 if 44 - 44: OOOoo0Ooooo + i1i1i1111I + Iii1i - oOO
 if 7 - 7: i1i1i1111I / Ii * Iii1i
 if 32 - 32: IiI11Ii111 . OooOoo
 if 31 - 31: Oo - i1I
 if 28 - 28: ooOOO * I1Ii1I1 + IiI11Ii111 % Oo
 if 100 - 100: Oo + i1I
 if 4 - 4: OOoo % I1I - i1i1i1111I
 if 76 - 76: i1 * oOo0O00 . IiI11Ii111 * i1I . IiIIii11Ii . oOO
 if 55 - 55: i1i1i1111I + i1iiIII111 % OOOoo0Ooooo . Oo - IiIIii11Ii - IiII1I1I1i1
 if 91 - 91: I1Ii1I1 - I11iiIi11i1I
 if 84 - 84: oOO % IiII1I1I1i1 - OOOoo0Ooooo
 if 94 - 94: i1iiIII111 + i1i1i1111I / IiII1I1I1i1 + IiII1I1I1i1 / i1I
 if 79 - 79: i1iiIII111 - IIiIIiIi11I1 . I1Ii1I1 + I1I - ooOOO + i1iiIII111
 if 36 - 36: ooOOO * Iii1i % I1I % i1 . OOOoo0Ooooo
 if 63 - 63: IIiIIiIi11I1 / IIiIIiIi11I1 * Iii1i - oOo0O00 . i1
 if 52 - 52: oOo0O00 / i1I * IIiIIiIi11I1 + I11iiIi11i1I % OOOoo0Ooooo + oOO
 if 43 - 43: IiII1I1I1i1 * oOo0O00 + ooOOO
 if 30 - 30: I1I
 if 41 - 41: oOO
 if 98 - 98: I1I / IIiIIiIi11I1 / i1I + IiI11Ii111 % Oo + I1I
 if 38 - 38: I1Ii1I1 + oOo0O00
 if 2 - 2: OooOoo % Ii + oOO . OooOoo + IIiIIiIi11I1 * Oo
 if 2 - 2: IIiIIiIi11I1 + IiII1I1I1i1 - I1Ii1I1 + ooOOO . IIiIIiIi11I1
 if 15 - 15: OOoo
 if 63 - 63: i1I
 if 81 - 81: OooOoo . i1I / i1i1i1111I + Oo / OOOoo0Ooooo % IiI11Ii111
 if 77 - 77: I11iiIi11i1I / IiII1I1I1i1 - oOo0O00 - OOOoo0Ooooo % oOo0O00
 if 73 - 73: IiI11Ii111 . Oo * I1I / i1i1i1111I + I1Ii1I1
 if 31 - 31: i1i1i1111I % I1Ii1I1
 if 1 - 1: IiI11Ii111 - oOo0O00 - i1 . oOo0O00
 if 91 - 91: IiII1I1I1i1 * i1 . ooOOO
 if 81 - 81: I1I * Oo - i1 % OooOoo * ooOOO
 if 19 - 19: Ii
 if 22 - 22: i1I % IiII1I1I1i1 + Oo
 if 60 - 60: OOoo + I11iiIi11i1I + IIiIIiIi11I1 % i1i1i1111I - Ii % OOOoo0Ooooo
 if 95 - 95: ooOOO % i1i1i1111I . i1
 if 87 - 87: Iii1i % ooOOO * Ii % IIiIIiIi11I1 / I11iiIi11i1I
 if 84 - 84: I1Ii1I1 + OOOoo0Ooooo % IIiIIiIi11I1 * i1i1i1111I
 if 61 - 61: i1iiIII111 - Oo + I1Ii1I1
 if 43 - 43: IIiIIiIi11I1 * OOoo + Ii % IiII1I1I1i1
 if 12 - 12: i1iiIII111 + OOoo . I11iiIi11i1I
 if 1 - 1: IiII1I1I1i1 % Ii - I11iiIi11i1I / IiI11Ii111 + IiII1I1I1i1 - Ii
 if 27 - 27: OooOoo % IiII1I1I1i1 + IIiIIiIi11I1
 if 16 - 16: IiI11Ii111
 if 31 - 31: oOo0O00 / Iii1i % OOOoo0Ooooo % i1 . IiII1I1I1i1 . Oo
 if 83 - 83: oOo0O00 - I11iiIi11i1I
 if 91 - 91: IIiIIiIi11I1 - i1 - IiII1I1I1i1
 if 71 - 71: I1I - IiI11Ii111
 if 66 - 66: i1i1i1111I / OOOoo0Ooooo + I11iiIi11i1I + Iii1i + oOo0O00 + i1I
 if 75 - 75: OooOoo - oOO - IiIIii11Ii - oOO + OOoo % IiII1I1I1i1
 if 42 - 42: i1 * i1I
 if 50 - 50: Ii - i1iiIII111
 if 96 - 96: OOoo * OooOoo - Ii - OooOoo
 if 65 - 65: Oo + Oo - IiII1I1I1i1 % OooOoo . OOOoo0Ooooo
 if 84 - 84: IIiIIiIi11I1 . ooOOO
 if 44 - 44: OOoo * i1i1i1111I * oOO + i1iiIII111 - IIiIIiIi11I1
 if 70 - 70: IiI11Ii111
 if 9 - 9: oOo0O00 * i1
 if 96 - 96: OOOoo0Ooooo
 if 13 - 13: Oo * I1Ii1I1 - oOo0O00 * Ii . Ii + oOo0O00
 if 46 - 46: OooOoo - I11iiIi11i1I / OOOoo0Ooooo
 if 73 - 73: I1Ii1I1 / i1i1i1111I / OOoo % i1 % i1I - OooOoo
 if 30 - 30: ooOOO * ooOOO - Iii1i * IiII1I1I1i1
 if 37 - 37: I1Ii1I1 % IiII1I1I1i1 . i1I + OOOoo0Ooooo + ooOOO * IiII1I1I1i1
 if 39 - 39: IIiIIiIi11I1 - Oo
 if 31 - 31: IiIIii11Ii % oOo0O00 % oOo0O00 * Iii1i
 if 85 - 85: Iii1i + Ii % IIiIIiIi11I1 % oOo0O00
 if 100 - 100: IiIIii11Ii % i1
 if 82 - 82: ooOOO % OooOoo
 if 81 - 81: Ii
 if 40 - 40: i1I . OooOoo + oOo0O00 . i1iiIII111
 if 96 - 96: I1I / oOO / I11iiIi11i1I + I11iiIi11i1I
 if 35 - 35: IIiIIiIi11I1 + oOo0O00
 with vwAppConfigParam . application . app_context ( ) :
  if 96 - 96: IiII1I1I1i1 . OooOoo . i1
  if 87 - 87: OOoo * IiIIii11Ii % OOoo . ooOOO . Oo % IiII1I1I1i1
  if 48 - 48: ooOOO * OOoo % IiIIii11Ii * i1 . Iii1i - IiI11Ii111
  if 72 - 72: i1 % i1i1i1111I * IiII1I1I1i1
  if 90 - 90: OOOoo0Ooooo * OooOoo . Ii
  if 5 - 5: Oo - i1 . oOO
  if 18 - 18: IiIIii11Ii - oOO * i1I - OooOoo
  if 54 - 54: IIiIIiIi11I1 . OOOoo0Ooooo % Ii + IiIIii11Ii * IiII1I1I1i1 / IiII1I1I1i1
  if 31 - 31: IiIIii11Ii . IiIIii11Ii % Ii
  if 51 - 51: Oo / i1i1i1111I - I1I
  if 83 - 83: Iii1i % i1iiIII111 . OooOoo / I1I % oOO . I1I
  if 76 - 76: i1iiIII111 / OooOoo
  if 77 - 77: ooOOO
  vwAppConfig . setcontrollerdoorChangeTime ( )
  iIii1iiiIi ( )
  if 76 - 76: I1Ii1I1 . Ii + OooOoo
  if 95 - 95: Oo % i1i1i1111I * IiII1I1I1i1 - IiIIii11Ii
  if 66 - 66: IiII1I1I1i1 . i1 % Ii % I11iiIi11i1I * oOo0O00
  if 59 - 59: Ii . OOoo - Oo - IiII1I1I1i1 - i1i1i1111I . i1iiIII111
  iI11 = time . time ( ) + 5
  while True :
   if 75 - 75: i1iiIII111 * IiI11Ii111 - oOo0O00 % I11iiIi11i1I - IiI11Ii111
   try :
    oo0000oOOoOOO = iIi . get ( block = False )
    if oo0000oOOoOOO :
     OoOOO0OOo0Ooo ( oo0000oOOoOOO )
     iIi . task_done ( )
   except Exception as ii11Ii1i :
    pass
    if 76 - 76: i1iiIII111 % Oo * IiIIii11Ii - OOOoo0Ooooo * Ii
    if 37 - 37: IiIIii11Ii + i1I . I1I % IIiIIiIi11I1 / i1
    if 14 - 14: IiIIii11Ii % ooOOO . i1I
   time . sleep ( 0.1 )
   if 29 - 29: IiI11Ii111 % oOO % IiI11Ii111 . ooOOO
   if time . time ( ) > iI11 :
    iI11 = time . time ( ) + 5
    iIii1iiiIi ( )
    if 4 - 4: oOo0O00 + i1iiIII111
    if 45 - 45: I1Ii1I1
    if 19 - 19: OOoo * OooOoo . Iii1i * I11iiIi11i1I . I1I
    if 49 - 49: i1iiIII111 - IiIIii11Ii / i1iiIII111 + i1I
    if 77 - 77: Ii
    if 20 - 20: Ii % i1i1i1111I
    if 35 - 35: OOOoo0Ooooo * IiI11Ii111 - OOOoo0Ooooo - ooOOO
    if 28 - 28: IiIIii11Ii . Oo - i1I + I11iiIi11i1I - oOo0O00
    if 6 - 6: IiI11Ii111 - Ii
    if 1 - 1: I1I + OooOoo
    if 98 - 98: i1iiIII111 + Iii1i . IIiIIiIi11I1
    if 96 - 96: OooOoo / oOO - i1 * I11iiIi11i1I
    if 72 - 72: i1i1i1111I + Ii - Iii1i - i1i1i1111I - i1I + OOOoo0Ooooo
    if 74 - 74: OOOoo0Ooooo * Oo + Iii1i - i1iiIII111
    if 22 - 22: IiIIii11Ii - OOOoo0Ooooo . i1 . i1I - OOoo
    if 68 - 68: OOoo
    if 40 - 40: i1 + I1Ii1I1 + I11iiIi11i1I . Oo * I11iiIi11i1I % I1I
    if 100 - 100: OooOoo + Oo / OooOoo
    if 33 - 33: IiI11Ii111 / OooOoo
    if 98 - 98: I1Ii1I1 . IIiIIiIi11I1 * i1I - IiII1I1I1i1 % i1I * IiI11Ii111
    if 42 - 42: OooOoo + i1i1i1111I - IiII1I1I1i1 - oOo0O00 * i1I + Ii
    if 46 - 46: oOo0O00 . IiII1I1I1i1 - Ii . oOo0O00 + i1i1i1111I
    if 83 - 83: IiI11Ii111
    if 77 - 77: IiII1I1I1i1 - oOO % Ii * i1I - I1I
    if 42 - 42: I11iiIi11i1I - Ii / Oo - i1i1i1111I + I11iiIi11i1I
    if 83 - 83: i1 . IiII1I1I1i1
    if 57 - 57: IiI11Ii111 % IiIIii11Ii / oOo0O00 + OOOoo0Ooooo - i1iiIII111
    if 87 - 87: i1iiIII111 . i1iiIII111 . oOO . OOoo * oOo0O00
    if 33 - 33: IiI11Ii111 * i1iiIII111 / i1I . OooOoo * oOo0O00 + OOoo
def i1I1Ii ( doorDst ) :
 if 86 - 86: I11iiIi11i1I * OOOoo0Ooooo . IiIIii11Ii % IiIIii11Ii . I1Ii1I1 + I1I
 Ooooo = WGControllerCenter2023 ( )
 if 38 - 38: I11iiIi11i1I
 Ii1Iiii11i1 = ""
 for oO00oO0O in doorDst :
  Ii1Iiii11i1 += str ( oO00oO0O ) + ","
 Ii1Iiii11i1 += '0'
 if 97 - 97: i1 - i1 % IIiIIiIi11I1 + IiIIii11Ii / i1I * IiII1I1I1i1
 O00Ooo0o ( )
 if 33 - 33: IIiIIiIi11I1
 o0oOooOO0oOoo = db . session . query ( TBController . f_ControllerID , TBController . f_ControllerSN , TBDoor . f_DoorNO ,
 TBDoor . f_DoorID ) . join ( TBDoor ,
 TBDoor . f_ControllerID == TBController . f_ControllerID )
 OO = o0oOooOO0oOoo . all ( )
 if 7 - 7: IiIIii11Ii % OOoo / IiIIii11Ii . i1
 for oO00oO0O in OO :
  I11 = oO00oO0O . f_ControllerSN
  ooOO = oO00oO0O . f_DoorNO
  if 90 - 90: IIiIIiIi11I1 * IiII1I1I1i1
  if I11 not in Ooooo . getswipeSN :
   if oO00oO0O . f_DoorID in doorDst :
    iI = oO00oO0O . f_ControllerID
    Ooooo . getswipeSN . append ( I11 )
    i111IiIiIi = threading . Thread ( target = checkConnectedSingle , args = ( I11 , iI , Ooooo ) )
    i111IiIiIi . start ( )
 i11IiiI1 = time . time ( )
 while time . time ( ) < i11IiiI1 + 10 :
  if len ( Ooooo . getswipeSNConnectedOK ) + len ( Ooooo . getswipeSNFailed ) == len ( Ooooo . getswipeSN ) :
   break
  time . sleep ( 0.1 )
  if 69 - 69: I11iiIi11i1I
  if 74 - 74: OooOoo * oOo0O00
 oOo0Oo00o0O = 0
 if 9 - 9: I11iiIi11i1I % oOO % OOoo . Ii - OOoo
 if 48 - 48: Iii1i * i1i1i1111I + IiIIii11Ii
 if 31 - 31: Oo * i1iiIII111 % Ii / oOO + I1Ii1I1 + IiII1I1I1i1
 if 90 - 90: I1Ii1I1 * i1i1i1111I / IiII1I1I1i1 * Ii
 if len ( Ooooo . getswipeSNConnectedOK ) > 0 :
  for oo in range ( len ( Ooooo . getswipeSNConnectedOK ) ) :
   iI = Ooooo . getswipeIdConnectedOK [ oo ]
   I11 = Ooooo . getswipeSNConnectedOK [ oo ]
   if 6 - 6: I11iiIi11i1I + oOO - IIiIIiIi11I1
   ooOOo0OOoOOO = - 1
   OoO0OO0 = TDSwiperecord2022 . query . filter_by ( f_ControllerSN = I11 ) . order_by (
 TDSwiperecord2022 . f_RecID . desc ( ) ) . first ( )
   oOoO0o0OOooO0 = None
   if OoO0OO0 :
    if 38 - 38: IiI11Ii111 - OOOoo0Ooooo * I1Ii1I1
    if 89 - 89: IiII1I1I1i1 + IiIIii11Ii . OOOoo0Ooooo % ooOOO
    ooOOo0OOoOOO = OoO0OO0 . f_RecordFlashLoc - 1
    oOoO0o0OOooO0 = OoO0OO0 . f_ReadDate
    I1 . arrf_RecordFlashLocmax [ I11 ] = OoO0OO0 . f_RecordFlashLoc
    if 82 - 82: i1i1i1111I
    if 86 - 86: IiIIii11Ii - I1Ii1I1 % OooOoo . IiII1I1I1i1 % OooOoo . i1i1i1111I
    if 31 - 31: IiIIii11Ii + i1I - IiI11Ii111 . IiII1I1I1i1 / IiIIii11Ii + IiII1I1I1i1
    if 98 - 98: i1I
    if 18 - 18: OOoo + ooOOO + Oo / I1Ii1I1 . IIiIIiIi11I1
    if 67 - 67: Oo % ooOOO + IiII1I1I1i1 * I1I
    if 79 - 79: IIiIIiIi11I1 * Oo / OooOoo
    if 10 - 10: IiII1I1I1i1 / i1iiIII111 . IiIIii11Ii * i1i1i1111I
    if 71 - 71: oOo0O00 + I1Ii1I1 / I11iiIi11i1I + Oo / I1I
    if 18 - 18: Iii1i - IiIIii11Ii
    if 71 - 71: IiII1I1I1i1 + OooOoo % i1i1i1111I % oOo0O00 . OOoo
    if 92 - 92: I11iiIi11i1I - OOOoo0Ooooo - i1i1i1111I % i1iiIII111 / i1i1i1111I * IiII1I1I1i1
   i111IiIiIi = threading . Thread ( target = O000 , args = ( I11 , iI , Ooooo , ooOOo0OOoOOO , oOoO0o0OOooO0 ) )
   i111IiIiIi . start ( )
   if 24 - 24: I11iiIi11i1I - Ii
   if 16 - 16: oOo0O00 / I1Ii1I1 / i1 + I11iiIi11i1I + oOo0O00
   if 11 - 11: oOO / OooOoo + oOo0O00
   if 79 - 79: I11iiIi11i1I . I1Ii1I1 * i1I % I1Ii1I1 / IiI11Ii111
   if 93 - 93: i1I + Iii1i . Ii . i1I * ooOOO
   if 84 - 84: OOOoo0Ooooo % IiI11Ii111
   if 82 - 82: IIiIIiIi11I1
   if 81 - 81: oOo0O00 + i1 - OOoo * IiII1I1I1i1 + i1i1i1111I
   if 89 - 89: I1Ii1I1
 OOoO0oO0O = time . time ( ) + vwAppConfigParam . uploadpri_timeout_second + ( oOo0Oo00o0O / 1000 ) * 2
 while time . time ( ) < OOoO0oO0O :
  if len ( Ooooo . recvsn ) > 0 :
   Ooooo . recvsn . clear ( )
   if 94 - 94: OooOoo - I11iiIi11i1I + oOO
   IIiII = time . time ( ) + vwAppConfigParam . uploadpri_timeout_second
   if IIiII > OOoO0oO0O :
    OOoO0oO0O = IIiII
  if len ( Ooooo . arrswipe ) == 0 :
   if len ( Ooooo . getswipeSNOK ) + len ( Ooooo . getswipeSNFailed ) == len ( Ooooo . getswipeSN ) :
    break
   time . sleep ( 0.1 )
  while len ( Ooooo . arrswipe ) > 0 :
   if 32 - 32: Ii . oOo0O00
   oO00oO0O = Ooooo . arrswipe . pop ( )
   OoO00 ( oO00oO0O [ 'sn' ] , oO00oO0O [ 'arrRecords' ] , I1 . arrusersByCardNO , I1 . arrdoorcontollersBySNDoor )
   if 41 - 41: IIiIIiIi11I1 / I11iiIi11i1I
   if 60 - 60: IIiIIiIi11I1 + i1i1i1111I . I11iiIi11i1I - IiII1I1I1i1
   if 31 - 31: IiIIii11Ii % Ii
   if 7 - 7: IiI11Ii111 - IIiIIiIi11I1 * oOo0O00
   if 69 - 69: Oo
   if 56 - 56: IiIIii11Ii + OOoo
 oo00oO0O = [ ]
 II1I111iii = [ ]
 O0Ooo00 = [ ]
 ooI1Ii11iI1 = [ ]
 for o00O0O00 in doorDst :
  Ii1Iiii11i1 += str ( o00O0O00 ) + ","
  for oO00oO0O in OO :
   I11 = oO00oO0O . f_ControllerSN
   if 69 - 69: i1I * IIiIIiIi11I1 + IiIIii11Ii . i1iiIII111
   if 87 - 87: OOOoo0Ooooo
   if o00O0O00 == oO00oO0O . f_DoorID :
    oOO000o0o0O = - 1
    try :
     oOO000o0o0O = Ooooo . getswipeSNOK . index ( I11 )
    except :
     oOO000o0o0O = - 1
     if 22 - 22: IiI11Ii111 * OooOoo - i1 * i1I . Oo
    if oOO000o0o0O >= 0 :
     oo00oO0O . append ( o00O0O00 )
     II1I111iii . append ( Ooooo . getswipeSNRecordNum [ oOO000o0o0O ] )
    else :
     try :
      oOO000o0o0O = Ooooo . getswipeSNConnectedOK . index ( I11 )
     except :
      oOO000o0o0O = - 1
     if oOO000o0o0O < 0 :
      O0Ooo00 . append ( o00O0O00 )
     else :
      ooI1Ii11iI1 . append ( o00O0O00 )
      if 25 - 25: IiII1I1I1i1
 return { "doorID_OK" : oo00oO0O , "doorID_GetSwipeNum" : II1I111iii ,
 "doorID_NotConnected" : O0Ooo00 , "doorID_Fail" : ooI1Ii11iI1 }
 if 41 - 41: OOOoo0Ooooo / I1I * I11iiIi11i1I - IiI11Ii111
 if 61 - 61: Ii * OooOoo * I1I % i1iiIII111 % IIiIIiIi11I1 * I11iiIi11i1I
def O000 ( sn , conid , wgcondata , iGotLastIndex , lastrecordtime ) :
 vwAppConfig . wglog ( "getswipeSingle4Realtime  sn={} conid={}  start" . format ( sn , conid ) )
 if 49 - 49: IiII1I1I1i1 / i1iiIII111 % oOO
 OOooO0OoOO0 = 10
 if 27 - 27: IIiIIiIi11I1 * IIiIIiIi11I1 + oOO + ooOOO * Oo + i1I
 if 87 - 87: OOoo - OooOoo + Ii + i1i1i1111I + IiIIii11Ii
 if 57 - 57: IIiIIiIi11I1 + I1I / ooOOO % ooOOO % Oo / IiI11Ii111
 if 95 - 95: i1 / I11iiIi11i1I . i1 / Oo . OOOoo0Ooooo
 if 43 - 43: Oo - OooOoo * oOO . OOOoo0Ooooo / IIiIIiIi11I1 * IIiIIiIi11I1
 if 84 - 84: i1iiIII111 + oOo0O00
 if 83 - 83: i1i1i1111I
 if 84 - 84: oOO / Ii * OOOoo0Ooooo / Ii / OOoo
 if 64 - 64: oOo0O00 * Ii
 if 2 - 2: IiI11Ii111 % i1iiIII111 . oOo0O00
 if 59 - 59: I11iiIi11i1I % OooOoo - IiII1I1I1i1 % I1I + i1iiIII111 . I1Ii1I1
 if 94 - 94: ooOOO * I1Ii1I1 * i1iiIII111 . oOo0O00
 if 73 - 73: I1Ii1I1 / OOoo % I11iiIi11i1I - i1i1i1111I + Oo - I1Ii1I1
 if 18 - 18: i1 + ooOOO . i1 - IiII1I1I1i1
 if 97 - 97: oOo0O00 + i1I % Iii1i
 Ooo0oOOoO000O = 1000
 I1iiiIi = 300000 / Ooo0oOOoO000O
 O00O00oo = 1
 I1Ii1ii11i = 0
 i1Ii1i1 = False
 oOoOo0OO0o = 0
 OoOOo0o0ooOO0 = 0
 iIiOo00 = - 1
 ooOOo0OOoOOO = - 1
 OOooO0OoOO0 = 6000
 if 83 - 83: OOoo + OOoo - i1i1i1111I - oOO
 Ii1 = [ ]
 ooooOO000O0Oo = 0
 IiIi1ii = 0
 if 85 - 85: Iii1i % I1I / Oo . IiI11Ii111
 ooOOo0OOoOOO = iGotLastIndex
 if 5 - 5: Ii % Ii / IiII1I1I1i1 - i1
 if 70 - 70: OooOoo . I11iiIi11i1I
 if 38 - 38: i1I * i1iiIII111
 if 74 - 74: i1iiIII111 * oOo0O00 / I11iiIi11i1I / OOOoo0Ooooo / oOo0O00
 if 36 - 36: oOO
 if 76 - 76: OOOoo0Ooooo / IIiIIiIi11I1 % IiIIii11Ii . OOoo * i1iiIII111 % OOOoo0Ooooo
 if 53 - 53: OOoo + I1Ii1I1
 if 97 - 97: i1 - oOo0O00 / OooOoo * Ii - oOO
 if 53 - 53: I11iiIi11i1I % OOoo / ooOOO / I1I
 if 43 - 43: IiII1I1I1i1 . i1i1i1111I + I1I % ooOOO . IiI11Ii111 - IiI11Ii111
 if 6 - 6: I1I
 if 98 - 98: oOO * IIiIIiIi11I1 / i1iiIII111 / Iii1i + I1I
 if 25 - 25: IIiIIiIi11I1 . IiI11Ii111 / I1I * i1 - i1iiIII111 % oOo0O00
 if 49 - 49: IiIIii11Ii % ooOOO + I11iiIi11i1I + IIiIIiIi11I1
 if 60 - 60: IIiIIiIi11I1
 if 98 - 98: IiIIii11Ii / OOOoo0Ooooo + Ii
 if 73 - 73: OooOoo * Iii1i
 if 34 - 34: i1I % OOOoo0Ooooo * OooOoo + i1iiIII111 / i1
 if 49 - 49: IIiIIiIi11I1 / i1iiIII111 % IIiIIiIi11I1 + IIiIIiIi11I1 * IiII1I1I1i1
 Ii11 = iGotLastIndex
 if 63 - 63: Ii % I11iiIi11i1I
 while O00O00oo < I1iiiIi :
  O00O00oo = O00O00oo + 1
  iiiIi1ii1iii = ( {
 "jsonrpc" : "2.0" ,
 "method" : "DownloadSwipe" ,
 "params" : [
 {
 "ControllerSN" : sn ,
 "RecordNumberAtEveryTime" : 1000 ,
 "GotRecordLastIndex" : iGotLastIndex
 }
 ] ,
 "id" : 3001
 } )
  O0 = vwAppConfig . sendByHttpWithMsg ( iiiIi1ii1iii , OOooO0OoOO0 )
  if 82 - 82: IIiIIiIi11I1 % IIiIIiIi11I1 * Iii1i . oOO % Iii1i - Iii1i
  if len ( O0 ) == 0 :
   IiIi1ii += 1
   print ( "{}Communication Failed --{}" . format ( sn , IiIi1ii ) )
   if IiIi1ii < 3 :
    continue
    if 68 - 68: oOO + Iii1i + OOOoo0Ooooo % Oo / I11iiIi11i1I . OooOoo
   break
  else :
   IiIi1ii = 0
   if 31 - 31: I11iiIi11i1I % ooOOO
   if vwAppConfig . successIsTrue ( O0 ) :
    OoOOO0o0 = O0
    Ii11iiIII1Ii = vwAppConfig . parseInt ( OoOOO0o0 [ "GetSwipeNumber" ] )
    iII = 0
    if Ii11 > 0 :
     if Ii11iiIII1Ii > 0 :
      if OoOOO0o0 [ "RecordInformation" ] [ 0 ] [ 'RecordIndex' ] == Ii11 + 1 and vwAppConfig . getDateTimeFromStr ( OoOOO0o0 [ "RecordInformation" ] [ 0 ] [ 'Time' ] ) == lastrecordtime :
       Ii11iiIII1Ii = Ii11iiIII1Ii - 1
       oOoOo0OO0o = Ii11 + 1
      else :
       Ii11 = 0
    if Ii11iiIII1Ii > 0 :
     oOoOo0OO0o = vwAppConfig . parseInt ( OoOOO0o0 [ "LastSwipeIndex" ] )
     if 83 - 83: Oo % Ii % i1
     if 28 - 28: IIiIIiIi11I1 % Ii + ooOOO . i1I % Ii * I1Ii1I1
     if 41 - 41: I1I
     if 76 - 76: OOoo * i1i1i1111I
     if 39 - 39: i1 % i1I
     if 50 - 50: i1iiIII111 % OooOoo - i1i1i1111I * IiIIii11Ii % Oo . OOOoo0Ooooo
     if 30 - 30: i1iiIII111
     if iIiOo00 >= oOoOo0OO0o :
      oOoOo0OO0o = ooOOo0OOoOOO
      if 78 - 78: OOoo % Iii1i + ooOOO * IIiIIiIi11I1 - i1
      if 46 - 46: OOOoo0Ooooo - i1I / OOoo * IiI11Ii111 . oOo0O00
      if 32 - 32: i1i1i1111I . OooOoo + OooOoo - OOoo * IiIIii11Ii + Oo
      vwAppConfig . wglog ( "DownloadSwipe Finished..." )
      i1Ii1i1 = True
      break
     I1Ii1ii11i += Ii11iiIII1Ii
     if 12 - 12: oOo0O00
     if 57 - 57: Oo + i1i1i1111I / I1Ii1I1
     if Ii11 > 0 :
      Ii1 . extend ( OoOOO0o0 [ "RecordInformation" ] [ 1 : ] )
     else :
      Ii1 . extend ( OoOOO0o0 [ "RecordInformation" ] )
     wgcondata . recvsn . append ( sn )
     print ( "sn={}, bFinished={}, newestIndex={}" . format ( sn , i1Ii1i1 , oOoOo0OO0o ) )
     if 56 - 56: oOO % OOOoo0Ooooo % Iii1i . i1i1i1111I
     iII = OoOOO0o0 [ "RecordInformation" ] [ len ( OoOOO0o0 [ "RecordInformation" ] ) - 1 ] [ "CardNO" ]
     ooOOo0OOoOOO = OoOOO0o0 [ "RecordInformation" ] [ len ( OoOOO0o0 [ "RecordInformation" ] ) - 1 ] [ "RecordIndex" ]
     if 46 - 46: IiI11Ii111 . i1iiIII111 % Iii1i - OOOoo0Ooooo + OOoo
     if 100 - 100: oOO
     if 32 - 32: I1Ii1I1 % OOoo * OooOoo / oOo0O00 + ooOOO
     if 64 - 64: I1Ii1I1 . OOOoo0Ooooo
    if Ii11iiIII1Ii < Ooo0oOOoO000O :
     if Ii11iiIII1Ii > 0 :
      ooooOO000O0Oo += 1
      if ooooOO000O0Oo > 5 :
       vwAppConfig . wglog ( "DownloadSwipe Finished5..." )
       i1Ii1i1 = True
       break
      vwAppConfig . wglog ( "cntLessthangetNumOneTime={}" . format ( ooooOO000O0Oo ) )
      iGotLastIndex = oOoOo0OO0o + 2
      if 36 - 36: IIiIIiIi11I1 + IiIIii11Ii . i1 + IIiIIiIi11I1
      if 77 - 77: IiII1I1I1i1 / OooOoo . Iii1i + i1iiIII111 - IiI11Ii111
      if iIiOo00 == - 1 :
       iIiOo00 = oOoOo0OO0o
       if 49 - 49: i1iiIII111 - IiI11Ii111 - OooOoo
     else :
      vwAppConfig . wglog ( "DownloadSwipe Finished..." )
      if 39 - 39: I1I % i1iiIII111 - I1Ii1I1
      if 51 - 51: IIiIIiIi11I1 + i1 % i1iiIII111
      if 49 - 49: IiIIii11Ii - i1I . I1I
      i1Ii1i1 = True
      break
    else :
     ooooOO000O0Oo = 0
     iGotLastIndex = oOoOo0OO0o
     if iIiOo00 == - 1 :
      iIiOo00 = oOoOo0OO0o
      if 76 - 76: oOO / IiII1I1I1i1 . I1I * oOo0O00 - i1i1i1111I
   else :
    vwAppConfig . wglog ( O0 )
    vwAppConfig . wglog ( "DownloadSwipe  Failed ..." )
    if 53 - 53: OooOoo - oOo0O00 * ooOOO / OooOoo * OOOoo0Ooooo * OOoo
    if 10 - 10: IIiIIiIi11I1 % OOoo % I11iiIi11i1I % OOOoo0Ooooo
    break
    if 70 - 70: IiIIii11Ii
 if i1Ii1i1 :
  if oOoOo0OO0o > 0 :
   oO00oO0O = ( { "sn" : sn , "arrRecords" : Ii1 } )
   wgcondata . arrswipe . append ( oO00oO0O )
   if 90 - 90: i1i1i1111I % i1 . IiIIii11Ii * IiI11Ii111 / Ii
   if 73 - 73: OOoo * OOOoo0Ooooo + Iii1i . ooOOO . I11iiIi11i1I / I11iiIi11i1I
   if 72 - 72: i1I * IiII1I1I1i1 / OOoo + i1I - I11iiIi11i1I
   if 20 - 20: IIiIIiIi11I1 . oOo0O00 . OOOoo0Ooooo
   if 11 - 11: OooOoo
   if 45 - 45: IiII1I1I1i1 + I11iiIi11i1I / IIiIIiIi11I1
   if 45 - 45: IiII1I1I1i1 . IiII1I1I1i1 * i1i1i1111I + oOo0O00
   if 6 - 6: Iii1i . Oo + I1Ii1I1 * i1 * I1Ii1I1 % oOO
   if 21 - 21: OOOoo0Ooooo % i1 - OOoo
   if 81 - 81: OOOoo0Ooooo / OOoo
   if 4 - 4: I1I % i1I - OOoo - I1I . ooOOO / i1i1i1111I
   if 74 - 74: oOO
   if 24 - 24: I1I + Oo - ooOOO
   if 86 - 86: i1iiIII111 % OOoo % OOoo % i1I
   if 15 - 15: IiII1I1I1i1 + I1Ii1I1 % oOo0O00
   if 79 - 79: OooOoo . Oo + oOo0O00 / I1Ii1I1 . IiIIii11Ii
   if 89 - 89: OOoo % OOOoo0Ooooo
   if 77 - 77: OOoo % OOOoo0Ooooo
   if 24 - 24: oOO * I1Ii1I1 * I1Ii1I1 % IIiIIiIi11I1
   if 37 - 37: i1iiIII111 / IiII1I1I1i1
   if 80 - 80: IiIIii11Ii
   if 2 - 2: I1I / oOO - IIiIIiIi11I1 % OOOoo0Ooooo
   if 88 - 88: IiII1I1I1i1 - I1Ii1I1 - i1I . Iii1i
   wgcondata . getswipeSNOK . append ( sn )
   wgcondata . getswipeSNRecordNum . append ( len ( Ii1 ) )
   return "OK"
  wgcondata . getswipeSNOK . append ( sn )
  wgcondata . getswipeSNRecordNum . append ( 0 )
  return "OK"
 else :
  wgcondata . getswipeSNFailed . append ( sn )
  return " Failed "
  if 98 - 98: Ii + ooOOO
def OoO00 ( sn , infolist , usersByCardNO , doorcontollersBySNDoor ) :
 if len ( infolist ) :
  II11 = False
  ooO0O0o0O0o = 0
  for oo in range ( len ( infolist ) ) :
   o0oOoOOOoOooo = infolist [ oo ]
   if 95 - 95: IiIIii11Ii * IiI11Ii111 * OOOoo0Ooooo * IiI11Ii111 / OooOoo
   i1O0oO0OO0O00 = o0oOoOOOoOooo [ 'DoorNO' ]
   if 13 - 13: Ii - ooOOO
   ii1Ii = doorcontollersBySNDoor . get ( sn * 10 + i1O0oO0OO0O00 )
   if 98 - 98: IIiIIiIi11I1 - i1I / ooOOO * OOOoo0Ooooo * IiII1I1I1i1 - i1i1i1111I
   if ii1Ii is not None :
    I1I1IIII1i = i1O0oO0OO0O00
    I11Ii1IiIiII = time . strftime ( '%Y-%m-%d %H:%M:%S' )
    O00o0OO , i1IiIIi , oo0OoOo0OOoO0 , i1I11iI1 = 0 , 0 , 0 , 0
    ii , o0o0 = 0 , 0
    if 88 - 88: Iii1i . i1iiIII111 * OOOoo0Ooooo . OooOoo
    if 62 - 62: i1
    oooOOOoOo00oo = 0
    if 68 - 68: IiI11Ii111 . I1Ii1I1 * IiIIii11Ii - I1I * OooOoo
    if 53 - 53: IiII1I1I1i1 * i1i1i1111I / OooOoo . i1I . OOoo
    I11Ii1IiIiII = o0oOoOOOoOooo [ 'Time' ]
    if 45 - 45: OooOoo + ooOOO / i1i1i1111I * i1
    ii = sn
    i1I11iI1 = 1
    oOo000o0OO0o = ii1Ii
    if 31 - 31: Oo - IIiIIiIi11I1 / IiI11Ii111 * i1i1i1111I
    o0o0 = o0oOoOOOoOooo [ "RecordIndex" ]
    IiI1II1 = o0oOoOOOoOooo [ "Description" ]
    if o0oOoOOOoOooo [ 'RecordType' ] == 1 :
     O00o0OO = o0oOoOOOoOooo [ 'CardNO' ]
     if 88 - 88: i1i1i1111I - Iii1i
     iiiiI1 = ""
     O0Oo0000 = ""
     IIi = ""
     if 66 - 66: oOO / i1iiIII111
     o0O0oo = usersByCardNO . get ( o0oOoOOOoOooo [ 'CardNO' ] )
     if o0O0oo is not None :
      i1IiIIi = o0O0oo
      if 32 - 32: OOOoo0Ooooo
      if 15 - 15: IiI11Ii111 % oOo0O00 . I1Ii1I1 * Oo
      if 2 - 2: Iii1i / IIiIIiIi11I1 / I11iiIi11i1I + ooOOO % IiIIii11Ii / OooOoo
      if 96 - 96: Oo * i1iiIII111 . OOOoo0Ooooo
      if 35 - 35: ooOOO . i1I * i1i1i1111I * IiII1I1I1i1 - I11iiIi11i1I
     if o0oOoOOOoOooo [ 'Valid' ] == 'Pass' :
      oo0OoOo0OOoO0 = 1
     if o0oOoOOOoOooo [ 'InExit' ] == "Exit" :
      i1I11iI1 = 2
      if 47 - 47: IIiIIiIi11I1
      if 73 - 73: I1Ii1I1 + ooOOO
      if 99 - 99: i1I
      if 87 - 87: i1 . I11iiIi11i1I * Ii . i1 . IIiIIiIi11I1 . IiIIii11Ii
      if 50 - 50: Ii / oOO
    elif o0oOoOOOoOooo [ 'RecordType' ] == 2 :
     oo0OoOo0OOoO0 = 1
     if 'CardNO' in o0oOoOOOoOooo . keys ( ) :
      O00o0OO = o0oOoOOOoOooo [ 'CardNO' ]
      IiI1II1 = "{}, CardNO={}" . format ( IiI1II1 , O00o0OO )
      if 92 - 92: OOOoo0Ooooo * i1iiIII111 / OOOoo0Ooooo / i1iiIII111 * i1i1i1111I + i1I
      iiiiI1 = ""
      O0Oo0000 = ""
      IIi = ""
      if 48 - 48: I11iiIi11i1I
      o0O0oo = usersByCardNO . get ( o0oOoOOOoOooo [ 'CardNO' ] )
      if o0O0oo is not None :
       i1IiIIi = o0O0oo
       if 87 - 87: I1Ii1I1
     else :
      oo0OoOo0OOoO0 = 1
      if 29 - 29: OOoo . IiII1I1I1i1 . oOo0O00 + i1i1i1111I + oOO
      if 59 - 59: IiIIii11Ii
    elif o0oOoOOOoOooo [ 'RecordType' ] == 3 :
     pass
     if 26 - 26: oOo0O00 % IiI11Ii111 * i1
     if 60 - 60: IIiIIiIi11I1 % oOO / i1
     if 20 - 20: OOOoo0Ooooo
    else :
     O00o0OO = - 1
    if O00o0OO >= 0 :
     I11Ii1IiIiII = vwAppConfig . getDateTimeFromStr ( I11Ii1IiIiII )
     iI11iIi1I1 = TDSwiperecord2022 ( f_ReadDate = I11Ii1IiIiII , f_CardNO = O00o0OO , f_ConsumerID = i1IiIIi ,
 f_Character = oo0OoOo0OOoO0 , f_DoorID = oOo000o0OO0o , f_InOut = i1I11iI1 ,
 f_Desc = IiI1II1 , f_ControllerSN = ii , f_DoorNO = I1I1IIII1i ,
 f_RecordFlashLoc = o0o0 , f_ExtValue = oooOOOoOo00oo )
     db . session . add ( iI11iIi1I1 )
     II11 = True
     ooO0O0o0O0o = o0o0
  if II11 :
   o0oOO = db . session . commit ( )
   if ooO0O0o0O0o > 0 :
    I1 . arrf_RecordFlashLocmax [ sn ] = ooO0O0o0O0o
    if 8 - 8: ooOOO * i1i1i1111I
    if 6 - 6: OOOoo0Ooooo % IiIIii11Ii
    if 59 - 59: i1I . I11iiIi11i1I . OOoo / i1I . Ii % OOOoo0Ooooo
def background_task_wsudp ( ) :
 if vwAppConfigParam . bkrunning > 0 :
  return
 vwAppConfigParam . bkrunning = 1
 if 85 - 85: oOo0O00 / ooOOO
 if 41 - 41: i1iiIII111 * IiII1I1I1i1 + i1 + i1i1i1111I
 if 26 - 26: Oo % OooOoo
 if 14 - 14: IiII1I1I1i1 - i1iiIII111
 if 53 - 53: oOO
 if 46 - 46: oOo0O00 - IiII1I1I1i1
 if 34 - 34: i1i1i1111I
 import socket
 if 21 - 21: IiI11Ii111 + I1I . OooOoo + i1 . OOoo + I11iiIi11i1I
 IiiII1 = socket . socket ( socket . AF_INET , socket . SOCK_DGRAM )
 if 96 - 96: Oo / Oo - Oo / Ii . i1
 IiiII1 . setblocking ( False )
 if 17 - 17: IiIIii11Ii - i1i1i1111I
 if 75 - 75: i1i1i1111I + i1i1i1111I . IiII1I1I1i1 / i1i1i1111I / i1iiIII111
 IiiII1 . bind ( ( '127.0.0.1' , 0 ) )
 if 16 - 16: IiII1I1I1i1
 if 7 - 7: OOOoo0Ooooo % OOoo
 o0OoOooO = [ 0x37 , 0x10 , 0x00 , 0x00 , 0xee , 0xee , 0xee , 0x7e , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 ]
 try :
  IiiII1 . sendto ( bytes ( o0OoOooO ) , ( '127.0.0.1' , vwAppConfigParam . dataserverPort + 2 ) )
 except Exception as Oo00 :
  print ( Oo00 )
 II1IiiIIi = time . time ( ) + 30
 o0o00oO0OO0O = time . time ( ) + 30
 while ( True ) :
  if 45 - 45: i1iiIII111 % ooOOO - Iii1i / IiI11Ii111 + i1
  II = False
  if 68 - 68: i1 % Oo / i1
  try :
   I1ii1IIiii , Oo00O00o0oO = IiiII1 . recvfrom ( 1024 )
   II = True
   if 70 - 70: IIiIIiIi11I1 / i1i1i1111I . Ii
   if 30 - 30: Iii1i / IIiIIiIi11I1 % i1iiIII111 . I1I % OooOoo
   if 44 - 44: i1iiIII111 / Iii1i . i1I / OooOoo * I11iiIi11i1I . IiIIii11Ii
   if 10 - 10: OOoo * Oo % i1iiIII111
   try :
    Oo0O = json . loads ( I1ii1IIiii . decode ( "utf-8" ) )
    iIi . put ( Oo0O [ 'params' ] [ 0 ] )
    if 82 - 82: i1iiIII111 * oOO / IiI11Ii111 * IiIIii11Ii
   except Exception as iI11Iii1 :
    if 1 - 1: OOoo % Ii % IiI11Ii111 / IiI11Ii111 + i1I / Oo
    if 64 - 64: i1i1i1111I + i1
    pass
  except BlockingIOError as ii11Ii1i :
   if 45 - 45: i1i1i1111I / i1iiIII111 * IiII1I1I1i1
   if 2 - 2: i1 / i1i1i1111I * IiIIii11Ii
   pass
   time . sleep ( 1 )
  except Exception as oooOO0OoOOOO0 :
   print ( oooOO0OoOOOO0 )
   time . sleep ( 1 )
  if II :
   pass
  else :
   time . sleep ( 0.1 )
   o000ooOoo = time . time ( )
   if o000ooOoo < o0o00oO0OO0O or o000ooOoo > II1IiiIIi :
    if 38 - 38: i1iiIII111
    if 34 - 34: i1i1i1111I
    try :
     IiiII1 . sendto ( bytes ( o0OoOooO ) ,
 ( '127.0.0.1' , vwAppConfigParam . dataserverPort + 2 ) )
    except Exception as Oo00 :
     print ( Oo00 )
    II1IiiIIi = time . time ( ) + 30
    if 44 - 44: I1Ii1I1 - i1i1i1111I
def OoOOO0OOo0Ooo ( newRecord ) :
 I11 = newRecord [ 'SN' ]
 oOO000o0o0O = newRecord [ 'RecordIndex' ]
 try :
  if 71 - 71: i1iiIII111
  if 77 - 77: Iii1i - I1Ii1I1 - OOOoo0Ooooo % Ii / Oo
  if 43 - 43: OOOoo0Ooooo / oOO
  if 93 - 93: ooOOO % oOo0O00 * i1 + Ii . i1I - oOO
  if 63 - 63: IiIIii11Ii . Iii1i
  if 55 - 55: oOo0O00
  if 85 - 85: IIiIIiIi11I1 % Oo / I1I . oOo0O00 / IIiIIiIi11I1 . Oo
  if 40 - 40: IIiIIiIi11I1 - ooOOO * oOO . OOoo
  if 24 - 24: IiIIii11Ii - IiII1I1I1i1 / Ii
  if 34 - 34: ooOOO - ooOOO / Ii % OooOoo
  if iIii1iiiIi ( ) :
   return
  if I11 in I1 . arrcontrollerSN :
   if 97 - 97: Oo * IiIIii11Ii . OOOoo0Ooooo % i1 % Ii % OOoo
   if I1 . arrf_RecordFlashLocmax . get ( I11 , - 2 ) == oOO000o0o0O :
    return
   O00Ooo0o ( )
   if I1 . arrf_RecordFlashLocmax . get ( I11 , - 2 ) + 1 == oOO000o0o0O :
    OoOOoO0o000 = [ newRecord ]
    OoO00 ( I11 , OoOOoO0o000 , usersByCardNO = I1 . arrusersByCardNO , doorcontollersBySNDoor = I1 . arrdoorcontollersBySNDoor )
   else :
    if I1 . arrdoorcontollersBySNDoor . get ( I11 * 10 + 1 ) :
     i1I1Ii ( [ I1 . arrdoorcontollersBySNDoor [ I11 * 10 + 1 ] ] )
 except Exception as iI11Iii1 :
  if 74 - 74: OooOoo % IiII1I1I1i1 . I1Ii1I1 / I1I / Ii / OOOoo0Ooooo
  print ( iI11Iii1 )
  vwAppConfig . vwlog ( "dealtaskNewRecord e3" )
  vwAppConfig . vwlog ( iI11Iii1 )
  pass
  if 11 - 11: I1I - OooOoo * ooOOO % i1i1i1111I + OOoo . oOO
  if 51 - 51: ooOOO + IiII1I1I1i1 % IiI11Ii111 . I11iiIi11i1I % OOOoo0Ooooo
def O00Ooo0o ( ) :
 if 15 - 15: OooOoo / i1I % Oo % Oo
 if I1 . arrusersByCardNO is None or vwAppConfigParam . usercardChangeTime > I1 . arrusercardChangeTimeLoadTime :
  I1 . arrusersByCardNO = dict ( )
  IIIII1I11I = TBConsumer . query . filter ( TBConsumer . f_CardNO is not None ) . all ( )
  for oO00oO0O in IIIII1I11I :
   I1 . arrusersByCardNO [ oO00oO0O . f_CardNO ] = oO00oO0O . f_ConsumerID
  I1 . arrusercardChangeTimeLoadTime = time . time ( )
  if 5 - 5: OOoo + OooOoo
  if 80 - 80: OOoo * OOoo . i1 + IIiIIiIi11I1 . ooOOO
 if I1 . arrdoorcontollersBySNDoor is None or vwAppConfigParam . controllerdoorChangeTime > I1 . arrdoorcontollersBySNDoorLoadTime :
  I1 . arrdoorcontollersBySNDoor = dict ( )
  o0oOooOO0oOoo = db . session . query ( TBController . f_ControllerID , TBController . f_ControllerSN , TBDoor . f_DoorNO ,
 TBDoor . f_DoorID ) . join ( TBDoor ,
 TBDoor . f_ControllerID == TBController . f_ControllerID )
  OO = o0oOooOO0oOoo . all ( )
  for oO00oO0O in OO :
   I11 = oO00oO0O . f_ControllerSN
   ooOO = oO00oO0O . f_DoorNO
   I1 . arrdoorcontollersBySNDoor [ I11 * 10 + ooOO ] = oO00oO0O . f_DoorID
   if I11 not in I1 . arrcontrollerSN :
    I1 . arrcontrollerSN . append ( I11 )
  I1 . arrdoorcontollersBySNDoorLoadTime = time . time ( )
  if 48 - 48: i1iiIII111
def iIii1iiiIi ( ) :
 if vwAppConfigParam . controllerdoorChangeTime > I1 . arrdoorcontollersBySNDoorLoadTime :
  if 39 - 39: IIiIIiIi11I1 + Oo * i1
  O00Ooo0o ( )
  if 18 - 18: IiII1I1I1i1 * ooOOO + OOOoo0Ooooo
  o0oOooOO0oOoo = db . session . query ( TBDoor . f_DoorID , TBDoor . f_DoorName , TBDoor . f_DoorNO , TBController . f_ControllerSN ,
 ) . join ( TBController ,
 TBController . f_ControllerID == TBDoor . f_ControllerID ) . order_by (
 TBDoor . f_DoorName )
  iiI1I1Ii1 = o0oOooOO0oOoo . all ( )
  i11Ii1 = [ ]
  for oO00oO0O in iiI1I1Ii1 :
   i11Ii1 . append ( oO00oO0O . f_DoorID )
  o0oOoOOOoOooo = i1I1Ii ( i11Ii1 )
  if 73 - 73: I1Ii1I1
  return True
 return False
 if 25 - 25: i1 . Ii
 if 59 - 59: IiIIii11Ii
 if 91 - 91: IiIIii11Ii + IiII1I1I1i1
def background_task_checkControllerConnected ( ) :
 with vwAppConfigParam . application . app_context ( ) :
  o0oOooOO0oOoo = db . session . query ( TBDoor . f_DoorID , TBDoor . f_DoorName , TBDoor . f_DoorNO , TBController . f_ControllerSN ,
 ) . join ( TBController , TBController . f_ControllerID == TBDoor . f_ControllerID ) . order_by (
 TBDoor . f_DoorName )
  if 65 - 65: Oo * Iii1i * IiIIii11Ii / IIiIIiIi11I1
  if 77 - 77: IIiIIiIi11I1 / oOO % IiIIii11Ii + I1Ii1I1
  if 34 - 34: i1i1i1111I * Iii1i + Ii - i1I / i1 / i1
  if 87 - 87: OOOoo0Ooooo + I11iiIi11i1I
  if 3 - 3: IIiIIiIi11I1 . I1Ii1I1 / Iii1i % ooOOO / oOo0O00 % ooOOO
  if 55 - 55: IiII1I1I1i1 + I1I + oOo0O00 - I11iiIi11i1I
  if 80 - 80: Oo % I11iiIi11i1I . IiIIii11Ii * oOO
  if 83 - 83: oOo0O00 % Oo + i1i1i1111I - ooOOO + i1iiIII111
  if 36 - 36: oOo0O00 * OooOoo / I11iiIi11i1I
  if 98 - 98: IiI11Ii111 . OOoo
  iI11 = time . time ( ) + 5
  oo0OOOOOO0o00 = [ ]
  I1i111I1I1Ii1 = [ ]
  IIioO0ooOo0OOOO = [ ]
  if 34 - 34: IiII1I1I1i1 + IIiIIiIi11I1 . i1I . IiI11Ii111 % i1i1i1111I
  while True :
   iiI1I1Ii1 = o0oOooOO0oOoo . all ( )
   for oO00oO0O in iiI1I1Ii1 :
    if 61 - 61: Oo % OOoo
    I11 = oO00oO0O . f_ControllerSN
    OoiI1IiI1 = ( {
 "jsonrpc" : "2.0" ,
 "method" : "QueryControllerStatus" ,
 "params" : [ { "ControllerSN" : I11 } ] ,
 "id" : 1002
 } )
    if vwAppConfig . sendByHttp ( OoiI1IiI1 ) == "OK" :
     pass
     if I11 not in IIioO0ooOo0OOOO :
      IIioO0ooOo0OOOO . append ( I11 )
     if I11 in oo0OOOOOO0o00 :
      oo0OOOOOO0o00 . remove ( I11 )
    else :
     print ( "Communication不上" )
     if I11 in IIioO0ooOo0OOOO :
      if I11 in oo0OOOOOO0o00 :
       if 24 - 24: IIiIIiIi11I1
       if I11 not in I1i111I1I1Ii1 :
        I1i111I1I1Ii1 . append ( I11 )
      else :
       oo0OOOOOO0o00 . append ( I11 )
   time . sleep ( 30 )
# dd678faae9ac167bc83abf78e5cb2f3f0688d3a3
