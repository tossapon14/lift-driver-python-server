import json
if 82 - 82: Iii1i
from flask import Blueprint , render_template , request , g , redirect , url_for , flash
from sqlalchemy import or_ , and_
if 87 - 87: Ii % i1i1i1111I . Oo / OooOoo * I1Ii1I1 - I1I
from forms . wgcommform import *
from exts import db
from decorators import login_required
from models . iccard import *
import vwAppConfig
if 81 - 81: i1 + ooOOO / oOo0O00 * i1iiIII111 * IiIIii11Ii
__all__ = [
 "bp" ,
 "web_timeprofile_list" ,

]
bp = Blueprint ( 'wgcomm_timeprofile' , __name__ , url_prefix = '/' )
if 84 - 84: ooo000 - Ooo0Ooo + iI1iII1I1I1i . IIiIIiIi11I1
if 98 - 98: I11iiIi11i1I % oOO
@ bp . route ( '/web_timeprofile_list' , methods = [ 'GET' , 'POST' ] )
@ login_required
def web_timeprofile_list ( ) :
 i1ii1 = TBControlseg . query . order_by ( TBControlseg . f_ControlSegID )
 ooo0O0oO00 = i1ii1 . all ( )
 o00o0OO00O = {
 "objlist" : ooo0O0oO00 ,
 "deleteUrl" : "/timeprofile_del"
 }
 return render_template ( "wgcomm/timeprofile-list.html" , ** o00o0OO00O )
 if 57 - 57: iiIi1 - ii % Ii * i1i1i1111I / Ii
 if 43 - 43: I11iiIi11i1I
