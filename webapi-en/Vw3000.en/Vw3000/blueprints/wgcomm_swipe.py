import json
if 82 - 82: Iii1i
from flask import Blueprint , render_template , request
from sqlalchemy import or_ , and_
from exts import db
from decorators import login_required
from models . iccard import *
import vwAppConfig
__all__ = [
 "bp" ,
 "web_swipe_list" ,
 "web_swipe_listpage"
 ]
bp = Blueprint ( 'wgcomm_swipe' , __name__ , url_prefix = '/' )
if 87 - 87: Ii % i1i1i1111I . Oo / OooOoo * I1Ii1I1 - I1I
if 81 - 81: i1 + ooOOO / oOo0O00 * i1iiIII111 * IiIIii11Ii
@ bp . route ( '/swipe_list' , methods = [ 'GET' , 'POST' ] )
@ login_required
def web_swipe_list ( ) :
# # query_obj = TDSwiperecord2022.query
# # 限制 2000
# strSqlBaseInfo = """SELECT a.f_RecID, a.f_CardNO,  b.f_ConsumerNO, b.f_ConsumerName,  t_b_Group.f_GroupName,
#  a.f_ReadDate, t_b_Door.f_DoorName,
#   case when a.f_InOut=1 THEN "In" ELSE "--Exit" END as  f_InOut,
#   case when a.f_Character=1 THEN "√" ELSE "-" END as  f_Character,
#   a.f_Desc
#   FROM   t_d_SwipeRecord2022 a
# left outer join t_b_Door on t_b_door.f_DoorID = a.f_DoorID
# LEFT OUTER JOIN t_b_Consumer b ON a.f_ConsumerID = b.f_ConsumerID
# LEFT OUTER JOIN t_b_Group ON t_b_Group.f_GroupID = b.f_GroupID
#   """
#
# strSqlBaseInfo += " ORDER BY f_RecID DESC "
# strSqlBaseInfo += " LIMIT 2000 "
# # objlist = query_obj.all()
# objlist = db.session.execute(text(strSqlBaseInfo)).all()
# context = {
#     "objlist": objlist
# }
 OOoOoo000O00 = {
 "objlist" : [ ]
 }
 return render_template ( "wgcomm/swipe-list.html" , ** OOoOoo000O00 )
 if 55 - 55: o0Oo - ii1I1iII1I1I . i1I1IiIIiIi1 % oo0O000ooO * iIIiiIIiii1
 if 11 - 11: ooo0O0oO00
