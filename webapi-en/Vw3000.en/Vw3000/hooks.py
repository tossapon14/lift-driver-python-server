from flask import session , g , render_template
from models . iccardext import OperatorModel
from vwAppConfigParam import vwAppConfigParam
__all__ = [
 "wgcomm_before_request" ,
 "wgcomm_404_error" ,
 "wgcomm_401_error" ,
 "wgcomm_500_error" ,
 ]
if 82 - 82: Iii1i
def wgcomm_before_request ( ) :
 if "user_id" in session :
  Ii = session . get ( 'user_id' )
  try :
   i11i1 = OperatorModel . query . get ( Ii )
   setattr ( g , "user" , i11i1 )
   setattr ( g , "extfunc5678_timeprofile" , vwAppConfigParam . extfunc5678_timeprofile > 0 )
   setattr ( g , "extfunc5678_photo" , vwAppConfigParam . extfunc5678_photo > 0 )
   setattr ( g , "extfunc5678_RealtimeGetSwipe" , vwAppConfigParam . extfunc5678_RealtimeGetSwipe > 0 )
   setattr ( g , "extfunc5678_face" , vwAppConfigParam . extfunc5678_face > 0 )
  except Exception :
   pass
 if "server1001_ip" in session :
  if 26 - 26: o0Ooo0OOO * IiI / OOo0O0oOo0O . ooo0oOoooOOO0 * Ii1I111 + i1iiIII111
  try :
   setattr ( g , "server1001_ip" , session . get ( 'server1001_ip' ) )
   setattr ( g , "wgwsserver1001" , session . get ( 'wgwsserver1001' ) )
  except Exception :
   pass
   if 29 - 29: iI + o00Oo - OOoOoo000O00 * Oo0Oo - ii1I1iII1I1I . i1I1IiIIiIi1
def wgcomm_404_error ( error ) :
 return render_template ( "errors/404.html" ) , 404
 if 93 - 93: iI111iiIi11i % Oo % Ooo0o
 if 11 - 11: i1I1 - O000o / O0OO0OooooOo * ii % o0Ooo0OOO * iI
def wgcomm_401_error ( error ) :
 return render_template ( "errors/401.html" ) , 401
 if 9 - 9: Oo0Oo
 if 10 - 10: o00Oo / Ooo0o * O000o / O0OO0OooooOo / O0OO0OooooOo
def wgcomm_500_error ( error ) :
 return render_template ( "errors/500.html" ) , 500
 if 61 - 61: iI111iiIi11i - i1iiIII111
# dd678faae9ac167bc83abf78e5cb2f3f0688d3a3