@ bp . route ( '/timeprofile_add' , methods = [ 'GET' , 'POST' ] )
@ login_required
def IIi1i111IiII ( ) :
 i1I = "wgcomm/timeprofile-add.html"
 OO0o000o = "wgcomm_timeprofile.web_timeprofile_list"
 if request . method == 'GET' :
  IIiiii1IiIiII = AddTimeProfileForm ( )
  IIiiii1IiIiII . f_ControlSegID . data = 2
  i1ii11iii = TBControlseg . query . order_by ( TBControlseg . f_ControlSegID ) . all ( )
  if 22 - 22: IIiIIiIi11I1 - ooo000 / I1Ii1I1 . ooo000
  IIII11 = 2
  if i1ii11iii :
   IIII11 = 2
   for oOoo0 in i1ii11iii :
    if oOoo0 . f_ControlSegID != IIII11 :
     if 95 - 95: i1iiIII111 . Ii . IIiIIiIi11I1 % I11iiIi11i1I % I1Ii1I1
     break
    else :
     IIII11 += 1
  if IIII11 > 254 :
   flash ( "Time Profile ID <= 254" )
   return redirect ( url_for ( OO0o000o ) )
  IIiiii1IiIiII . f_ControlSegID . data = IIII11
  return render_template ( i1I , wgform = IIiiii1IiIiII )
 else :
  IIiiii1IiIiII = AddTimeProfileForm ( request . form )
  if IIiiii1IiIiII . submitcancel . data :
   return redirect ( url_for ( OO0o000o ) )
  if IIiiii1IiIiII . validate ( ) :
   ii1i = IIiiii1IiIiII . f_ControlSegID . data
   I1i = IIiiii1IiIiII . f_ControlSegName . data
   if 75 - 75: ii . Ooo0Ooo . iiIi1 * I11iiIi11i1I % i1iiIII111
   o0OoOOo00OOO = IIiiii1IiIiII . f_Monday . data
   i11ii1i1I = IIiiii1IiIiII . f_Tuesday . data
   IiI = IIiiii1IiIiII . f_Wednesday . data
   o00O000o0 = IIiiii1IiIiII . f_Thursday . data
   oOoo = IIiiii1IiIiII . f_Friday . data
   I1i1Ii = IIiiii1IiIiII . f_Saturday . data
   Ooo0OO = IIiiii1IiIiII . f_Sunday . data
   ii1Ii1I = IIiiii1IiIiII . f_BeginYMD . data
   oo0 = IIiiii1IiIiII . f_EndYMD . data
   if 20 - 20: IiIIii11Ii . oOO % Ooo0Ooo / Ii / oOo0O00
   oo0o0oO = vwAppConfig . getDateTimeFromStr (
 "{} {}" . format ( IIiiii1IiIiII . f_BeginYMD . data , IIiiii1IiIiII . f_BeginHMS1 . data ) )
   oooOo = vwAppConfig . getDateTimeFromStr ( "{} {}" . format ( IIiiii1IiIiII . f_EndYMD . data , IIiiii1IiIiII . f_EndHMS1 . data ) )
   I11iIi1i = vwAppConfig . getDateTimeFromStr (
 "{} {}" . format ( IIiiii1IiIiII . f_BeginYMD . data , IIiiii1IiIiII . f_BeginHMS2 . data ) )
   oooOOOooo = vwAppConfig . getDateTimeFromStr ( "{} {}" . format ( IIiiii1IiIiII . f_EndYMD . data , IIiiii1IiIiII . f_EndHMS2 . data ) )
   IIiII11 = vwAppConfig . getDateTimeFromStr (
 "{} {}" . format ( IIiiii1IiIiII . f_BeginYMD . data , IIiiii1IiIiII . f_BeginHMS3 . data ) )
   OooOoo0OO0OO0 = vwAppConfig . getDateTimeFromStr ( "{} {}" . format ( IIiiii1IiIiII . f_EndYMD . data , IIiiii1IiIiII . f_EndHMS3 . data ) )
   IiIi1Ii1111 = IIiiii1IiIiII . f_ControlSegIDLinked . data
   Ii1I1I1i = IIiiii1IiIiII . f_ControlByHoliday . data
   ii1Ii1I = vwAppConfig . getDateTimeFromStr ( ii1Ii1I )
   oo0 = vwAppConfig . getDateTimeFromStr ( oo0 )
   if 93 - 93: oOo0O00 % Ooo0Ooo * i1iiIII111
   OooO0O00o0 = TBControlseg . query . filter_by ( f_ControlSegID = ii1i ) . first ( )
   if OooO0O00o0 :
    flash ( "TimeProfileID Duplicated" )
    return render_template ( i1I , wgform = IIiiii1IiIiII )
    if 73 - 73: oOO - oOo0O00 . oOo0O00
   I11IIII1i1I = TBControlseg ( f_ControlSegID = ii1i , f_ControlSegName = I1i ,

   f_Monday = o0OoOOo00OOO ,
 f_Tuesday = i11ii1i1I ,
 f_Wednesday = IiI ,
 f_Thursday = o00O000o0 ,
 f_Friday = oOoo ,
 f_Saturday = I1i1Ii ,
 f_Sunday = Ooo0OO ,
 f_BeginYMD = ii1Ii1I ,
 f_EndYMD = oo0 ,
 f_BeginHMS1 = oo0o0oO ,
 f_EndHMS1 = oooOo ,
 f_BeginHMS2 = I11iIi1i ,
 f_EndHMS2 = oooOOOooo ,
 f_BeginHMS3 = IIiII11 ,
 f_EndHMS3 = OooOoo0OO0OO0 ,
 f_ControlSegIDLinked = IiIi1Ii1111 ,
 f_ControlByHoliday = Ii1I1I1i
 )
   try :
    db . session . add ( I11IIII1i1I )
    db . session . commit ( )
    flash ( "  Add Successfully ！" )
    vwAppConfig . vwlog ( '{}--{}' . format ( g . user . f_OperatorName ,
 "TimeProfile {}  Add Successfully ！" . format (
 ii1i ) ) )
    return redirect ( url_for ( OO0o000o ) )
   except Exception as i1111I :
    print ( i1111I )
    if 12 - 12: oOo0O00 * i1
    db . session . rollback ( )
    flash ( " Add Failed ！" )
    vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 "TimeProfile {}  Add Failed ！" . format ( ii1i ) ,
 i1111I ) )
    return render_template ( i1I , wgform = IIiiii1IiIiII )
  else :
   for iiIiII11i11II in IIiiii1IiIiII . messages :
    flash ( iiIiII11i11II )
   return render_template ( i1I , wgform = IIiiii1IiIiII )
   if 52 - 52: Iii1i / Oo
   if 100 - 100: I1Ii1I1 / I11iiIi11i1I * Ii - oOO
@ bp . route ( '/timeprofile_del' , methods = [ 'POST' ] )
@ login_required
def iiI1111II ( ) :
 ii1i = request . form . get ( "primaryID" )
 OO0o000o = "wgcomm_timeprofile.web_timeprofile_list"
 if ii1i :
  try :
   TBControlseg . query . filter_by ( f_ControlSegID = ii1i ) . delete ( )
   db . session . commit ( )
   flash ( "Delete  Successfully " )
   vwAppConfig . vwlog ( '{}--{}' . format ( g . user . f_OperatorName ,
 "TimeProfile {} Delete Successfully ！" . format ( ii1i ) ) )
  except Exception as i1111I :
   vwAppConfig . vwlog ( '{}--{}[{}]' . format ( g . user . f_OperatorName ,
 "TimeProfile {} Delete Failed ！" . format ( ii1i ) ,
 i1111I ) )
 return redirect ( url_for ( OO0o000o ) )
# dd678faae9ac167bc83abf78e5cb2f3f0688d3a3