@ bp . route ( '/swipe_listpage' , methods = [ 'GET' , 'POST' ] )
@ login_required
def web_swipe_listpage ( ) :
 if request . method == 'GET' :
  o00o0OO00O = int ( request . args . get ( 'draw' ) )
  Ooo = int ( request . args . get ( 'length' ) )
  I1 = int ( request . args . get ( 'start' ) )
  ii = request . args . get ( 'search[value]' )
 else :
  o00o0OO00O = int ( request . form . get ( 'draw' ) )
  Ooo = int ( request . form . get ( 'length' ) )
  I1 = int ( request . form . get ( 'start' ) )
  ii = request . form . get ( 'search[value]' )
 iiI = [ ]
 if 10 - 10: O0o00 / oOooo0OOO % i1I1IiIIiIi1 - Ii * Oo
 if 8 - 8: i1iiIII111 * i1 . I1I / ooo0O0oO00
 if 58 - 58: I1Ii1I1 - ooOOO
 if 60 - 60: i1I1IiIIiIi1 . ooo0O0oO00
 if 13 - 13: ooo0O0oO00
 if 2 - 2: i1
 if 22 - 22: oo0O000ooO - o0Oo / I1Ii1I1 . o0Oo
 if 1 - 1: i1I1IiIIiIi1 + ii1I1iII1I1I + ooo0O0oO00 * oo0O000ooO
 if 20 - 20: I1I + Ii
 if 75 - 75: Ii % i1iiIII111 * Ii . oo0O000ooO % iIIiiIIiii1 % I1Ii1I1
 if 8 - 8: I1Ii1I1 . oOooo0OOO . i1 . Oo - O0o00
 if 32 - 32: Ii % i1i1i1111I % O0o00 - iIIiiIIiii1 % i1iiIII111
 o0OoOOo00OOO = db . session . query ( TDSwiperecord2022 . f_RecID , TDSwiperecord2022 . f_CardNO ,
 TBConsumer . f_ConsumerNO , TBConsumer . f_ConsumerName ,
 TBGroup . f_GroupName , TDSwiperecord2022 . f_ReadDate , TBDoor . f_DoorName ,
 TDSwiperecord2022 . f_InOut , TDSwiperecord2022 . f_Character , TDSwiperecord2022 . f_Desc ) . join ( TBDoor ,
 TBDoor . f_DoorID == TDSwiperecord2022 . f_DoorID ,
 isouter = True ) . join ( TBConsumer ,
 TBConsumer . f_ConsumerID == TDSwiperecord2022 . f_ConsumerID ,
 isouter = True ) . join ( TBGroup ,
 TBConsumer . f_GroupID == TBGroup . f_GroupID ,
 isouter = True )
 if ii :
  ii = ii . strip ( )
  i11ii1i1I = ii . split ( ' ' )
  if len ( i11ii1i1I ) >= 1 :
   IiI = and_ ( 1 > 0 )
   for o00O000o0 in i11ii1i1I :
    oOoo = or_ ( TBConsumer . f_ConsumerNO . like ( "%%%s%%" % o00O000o0 ) ,
 TBConsumer . f_ConsumerName . like ( "%%%s%%" % o00O000o0 ) ,
 TBGroup . f_GroupName . like ( "%%%s%%" % o00O000o0 ) ,
 TBDoor . f_DoorName . like ( "%%%s%%" % o00O000o0 ) ,
 TDSwiperecord2022 . f_ReadDate . like ( "%%%s%%" % o00O000o0 ) ,
    TDSwiperecord2022 . f_Desc . like ( "%%%s%%" % o00O000o0 ) , )
    if vwAppConfig . parseInt ( o00O000o0 ) > 0 :
     I1i1Ii = vwAppConfig . parseInt ( o00O000o0 )
     oOoo = or_ ( TDSwiperecord2022 . f_CardNO == I1i1Ii , oOoo )
    IiI = and_ ( IiI , oOoo )
   oOoo = IiI
   o0OoOOo00OOO = o0OoOOo00OOO . filter ( oOoo )
   Ooo0OO = o0OoOOo00OOO . count ( )
  else :
   Ooo0OO = TDSwiperecord2022 . query . count ( )
 else :
  Ooo0OO = TDSwiperecord2022 . query . count ( )
 ii1Ii1I = o0OoOOo00OOO . order_by ( TDSwiperecord2022 . f_RecID . desc ( ) ) . offset ( I1 ) . limit ( Ooo ) . all ( )
 if 71 - 71: ooo0O0oO00 - Oo . OooOoo . Ii % O0o00 + ooo0O0oO00
 if 19 - 19: Ii / IiIIii11Ii + IiIIii11Ii . I1I
 if 88 - 88: Oo * IiIIii11Ii
 if 100 - 100: oOooo0OOO - OooOoo * I1Ii1I1 / ii1I1iII1I1I / Iii1i
 if 23 - 23: ii1I1iII1I1I + i1 * I1Ii1I1 + Oo * Ii - oo0O000ooO
 for iIIiii1iI in ii1Ii1I :
  OOO = iIIiii1iI . f_InOut
  if OOO == 1 :
   OOO = 'In'
  else :
   OOO = '--Exit'
  OooOoo0OO0OO0 = iIIiii1iI . f_InOut
  if OooOoo0OO0OO0 == 1 :
   OooOoo0OO0OO0 = '√'
  else :
   OooOoo0OO0OO0 = '-'
  IiIi1Ii1111 = vwAppConfig . getStrNoneToSpace ( iIIiii1iI . f_ConsumerNO )
  Ii1I1I1i = vwAppConfig . getStrNoneToSpace ( iIIiii1iI . f_ConsumerName )
  OOOO0O0ooO0O = vwAppConfig . getStrNoneToSpace ( iIIiii1iI . f_GroupName )
  if 87 - 87: oOooo0OOO / oOo0O00 % ooo0O0oO00 - oOo0O00 . I1I + ii1I1iII1I1I
  if 75 - 75: i1iiIII111 * i1I1IiIIiIi1 - I1I - oo0O000ooO % I1Ii1I1
  if 85 - 85: oOo0O00
  o0Ooo = [ iIIiii1iI . f_RecID , iIIiii1iI . f_CardNO , IiIi1Ii1111 , Ii1I1I1i ,
 OOOO0O0ooO0O , vwAppConfig . getStrOfDatetime ( iIIiii1iI . f_ReadDate ) ,
 iIIiii1iI . f_DoorName , OOO , OooOoo0OO0OO0 , iIIiii1iI . f_Desc ]
  iiI . append ( o0Ooo )
 iioO00o00OO = {
 "draw" : o00o0OO00O ,
 "recordsTotal" : Ooo0OO ,
 "recordsFiltered" : Ooo0OO ,
 "data" : iiI
 }
 return json . dumps ( iioO00o00OO )
# dd678faae9ac167bc83abf78e5cb2f3f0688d3a3
