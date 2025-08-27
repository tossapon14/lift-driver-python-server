# cython:language_level=3
import binascii
import datetime
import struct
import time

CMDTYPE_37 = 0x37

class wgGlobal ( object ) :
 commTimeout10ms = 300
 allowpcip = None
 dataserverIP = "192.168.1.100"
 dataserverPort = 61005
 webServerPort = 61080
 mqttHostName = "127.0.0.1"
 mqttHostPort = 1883
 softwareVersion = "2.33 (2021-04-24)"
 debugWEBAPI = 0
 startuptime = time . strftime ( '%Y-%m-%d %H:%M:%S' )
 testModeDebugPrint = 0
 allowprint = False
 AllowMonitorInfowgroot_logger = True
 printSupportChinese = True
 visitorDB = None
 visitorDBIsEnabled = False
 visitorDBConfigOnlyOnce = 0
 wgrsapublic = 22871457225969557235584174218332656045678182459897609307745842473314123895198891616514982229258958114930227577808068643343126876590333725408602946921142338872615410057094778127168154265050535793101505790949185223848103518871042435304793982341528258861825154302640534167051753659436658258538346804965885562595065744614657043508978381518404396475316386322630173527215895786133970871347294056259930156520763343376919658671958183071382237970572580592506504602395063783710908998778330299961532114077710298221454958523534518584757281565334255967764133938834418783429819017167765643315475133137318627526237345753971520423753
 cmdWithResponseLocbyte8 = [ 0x40 ,
 0x50 ,
 0x52 ,
 0x54 ,
 0x56 ,
 0xB2 ,
 0
 ]
 whitelist = None
 controllersWhiteList = None
 supportNXP4G = 0
 print200Records = 1
 print200RecordsCount = 0
 print200RecordsMax = 200
 wgcloudpathdir = ""
 wgcloudpath1001configfileName = "wgconfig.ini"
 wgcloudpath1001wg_logName = "wg_log.log"
 wgcloudpath1001wgrecord_logName = "wgrecord.log"
 wgcloudpath1001wgrecordtcp_logName = "wgrecordtcp.log"
 wgcloudpath1001wgchs_logName = "wgchs_log.log"
 wglogmaxBytes = 30 * 1024 * 1024
 @ staticmethod
 def checkwhitelist ( ipstr ) :
  if wgGlobal . whitelist is None :
   return True
  if ipstr in wgGlobal . whitelist :
   return True
  return False
 @ staticmethod
 def printWatchingInfo ( info ) :
  if info is not None :
   if wgGlobal . print200Records > 0 :
    try :
     if wgGlobal . print200RecordsMax > wgGlobal . print200RecordsCount :
      print ( info )
      wgGlobal . print200RecordsCount += 1
     else :
      print (
 "已显示了200条记录.  如果还要显示, 请重启 或者 设置调试模式(在wgconfig.ini配置 testModeDebugPrint=1)" )
      wgGlobal . print200Records = 0
    except Exception as iIi1I1I :
     pass
    finally :
     pass
 @ staticmethod
 def checkconstrollersWhitelist ( controllerSN ) :
  if wgGlobal . controllersWhiteList is None :
   return True
  if controllerSN in wgGlobal . controllersWhiteList :
   return True
  return False
class WGPacket ( object ) :
 cmdtype = 0
 functionID = 0
 reservedA = 0
 controllerSN = 0
 ipport = None
 sid = 0
 commandData = None
 def isValidSN ( self ) :
  I111Iii1Ii = self . controllerSN
  ii = True
  if I111Iii1Ii in [ 0x7eeeeeee , 0x7eeeeeec , 999999901 , 999999902 ] :
   pass
  elif ( I111Iii1Ii < 100000000 ) or ( I111Iii1Ii > 500000000 ) :
   ii = False
  elif ( I111Iii1Ii >= 300000000 ) and ( I111Iii1Ii < 400000000 ) :
   ii = False
  elif ( I111Iii1Ii >= 160000000 ) and ( I111Iii1Ii <= 160999999 ) :
   pass
  elif ( I111Iii1Ii >= 170000000 ) and ( I111Iii1Ii <= 179999999 ) :
   pass
  return ii
 def __init__ ( self , data , addr ,label="") :
  if len ( data ) >= 64 and ( ( len ( data ) % 64 ) == 0 ) :
   self . ipport = addr
   self . commandData = data
   IIiII11I = struct . Struct ( "<BBhI32BL20B" )
   if len ( data ) > 64 :
    I11i = "<BBhI32BL20B{0:d}B" . format ( len ( data ) - 64 )
    IIiII11I = struct . Struct ( I11i )
   o0O = IIiII11I . unpack ( data )
   self . cmdtype = o0O [ 0 ]
   self . functionID = o0O [ 1 ]
   self . reservedA = o0O [ 2 ]
   self . controllerSN = o0O [ 3 ]
   self . sid = o0O [ 32 + 4 ]
   print("{} WGPacket 115".format(label),"len ={} ,cmdtype {},functionID {},reservedA {},controllerSN {},sid {}  ip {}".format(len(data),hex(self.cmdtype),hex(self.functionID),hex(self.reservedA),self.controllerSN,self.sid,self . ipport))
   print("------------------------------------------------------------------------- \n")

class WGControllerinfo ( WGPacket ) :

 def __init__ ( self , data , addr ) :
  super ( ) . __init__ ( data , addr )
  self . refreshTimeFrom1970 = time . time ( )
  self . timeOfCon = None
  self . recordIndex = 0
  self . recordType = 0
  self . recordDoorNO = 0
  self . recordData = None
  self . ctickOfCon = 0
  self . refreshTimeFrom1970ofctickOfCon = int (
 datetime . datetime . now ( ) . timestamp ( ) )
  self . doorstatus = ( - 1 , - 1 , - 1 , - 1 )
  self . timestampOfCon = 0
  self . appError = data [ 36 ]
  self . warndoor = (
 ( ( data [ 49 ] >> 4 ) & 1 ) , ( ( data [ 49 ] >> 5 ) & 1 ) , ( ( data [ 49 ] >> 6 ) & 1 ) ,
 ( ( data [ 49 ] >> 7 ) & 1 ) )
  self . forceClosedWarn = ( ( data [ 50 ] >> 0 ) & 1 )
  self . fireWarn = ( ( data [ 50 ] >> 1 ) & 1 )
  I11i = "20{0:0>2X}-{1:0>2X}-{2:0>2X} {3:0>2X}:{4:0>2X}:{5:0>2X}" . format ( data [ 51 ] , data [ 52 ] , data [ 53 ] ,
 data [ 37 ] , data [ 38 ] , data [ 39 ] )
  try :
   self . timeOfCon = datetime . datetime . strptime ( I11i , "%Y-%m-%d %H:%M:%S" )
   self . timestampOfCon = int ( self . timeOfCon . timestamp ( ) )
  except Exception as iIi1I1I :
   pass
   self . timeOfCon = datetime . datetime . strptime ( "2000-01-19 19:19:19" ,
 "%Y-%m-%d %H:%M:%S" )
  self . recordIndex = struct . unpack_from ( "I" , data , 8 ) [ 0 ]
  self . recordType = data [ 12 ]
  self . recordDoorNO = data [ 14 ]
  self . doorstatus = ( data [ 28 ] , data [ 29 ] , data [ 30 ] , data [ 31 ] )
  self . commByWIFI = ( ( data [ 50 ] >> 6 ) & 1 )
  self . commBy4G = ( ( data [ 50 ] >> 5 ) & 1 )
  if self . functionID == 0x20 :
   if self . recordIndex > 0 :
    self . recordData = WGSwipeRecord ( data )
  if self . functionID == 0x22 :
   self . commByWIFI = 0
   self . commBy4G = 0
   pass
  if self . functionID == 0x26 :
   self . ctickOfCon = struct . unpack_from ( "I" , data , 188 ) [ 0 ]
   if self . recordIndex > 0 :
    self . recordData = WGSwipeRecord ( data )
 def get5Swipe ( self , startIndex ) :
  i1II1 = self . commandData
  i1iI1 = struct . unpack_from ( "I" , i1II1 , 8 ) [ 0 ]
  for ii1ii in range ( 1 , 6 ) :
   if ( i1iI1 - ( 5 - ii1ii + 1 ) ) >= startIndex :
    I11IIiiI1 = 64 + 24 * ( 5 - ii1ii )
    O0o = WGSwipeRecord192 ( self . commandData , I11IIiiI1 , 5 - ii1ii + 1 )
    O0o . getDescription ( )
 def get5SwipeFileLog ( self , startIndex , sn , root_loggerpar ) :
  i1II1 = self . commandData
  i1iI1 = struct . unpack_from ( "I" , i1II1 , 8 ) [ 0 ]
  for ii1ii in range ( 1 , 6 ) :
   if ( i1iI1 - ( 5 - ii1ii + 1 ) ) >= startIndex :
    I11IIiiI1 = 64 + 24 * ( 5 - ii1ii )
    O0o = WGSwipeRecord192 ( self . commandData , I11IIiiI1 , 5 - ii1ii + 1 )
    O0o . getDescriptionFileLog ( sn , root_loggerpar )
 def get5SwipeJSON ( self , startIndex ) :
  i1II1 = self . commandData
  i1iI1 = struct . unpack_from ( "I" , i1II1 , 8 ) [ 0 ]
  II11IIIIiI1iI = None
  try :
   if self . recordData is not None :
    II11IIIIiI1iI = [ self . recordData . getDescriptionJSON ( ) ]
    if len ( i1II1 ) == 192 :
     for ii1ii in ( 5 , 4 , 3 , 2 , 1 ) :
      if ( i1iI1 - ( 5 - ii1ii + 1 ) ) >= startIndex :
       I11IIiiI1 = 64 + 24 * ( 5 - ii1ii )
       O0o = WGSwipeRecord192 ( self . commandData , I11IIiiI1 , 5 - ii1ii + 1 )
       II11IIIIiI1iI . append ( O0o . getDescriptionJSON ( ) )
  except Exception as iIi1I1I :
   pass
   print ( "get5SwipeJSON 1201: " )
   print ( iIi1I1I )
  return II11IIIIiI1iI

 def getNewSwipeJSON ( self , startIndex , infolist ) :
  i1II1 = self . commandData
  i1iI1 = struct . unpack_from ( "I" , i1II1 , 8 ) [ 0 ]
  o0O0OO0 = None
  if len ( i1II1 ) == 192 :
   for ii1ii in ( 1 , 2 , 3 , 4 , 5 ) :
    if ( i1iI1 - ( 5 - ii1ii + 1 ) ) > startIndex :
     I11IIiiI1 = 64 + 24 * ( 5 - ii1ii )
     O0o = WGSwipeRecord192 ( self . commandData , I11IIiiI1 , 5 - ii1ii + 1 )
     Iioo0Oo0oO0 = O0o . getDescriptionJSONWithSN (
 self . controllerSN )
     try :
      if o0O0OO0 is not None :
       if Iioo0Oo0oO0 [ 'Time' ] == o0O0OO0 [ 'Time' ] and Iioo0Oo0oO0 [ 'DoorNO' ] == o0O0OO0 [ 'DoorNO' ] and Iioo0Oo0oO0 [ 'InExit' ] == o0O0OO0 [ 'InExit' ] :
        if '身份证姓名' in Iioo0Oo0oO0 . keys ( ) :
         O0O0o0oo00Oo = str ( o0O0OO0 [ 'CardNO' ] )
         if len ( O0O0o0oo00Oo ) < 18 :
          O0O0o0oo00Oo = O0O0o0oo00Oo + "X"
         if len ( infolist ) > 0 :
          infolist [ len ( infolist ) - 1 ] [ "身份证号码" ] = O0O0o0oo00Oo
          infolist [ len ( infolist ) - 1 ] [ '姓名' ] = Iioo0Oo0oO0 [ '身份证姓名' ]
        elif '身份证姓名' in o0O0OO0 . keys ( ) :
         O0O0o0oo00Oo = str ( Iioo0Oo0oO0 [ 'CardNO' ] )
         if len ( O0O0o0oo00Oo ) < 18 :
          O0O0o0oo00Oo = O0O0o0oo00Oo + "X"
         Iioo0Oo0oO0 [ "身份证号码" ] = O0O0o0oo00Oo
         Iioo0Oo0oO0 [ '姓名' ] = o0O0OO0 [ '身份证姓名' ]
     except Exception as iIi1I1I :
      pass
      pass
     o0O0OO0 = Iioo0Oo0oO0
     infolist . append ( Iioo0Oo0oO0 )
   if o0O0OO0 is None and i1iI1 > 2 :
    ii1ii = 5
    I11IIiiI1 = 64 + 24 * ( 5 - ii1ii )
    O0o = WGSwipeRecord192 ( self . commandData , I11IIiiI1 , 5 - ii1ii + 1 )
    o0O0OO0 = O0o . getDescriptionJSONWithSN ( self . controllerSN )
  if i1iI1 > startIndex :
   if self . recordData is not None :
    Iioo0Oo0oO0 = self . recordData . getDescriptionJSONWithSN ( self . controllerSN )
    try :
     if o0O0OO0 is not None :
      if Iioo0Oo0oO0 [ 'Time' ] == o0O0OO0 [ 'Time' ] and Iioo0Oo0oO0 [ 'DoorNO' ] == o0O0OO0 [ 'DoorNO' ] and Iioo0Oo0oO0 [ 'InExit' ] == o0O0OO0 [ 'InExit' ] :
       if '身份证姓名' in Iioo0Oo0oO0 . keys ( ) :
        O0O0o0oo00Oo = str ( o0O0OO0 [ 'CardNO' ] )
        if len ( O0O0o0oo00Oo ) < 18 :
         O0O0o0oo00Oo = O0O0o0oo00Oo + "X"
        if len ( infolist ) > 0 :
         infolist [ len ( infolist ) - 1 ] [ "身份证号码" ] = O0O0o0oo00Oo
         infolist [ len ( infolist ) - 1 ] [ '姓名' ] = Iioo0Oo0oO0 [ '身份证姓名' ]
       elif '身份证姓名' in o0O0OO0 . keys ( ) :
        O0O0o0oo00Oo = str ( Iioo0Oo0oO0 [ 'CardNO' ] )
        if len ( O0O0o0oo00Oo ) < 18 :
         O0O0o0oo00Oo = O0O0o0oo00Oo + "X"
        Iioo0Oo0oO0 [ "身份证号码" ] = O0O0o0oo00Oo
        Iioo0Oo0oO0 [ '姓名' ] = o0O0OO0 [ '身份证姓名' ]
    except Exception as iIi1I1I :
     pass
     pass
    infolist . append ( Iioo0Oo0oO0 )
    
 def get5Swipe200Records ( self , startIndex , sn ) :
  i1II1 = self . commandData
  I11IIiiI1 = 64
  i1iI1 = struct . unpack_from ( "I" , i1II1 , 8 ) [ 0 ]
  for ii1ii in range ( 1 , 6 ) :
   if ( i1iI1 - ( 5 - ii1ii + 1 ) ) >= startIndex :
    I11IIiiI1 = 64 + 24 * ( 5 - ii1ii )
    O0o = WGSwipeRecord192 ( self . commandData , I11IIiiI1 , 5 - ii1ii + 1 )
    O0o . getDescription200Records ( sn )

class WGSwipeRecord ( object ) :
 def __init__ ( self , data ) :
  self . controllerSN = struct . unpack_from ( "I" , data , 4 )
  self . recordIndex = struct . unpack_from ( "I" , data , 8 ) [ 0 ]
  self . recordType = data [ 12 ]
  self . recordValid = data [ 13 ]
  self . recordDoorNO = data [ 14 ]
  self . recordInOrOut = data [ 15 ]
  O0ooooOoo0o0o = struct . unpack_from ( "I" , data , 16 ) [ 0 ]
  I11I11111 = struct . unpack_from ( "I" , data , 44 ) [ 0 ]
  self . recordcurrentval = O0ooooOoo0o0o + ( I11I11111 << 32 )
  if self . recordcurrentval >= 0x8000000000000000 :
   self . recordcurrentval = self . recordcurrentval - 0x10000000000000000
  I11i = "{0:0>2X}{1:0>2X}-{2:0>2X}-{3:0>2X} {4:0>2X}:{5:0>2X}:{6:0>2X}" . format ( data [ 20 ] , data [ 21 ] , data [ 22 ] ,
 data [ 23 ] , data [ 24 ] , data [ 25 ] ,
 data [ 26 ] )
  try :
   self . recordTime = datetime . datetime . strptime ( I11i , "%Y-%m-%d %H:%M:%S" )
  except Exception as iIi1I1I :
   pass
   self . recordTime = datetime . datetime . strptime ( "2000-01-19 19:19:19" ,
 "%Y-%m-%d %H:%M:%S" )
  self . reason = data [ 27 ]
  self . reason4byte = data [ 56 + 4 : 64 ]
  self . ymdhms = WGTools . getLongByByte ( data , 56 ,
 4 )

 def wgLog ( self , data ) :
  pass
 def getDescription ( self ) :

  iI = ""
  if self . recordType == 0 :
   
   self . wgLog ( "索引位={0:d},类型=无记录" . format ( self . recordIndex ) )
   iI = ( "索引位={0:d},类型=无记录" . format ( self . recordIndex ) )
  elif self . recordType == 0xff :
   self . wgLog ( " 指定索引位的记录已被覆盖掉了,请使用索引0, 取回最早一条记录的索引值" )
  elif self . recordType == 1 :
   self . wgLog (
 "索引位={0:d},类型=刷卡记录,卡号={1:d},门号={2:d},进出={3:d},有效={4:d},时间={5:%Y-%m-%d %H:%M:%S},描述={6:s}" . format (
 self . recordIndex , self . recordcurrentval ,
 self . recordDoorNO , self . recordInOrOut , self . recordValid , self . recordTime ,
 getReasonDetailChinese ( self . reason ) ) )
   iI = (
 "索引位={0:d},类型=刷卡记录,卡号={1:d},门号={2:d},进出={3:d},有效={4:d},时间={5:%Y-%m-%d %H:%M:%S},描述={6:s}" . format (
 self . recordIndex , self . recordcurrentval ,
 self . recordDoorNO , self . recordInOrOut , self . recordValid , self . recordTime ,
 getReasonDetailChinese ( self . reason ) ) )
  elif self . recordType == 2 :
   if ( self . reason == 44 ) and ( self . recordcurrentval > 1 ) :
    self . wgLog (
 "索引位={0:d},类型=非刷卡记录,模拟卡号={1:d},门号={2:d},进出=0,有效=1,时间={3:%Y-%m-%d %H:%M:%S},描述={4:s}" . format (
 self . recordIndex ,
 self . recordcurrentval ,
 self . recordDoorNO ,
 self . recordTime ,
 getReasonDetailChinese (
 self . reason ) ) )
    iI = (
 "索引位={0:d},类型=非刷卡记录,模拟卡号={1:d},门号={2:d},进出=0,有效=0,时间={3:%Y-%m-%d %H:%M:%S},描述={4:s}" . format (
 self . recordIndex ,
 self . recordcurrentval ,
 self . recordDoorNO ,
 self . recordTime ,
 getReasonDetailChinese (
 self . reason ) ) )
   else :
    self . wgLog (
 "索引位={0:d},类型=非刷卡记录,卡号={1:d},门号={2:d},进出=0,有效=0,时间={3:%Y-%m-%d %H:%M:%S},描述={4:s}" . format (
 self . recordIndex ,
 self . recordcurrentval ,
 self . recordDoorNO ,
 self . recordTime ,
 getReasonDetailChinese (
 self . reason ) ) )
    iI = (
 "索引位={0:d},类型=非刷卡记录,卡号={1:d},门号={2:d},进出=0,有效=0,时间={3:%Y-%m-%d %H:%M:%S},描述={4:s}" . format (
 self . recordIndex ,
 self . recordcurrentval ,
 self . recordDoorNO ,
 self . recordTime ,
 getReasonDetailChinese (
 self . reason ) ) )
  elif self . recordType == 3 :
   self . wgLog (
 "索引位={0:d},类型=报警记录,卡号={1:d},门号={2:d},进出=0,有效=0,时间={3:%Y-%m-%d %H:%M:%S},描述={4:s}" . format (
 self . recordIndex ,
 self . recordcurrentval ,
 self . recordDoorNO ,
 self . recordTime ,
 getReasonDetailChinese (
 self . reason ) ) )
   iI = (
 "索引位={0:d},类型=报警记录,卡号={1:d},门号={2:d},进出=0,有效=0,时间={3:%Y-%m-%d %H:%M:%S},描述={4:s}" . format (
 self . recordIndex ,
 self . recordcurrentval ,
 self . recordDoorNO ,
 self . recordTime ,
 getReasonDetailChinese (
 self . reason ) ) )
  return iI
 def getDescriptionFileLog ( self , SN , root_loggerpar ) :
  iI = ""
  if self . recordType == 0 :
   iI = ( "索引位={0:d},类型=无记录" . format ( self . recordIndex ) )
  elif self . recordType == 0xff :
   pass
  elif self . recordType == 1 :
   iI = (
 "索引位={0:d},类型=刷卡记录,卡号={1:d},门号={2:d},进出={3:d},有效={4:d},时间={5:%Y-%m-%d %H:%M:%S},描述={6:s}" . format (
 self . recordIndex , self . recordcurrentval ,
 self . recordDoorNO , self . recordInOrOut , self . recordValid , self . recordTime ,
 getReasonDetailChinese ( self . reason ) ) )
  elif self . recordType == 2 :
   if ( self . reason == 44 ) and ( self . recordcurrentval > 1 ) :
    iI = (
 "索引位={0:d},类型=非刷卡记录,模拟卡号={1:d},门号={2:d},进出=0,有效=1,时间={3:%Y-%m-%d %H:%M:%S},描述={4:s}" . format (
 self . recordIndex ,
 self . recordcurrentval ,
 self . recordDoorNO ,
 self . recordTime ,
 getReasonDetailChinese (
 self . reason ) ) )
   else :
    iI = (
 "索引位={0:d},类型=非刷卡记录,卡号={1:d},门号={2:d},进出=0,有效=0,时间={3:%Y-%m-%d %H:%M:%S},描述={4:s}" . format (
 self . recordIndex ,
 self . recordcurrentval ,
 self . recordDoorNO ,
 self . recordTime ,
 getReasonDetailChinese (
 self . reason ) ) )
  elif self . recordType == 3 :
   iI = (
 "索引位={0:d},类型=报警记录,卡号={1:d},门号={2:d},进出=0,有效=0,时间={3:%Y-%m-%d %H:%M:%S},描述={4:s}" . format (
 self . recordIndex ,
 self . recordcurrentval ,
 self . recordDoorNO ,
 self . recordTime ,
 getReasonDetailChinese (
 self . reason ) ) )
  if iI != "" :
   if root_loggerpar is not None :
    root_loggerpar . info ( "SN={0}:REC:{1} " . format ( SN , iI ) )
 def getDescriptionJSON ( self ) :
  OOoO0oO0O = None
  if self . recordType == 0 :
   OOoO0oO0O = ( { "RecordIndex" : self . recordIndex , "RecordType" : self . recordType , "Description" : "None" ,
 "CardNO" : "None" , "DoorNO" : "None" , "InExit" : "None" , "Valid" : "None" , "Time" : "2001-01-01 00:00:00" } )
  elif self . recordType == 0xff :
   OOoO0oO0O = ( { "RecordIndex" : self . recordIndex , "RecordType" : self . recordType ,
 "Description" : "The record with the specified index has been overwritten. Please use index 0 to retrieve the index value of the earliest record" ,
 "CardNO" : "None" , "DoorNO" : "None" , "InExit" : "None" , "Valid" : "None" , "Time" : "2001-01-01 00:00:00" } )
  elif self . recordType == 1 :
   OOoO0oO0O = (
 { "RecordIndex" : self . recordIndex , "RecordType" : self . recordType , "Description" : getReasonDetailChinese ( self . reason ) ,
 "CardNO" : self . recordcurrentval , "DoorNO" : self . recordDoorNO ,
 "InExit" : "In" if self . recordInOrOut == 1 else "Exit" ,
 "Valid" : "Pass" if self . recordValid == 1 else "Forbidden" ,
 "Time" : self . recordTime . strftime ( "%Y-%m-%d %H:%M:%S" ) } )
  elif self . recordType == 2 :
   if ( self . reason == 44 ) and ( self . recordcurrentval > 1 ) :
    OOoO0oO0O = (
 { "RecordIndex" : self . recordIndex , "RecordType" : self . recordType ,
 "Description" : getReasonDetailChinese ( self . reason ) ,
 "CardNO" : self . recordcurrentval , "DoorNO" : self . recordDoorNO ,

    "InExit" : "In" if self . recordInOrOut == 1 else "Exit" , "Valid" : "Pass" ,

    "Time" : self . recordTime . strftime ( "%Y-%m-%d %H:%M:%S" ) } )
   else :
    OOoO0oO0O = (
 { "RecordIndex" : self . recordIndex , "RecordType" : self . recordType ,
 "Description" : getReasonDetailChinese ( self . reason ) ,
 "CardNO" : self . recordcurrentval , "DoorNO" : self . recordDoorNO ,
 "InExit" : "None" , "Valid" : "None" ,
 "Time" : self . recordTime . strftime ( "%Y-%m-%d %H:%M:%S" ) } )
  elif self . recordType == 3 :
   OOoO0oO0O = (
 { "RecordIndex" : self . recordIndex , "RecordType" : self . recordType , "Description" : getReasonDetailChinese ( self . reason ) ,
 "CardNO" : self . recordcurrentval , "DoorNO" : self . recordDoorNO ,
 "InExit" : "None" , "Valid" : "None" ,
 "Time" : self . recordTime . strftime ( "%Y-%m-%d %H:%M:%S" ) } )
  return OOoO0oO0O
  if 36 - 36: IiI11Ii111 * OooOoo . ooo000 . i1iiIII111 + oOO
 def getDescriptionJSONWithSN ( self , SN ) :
  OOoO0oO0O = None
  if self . recordType == 0 :
   OOoO0oO0O = ( { "SN" : SN , "RecordIndex" : self . recordIndex , "RecordType" : self . recordType , "Description" : "None" } )
  elif self . recordType == 0xff :
   OOoO0oO0O = (
 { "SN" : SN , "RecordIndex" : self . recordIndex , "RecordType" : self . recordType ,
 "Description" : "The record with the specified index has been overwritten. Please use index 0 to retrieve the index value of the earliest record" } )
  elif self . recordType == 1 :
   OOoO0oO0O = (
 { "SN" : SN , "RecordIndex" : self . recordIndex , "RecordType" : self . recordType ,
 "Description" : getReasonDetailChinese ( self . reason ) ,
 "CardNO" : self . recordcurrentval , "DoorNO" : self . recordDoorNO ,
 "InExit" : "In" if self . recordInOrOut == 1 else "Exit" ,
 "Valid" : "Pass" if self . recordValid == 1 else "Forbidden" ,
 "Time" : self . recordTime . strftime ( "%Y-%m-%d %H:%M:%S" ) } )
  elif self . recordType == 2 :
  
   if ( self . reason == 44 ) and ( self . recordcurrentval > 1 ) :
    OOoO0oO0O = (
 { "SN" : SN , "RecordIndex" : self . recordIndex , "RecordType" : self . recordType ,
 "Description" : getReasonDetailChinese ( self . reason ) ,
 "CardNO" : self . recordcurrentval , "DoorNO" : self . recordDoorNO ,

    "InExit" : "In" if self . recordInOrOut == 1 else "Exit" , "Valid" : "Pass" ,

    "Time" : self . recordTime . strftime ( "%Y-%m-%d %H:%M:%S" ) } )
   else :
     OOoO0oO0O = (
 { "SN" : SN , "RecordIndex" : self . recordIndex , "RecordType" : self . recordType ,
 "Description" : getReasonDetailChinese ( self . reason ) ,
 "CardNO" : self . recordcurrentval , "DoorNO" : self . recordDoorNO ,
 "InExit" : "None" , "Valid" : "None" ,
 "Time" : self . recordTime . strftime ( "%Y-%m-%d %H:%M:%S" ) } )
  elif self . recordType == 3 :
   OOoO0oO0O = (
 { "SN" : SN , "RecordIndex" : self . recordIndex , "RecordType" : self . recordType ,
 "Description" : getReasonDetailChinese ( self . reason ) ,
 "CardNO" : self . recordcurrentval , "DoorNO" : self . recordDoorNO ,
 "InExit" : "None" , "Valid" : "None" ,
 "Time" : self . recordTime . strftime ( "%Y-%m-%d %H:%M:%S" ) } )
  IiIi1II11iIiI = self . reason4byte [ 2 ]
  IiIIi11iiII1 = self . reason4byte [ 3 ]
  if ( ( ( IiIi1II11iIiI << 8 ) | IiIIi11iiII1 ) == 0x400 ) or (
 ( ( IiIi1II11iIiI << 8 ) | IiIIi11iiII1 ) == 0x600 ) :
   i1111 = [ 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 ]
   i1111 [ 8 ] = 0x20
   i1111 [ 9 ] = 0x00
   for ii1ii in range ( 8 ) :
    i1111 [ ii1ii ] = ( self . recordcurrentval >> ( ii1ii * 8 ) ) & 0xff
   i1111 = str ( bytes ( i1111 ) , encoding = "utf-16" )
   i1111 = i1111 . replace ( "\0" , "" ) . strip ( )
   OOoO0oO0O [ '身份证姓名' ] = i1111
  return OOoO0oO0O
 def getDescription200Records ( self , SN ) :
  iI = self . getDescriptionJSONWithSN ( SN )
  if iI != "" :
   wgGlobal . printWatchingInfo ( iI )
  return
 
class WGSwipeRecord192 ( WGSwipeRecord ) :
 def __init__ ( self , data , loc , swipeIndex ) :
  self . controllerSN = struct . unpack_from ( "I" , data , 4 )
 
  self . recordIndex = struct . unpack_from ( "I" , data , 8 ) [ 0 ]
  self . recordIndex = self . recordIndex - swipeIndex
  
  self . recordType = data [ loc - 8 + 12 ]
  
  self . recordValid = data [ loc - 8 + 13 ]
 
  self . recordDoorNO = data [ loc - 8 + 14 ]
 
  self . recordInOrOut = data [ loc - 8 + 15 ]
 
  O0ooooOoo0o0o = struct . unpack_from ( "I" , data , loc - 8 + 16 ) [ 0 ]
  I11I11111 = struct . unpack_from ( "I" , data , loc ) [ 0 ]
  self . recordcurrentval = O0ooooOoo0o0o + ( I11I11111 << 32 )
  if self . recordcurrentval >= 0x8000000000000000 :
   self . recordcurrentval = self . recordcurrentval - 0x10000000000000000
   
  I11i = "{0:0>2X}{1:0>2X}-{2:0>2X}-{3:0>2X} {4:0>2X}:{5:0>2X}:{6:0>2X}" . format ( data [ loc - 8 + 20 ] ,
 data [ loc - 8 + 21 ] ,
 data [ loc - 8 + 22 ] ,
 data [ loc - 8 + 23 ] ,
 data [ loc - 8 + 24 ] ,
 data [ loc - 8 + 25 ] ,
 data [ loc - 8 + 26 ] )
  try :
   self . recordTime = datetime . datetime . strptime ( I11i , "%Y-%m-%d %H:%M:%S" )
  except Exception as iIi1I1I :
   pass
   self . recordTime = datetime . datetime . strptime ( "2000-01-19 19:19:19" ,
 "%Y-%m-%d %H:%M:%S" )
   
  self . reason = data [ loc - 8 + 27 ]
  self . reason4byte = data [ loc - 8 + 28 : loc - 8 + 28 + 4 ]
  self . ymdhms = 0
  
class WGSwipeRecord16Byte ( WGSwipeRecord ) :
 def __init__ ( self , data , loc , swipeIndex ) :
  self . controllerSN = struct . unpack_from ( "I" , data , 4 )
  
  self . recordIndex = struct . unpack_from ( "I" , data , 8 ) [ 0 ]
  self . recordIndex = self . recordIndex + swipeIndex + 1
 
  self . recordType = data [ loc - 8 + 12 ]
  
  self . recordValid = data [ loc - 8 + 13 ]
  
  self . recordDoorNO = data [ loc - 8 + 14 ]
  
  self . recordInOrOut = data [ loc - 8 + 15 ]
  
  O0ooooOoo0o0o = struct . unpack_from ( "I" , data , loc - 8 + 16 ) [ 0 ]
  I11I11111 = 0
  self . recordcurrentval = O0ooooOoo0o0o + ( I11I11111 << 32 )
  if self . recordcurrentval >= 0x8000000000000000 :
   self . recordcurrentval = self . recordcurrentval - 0x10000000000000000
   
  I11i = "{0:0>2X}{1:0>2X}-{2:0>2X}-{3:0>2X} {4:0>2X}:{5:0>2X}:{6:0>2X}" . format ( data [ loc - 8 + 20 ] ,
 data [ loc - 8 + 21 ] ,
 data [ loc - 8 + 22 ] ,
 data [ loc - 8 + 23 ] ,
 data [ loc - 8 + 24 ] ,
 data [ loc - 8 + 25 ] ,
 data [ loc - 8 + 26 ] )
  try :
   self . recordTime = datetime . datetime . strptime ( I11i , "%Y-%m-%d %H:%M:%S" )
  except Exception as iIi1I1I :
   pass
   self . recordTime = datetime . datetime . strptime ( "2000-01-19 19:19:19" ,
 "%Y-%m-%d %H:%M:%S" )
  
  self . reason = data [ loc - 8 + 27 ]
  
class WGSwipeRecord24Byte ( WGSwipeRecord ) :
 def __init__ ( self , data , loc , swipeIndex ) :
  self . controllerSN = struct . unpack_from ( "I" , data , 4 )
 
  self . recordIndex = struct . unpack_from ( "I" , data , 8 ) [ 0 ]
  self . recordIndex = self . recordIndex + swipeIndex + 1
 
  self . recordType = data [ loc - 8 + 12 ]
  
  self . recordValid = data [ loc - 8 + 13 ]
 
  self . recordDoorNO = data [ loc - 8 + 14 ]
 
  self . recordInOrOut = data [ loc - 8 + 15 ]
  
  O0ooooOoo0o0o = struct . unpack_from ( "I" , data , loc - 8 + 16 ) [ 0 ]
  I11I11111 = struct . unpack_from ( "I" , data , loc ) [ 0 ]
  self . recordcurrentval = O0ooooOoo0o0o + ( I11I11111 << 32 )
  if self . recordcurrentval >= 0x8000000000000000 :
   self . recordcurrentval = self . recordcurrentval - 0x10000000000000000
  
  I11i = "{0:0>2X}{1:0>2X}-{2:0>2X}-{3:0>2X} {4:0>2X}:{5:0>2X}:{6:0>2X}" . format ( data [ loc - 8 + 20 ] ,
 data [ loc - 8 + 21 ] ,
 data [ loc - 8 + 22 ] ,
 data [ loc - 8 + 23 ] ,
 data [ loc - 8 + 24 ] ,
 data [ loc - 8 + 25 ] ,
 data [ loc - 8 + 26 ] )
  try :
   self . recordTime = datetime . datetime . strptime ( I11i , "%Y-%m-%d %H:%M:%S" )
  except Exception as iIi1I1I :
   pass
   self . recordTime = datetime . datetime . strptime ( "2000-01-19 19:19:19" ,
 "%Y-%m-%d %H:%M:%S" )
   
  self . reason = data [ loc - 8 + 27 ]
  self . option = data [ loc - 8 + 27 + 1 : loc - 8 + 27 + 1 + 4 ]
 
RecordDetails = [

# IiI11Ii111 / ooOOO / I1I % IiIIii11Ii
"1" , "SwipePass" , "Swipe" , "Swipe" ,
 "2" , "SwipePass" , "Swipe Open" , "Swipe Open" ,
 "3" , "SwipePass" , "Swipe Close" , "Swipe Close" ,
 "4" , "SwipePass" , "Swipe Limited Times" , "Swipe Limited Times" ,
 "5" , "SwipeNOPass" , "Denied Access: PC Control" , "Denied Access:PC Control" ,
 "6" , "SwipeNOPass" , "Denied Access: No PRIVILEGE" , "Denied Access:No PRIVILEGE" ,
 "7" , "SwipeNOPass" , "Denied Access: Wrong PASSWORD" , "Denied Access: Wrong PASSWORD" ,
 "8" , "SwipeNOPass" , "Denied Access: AntiBack" , "Denied Access: AntiBack" ,
 "9" , "SwipeNOPass" , "Denied Access: More Cards" , "Denied Access: More Cards" ,
 "10" , "SwipeNOPass" , "Denied Access: First Card Open" , "Denied Access: First Card Open" ,
 "11" , "SwipeNOPass" , "Denied Access: Door Set NC" , "Denied Access: Door Set NC" ,
 "12" , "SwipeNOPass" , "Denied Access: InterLock" , "Denied Access: InterLock" ,
 "13" , "SwipeNOPass" , "Denied Access: Limited Times" , "Denied Access: Limited Times" ,
 "14" , "SwipeNOPass" , "Denied Access: Limited Person Indoor" , "Denied Access: Limited Person Indoor" ,
 "15" , "SwipeNOPass" , "Denied Access: Invalid Timezone" , "Denied Access: Invalid Timezone" ,
 "16" , "SwipeNOPass" , "Denied Access: In Order" , "Denied Access: In Order" ,
 "17" , "SwipeNOPass" , "Denied Access: SWIPE GAP LIMIT" , "Denied Access: SWIPE GAP LIMIT" ,
 "18" , "SwipeNOPass" , "Denied Access" , "Denied Access" ,
 "19" , "SwipeNOPass" , "Denied Access: Limited Times" , "Denied Access: Limited Times" ,
 "20" , "ValidEvent" , "Push Button" , "Push Button" ,
 "21" , "ValidEvent" , "Push Button Open" , "Push Button Open" ,
 "22" , "ValidEvent" , "Push Button Close" , "Push Button Close" ,
 "23" , "ValidEvent" , "Door Open" , "Door Open[DS]" ,
 "24" , "ValidEvent" , "Door Closed" , "Door Closed[DS]" ,
 "25" , "ValidEvent" , "Super Password Open Door" , "Super Password Open Door" ,
 "26" , "ValidEvent" , "Super Password Open" , "Super Password Open" ,
 "27" , "ValidEvent" , "Super Password Close" , "Super Password Close" ,
 "28" , "Warn" , "Controller Power On" , "Controller Power On" ,
 "29" , "Warn" , "Controller Reset" , "Controller Reset" ,
 "30" , "Warn" , "Push Button Invalid: Disable" , "Push Button Invalid: Disable" ,
 "31" , "Warn" , "Push Button Invalid: Forced Lock" , "Push Button Invalid: Forced Lock" ,
 "32" , "Warn" , "Push Button Invalid: Not On Line" , "Push Button Invalid: Not On Line" ,
 "33" , "Warn" , "Push Button Invalid: InterLock" , "Push Button Invalid: InterLock" ,
 "34" , "Warn" , "Threat" , "Threat" ,
 "35" , "Warn" , "Threat Open" , "Threat Open" ,

"36" , "Warn" , "Invalid Swipe Warn" , "Invalid Swipe Warn" ,
"37" , "Warn" , "Open too long" , "Open too long[Valid Open]" ,
 "38" , "Warn" , "Forced Open" , "Forced Open" ,
 "39" , "Warn" , "Fire" , "Fire" ,
 "40" , "Warn" , "Forced Close" , "Forced Close" ,
 "41" , "Warn" , "Guard Against Theft" , "Guard Against Theft" ,
 "42" , "Warn" , "7*24Hour Zone" , "7*24Hour Zone" ,
 "43" , "Warn" , "Emergency Call" , "Emergency Call" ,
 "44" , "RemoteOpen" , "Remote Open Door" , "Remote Open Door" ,
 "45" , "RemoteOpen" , "Remote Open Door By USB Reader" , "Remote Open Door By USB Reader"
 ]

def getReasonDetailChinese ( Reason ) :
 if Reason > 45 :
  return ""
 if Reason <= 0 :
  return ""
 return RecordDetails [ ( Reason - 1 ) * 4 + 3 ]
 
def getReasonDetailEnglish ( Reason ) :
 if Reason > 45 :
  return ""
 if Reason <= 0 :
  return ""
 return RecordDetails [ ( Reason - 1 ) * 4 + 2 ]
 
class WGTools ( object ) :
 @ staticmethod
 def logDebug ( info ) :
  try :
   print ( "{0} {1}" . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) , info ) )
  except Exception as iIi1I1I :
   pass
  finally :
   pass
   
 @ staticmethod
 def getLongByByte ( data , startIndex , bytlen ) :
  o0o = - 1
  if ( bytlen >= 1 ) and ( bytlen <= 8 ) :
   o0o = data [ startIndex + bytlen - 1 ]
   for I1I11I1 in range ( 1 , bytlen ) :
    o0o <<= 8
    o0o += ( data [ startIndex + bytlen - 1 - I1I11I1 ] )
  return o0o
  if 14 - 14: I1Ii1I1
  if 64 - 64: Ooo0Ooo * Oo
 @ staticmethod
 def longToByte ( number , data , startIndex , bytlen ) :
  for I1I11I1 in range ( 0 , bytlen ) :
   data [ startIndex + I1I11I1 ] = ( number % 256 )
   number >>= 8
 @ staticmethod
 def getBCD ( val ) :
  return ( int ) ( ( ( val % 10 ) + ( ( ( val - ( val % 10 ) ) / 10 ) % 10 ) * 16 ) )
 @ staticmethod
 def getHexString1Byte ( val ) :
  I1 = ""
  II1i11i1iiI = val
  I1 = I1 + "{0:02X}" . format ( II1i11i1iiI & 0xff )
  return I1
 @ staticmethod
 def getHexString2Byte ( val ) :
  I1 = ""
  II1i11i1iiI = val
  for ii1ii in range ( 0 , 2 ) :
   I1 = I1 + "{0:02X}" . format ( II1i11i1iiI & 0xff )
   II1i11i1iiI = II1i11i1iiI >> 8
  return I1
 @ staticmethod
 def getHexString4Byte ( val ) :
  I1 = ""
  II1i11i1iiI = val
  for ii1ii in range ( 0 , 4 ) :
   I1 = I1 + "{0:02X}" . format ( II1i11i1iiI & 0xff )
   II1i11i1iiI = II1i11i1iiI >> 8
  return I1
 @ staticmethod
 def getHexString8Byte ( val ) :
  I1 = ""
  II1i11i1iiI = val
  for ii1ii in range ( 0 , 8 ) :
   I1 = I1 + "{0:02X}" . format ( II1i11i1iiI & 0xff )
   II1i11i1iiI = II1i11i1iiI >> 8
  return I1
 @ staticmethod
 def getIPString4Byte ( data , startIndex ) :
  I1 = ""
  I1 = I1 + "{0:d}" . format ( data [ startIndex ] & 0xff )
  I1 = I1 + "."
  I1 = I1 + "{0:d}" . format ( data [ startIndex + 1 ] & 0xff )
  I1 = I1 + "."
  I1 = I1 + "{0:d}" . format ( data [ startIndex + 2 ] & 0xff )
  I1 = I1 + "."
  I1 = I1 + "{0:d}" . format ( data [ startIndex + 3 ] & 0xff )
  return I1
  
 @ staticmethod
 def crc8 ( buf , len ) :
  iiI1Ii = 0
  for I1iII in range ( 0 , len ) :
   iiI1Ii = ( iiI1Ii ^ ( buf [ I1iII ] ) ) & 0xff
   for I1I11I1 in range ( 0 , 8 ) :
    if ( ( iiI1Ii & 0x80 ) > 0 ) :
     iiI1Ii = ( ( iiI1Ii << 1 ) ^ 0x31 ) & 0xff
    else :
     iiI1Ii = ( iiI1Ii << 1 ) & 0xff
  return iiI1Ii
  
 @ staticmethod
 def getYMD ( Year , Month , Day ) :
  o000O0000o0o = ( Year % 100 ) << 9
  o000O0000o0o += ( Month << 5 )
  o000O0000o0o += Day
  return o000O0000o0o
  
 @ staticmethod
 def getHMS ( Hour , Minute , Second ) :
  Oo0O = 0
  Oo0O += ( Second >> 1 )
  Oo0O += Minute << 5
  Oo0O += Hour << 11
  return Oo0O
  
class WGCommand ( object ) :
 @ staticmethod
 def cmdRemoteOpenDoorInLocalnetworkDefault ( ) :
  return [ 0x17 , 0x40 , 0x00 , 0x00 , 0xFF , 0xFF , 0xFF , 0xFF , 0x01 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ]
  if 59 - 59: Ii + i1i1i1111I . I1Ii1I1 . oOO + i1I . i1
  if 34 - 34: iI1iII1I1I1i - ooo000 * i1iiIII111 - Iii1i
 @ staticmethod
 def cmdRemoteOpenDoorInLocalnetwork ( sn , doorno , inOrOut , virtualcurrentval , xid ) :
  oo000o00o0 = WGCommand . cmdRemoteOpenDoorInLocalnetworkDefault ( )
  WGTools . longToByte ( sn , oo000o00o0 , 4 , 4 )
  oo000o00o0 [ 8 ] = doorno
  WGTools . longToByte ( xid , oo000o00o0 , 40 , 4 )
  if inOrOut == 1 :
   oo000o00o0 [ 28 ] = 0
  else :
   oo000o00o0 [ 28 ] = 1
  WGTools . longToByte ( virtualcurrentval , oo000o00o0 , 20 , 8 )
  oo000o00o0 [ 32 ] = 0x5A
  if 170000000 < sn < 179999999 :
   oo000o00o0 [ 8 ] = 1
   oo000o00o0 [ 9 ] = doorno
  return oo000o00o0
  
 @ staticmethod
 def cmdremoteOpenDoorByCloudServer ( sn , doorno , inOrOut , virtualcurrentval , xid , floorNO = 0 ) :
  oo000o00o0 = WGCommand . cmdRemoteOpenDoorInLocalnetworkDefault ( )
  oo000o00o0 [ 0 ] = CMDTYPE_37
  WGTools . longToByte ( sn , oo000o00o0 , 4 , 4 )
  oo000o00o0 [ 8 ] = doorno
  oo000o00o0 [ 9 ] = floorNO
  WGTools . longToByte ( xid , oo000o00o0 , 40 , 4 )
  if inOrOut == 1 :
   oo000o00o0 [ 28 ] = 0
  else :
   oo000o00o0 [ 28 ] = 1
  WGTools . longToByte ( virtualcurrentval , oo000o00o0 , 20 , 8 )
  oo000o00o0 [ 32 ] = 0x5A
  return oo000o00o0
 @ staticmethod
 def cmdremoteExternBoardByCloudServer ( sn , externBoardNo , delay , xid ) :
  oo000o00o0 = WGCommand . cmdRemoteOpenDoorInLocalnetworkDefault ( )
  oo000o00o0 [ 0 ] = CMDTYPE_37
  WGTools . longToByte ( sn , oo000o00o0 , 4 , 4 )
  oo000o00o0 [ 8 ] = externBoardNo | 0xC0
  oo000o00o0 [ 10 ] = delay & 0xff
  oo000o00o0 [ 11 ] = ( delay >> 8 ) & 0xff
  WGTools . longToByte ( xid , oo000o00o0 , 40 , 4 )
  return oo000o00o0
 
 @ staticmethod
 def cmdgetrecordIndexReadByCloudServer ( sn , xid ) :
  O0o00OOOooOoo = [ 0x17 , 0xB4 , 0x00 , 0x00 , 0xFF , 0xFF , 0xFF , 0xFF , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ]
  O0o00OOOooOoo [ 0 ] = CMDTYPE_37
  WGTools . longToByte ( sn , O0o00OOOooOoo , 4 , 4 )
  WGTools . longToByte ( xid , O0o00OOOooOoo , 40 , 4 )
  return O0o00OOOooOoo
  
 @ staticmethod
 def cmdgetrecordParam1024ByCloudServer ( sn , recordIndex , xid ) :
  ooo00o00O0oo0 = [ 0 ] * 1024
  ii1ii = 0
  O0o00OOOooOoo = WGCommand . cmdgetrecordIndexReadByCloudServer ( sn , xid + ii1ii )
  for OoOOo00OoO00 in range ( 0 , 64 ) :
   ooo00o00O0oo0 [ ii1ii * 64 + OoOOo00OoO00 ] = O0o00OOOooOoo [ OoOOo00OoO00 ]
  ii1ii = 1
  O0o00OOOooOoo = WGCommand . cmdgetrecord64ByCloudServer ( sn , 0 , xid + ii1ii )
  for OoOOo00OoO00 in range ( 0 , 64 ) :
   ooo00o00O0oo0 [ ii1ii * 64 + OoOOo00OoO00 ] = O0o00OOOooOoo [ OoOOo00OoO00 ]
  ii1ii = 2
  O0o00OOOooOoo = WGCommand . cmdgetrecord64ByCloudServer ( sn , 0xffffffff , xid + ii1ii )
  for OoOOo00OoO00 in range ( 0 , 64 ) :
   ooo00o00O0oo0 [ ii1ii * 64 + OoOOo00OoO00 ] = O0o00OOOooOoo [ OoOOo00OoO00 ]
  ii1ii = 3
  O0o00OOOooOoo = WGCommand . cmdgetrecord64ByCloudServer ( sn , recordIndex , xid + ii1ii )
  for OoOOo00OoO00 in range ( 0 , 64 ) :
   ooo00o00O0oo0 [ ii1ii * 64 + OoOOo00OoO00 ] = O0o00OOOooOoo [ OoOOo00OoO00 ]
  return ooo00o00O0oo0
  if 12 - 12: I11iiIi11i1I + i1 . I1Ii1I1 % I11iiIi11i1I
  if 18 - 18: I1Ii1I1 / i1I % OooOoo * IIiIIiIi11I1
 @ staticmethod
 def cmdgetrecord64ByCloudServer ( sn , recordIndex , xid ) :
  O0o00OOOooOoo = [ 0x17 , 0xB0 , 0x00 , 0x00 , 0xFF , 0xFF , 0xFF , 0xFF , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ]
  O0o00OOOooOoo [ 0 ] = CMDTYPE_37
  WGTools . longToByte ( sn , O0o00OOOooOoo , 4 , 4 )
  WGTools . longToByte ( xid , O0o00OOOooOoo , 40 , 4 )
  WGTools . longToByte ( recordIndex , O0o00OOOooOoo , 8 , 4 )
  return O0o00OOOooOoo
 
 @ staticmethod
 def cmdgetrecord1024ByCloudServer ( sn , recordIndexToGetStart , xid ) :
  ooo00o00O0oo0 = [
 0 ] * 1024
  for ii1ii in range ( 0 , 16 ) :
   O0o00OOOooOoo = WGCommand . cmdgetrecord64ByCloudServer ( sn , recordIndexToGetStart + ii1ii , xid + ii1ii )
   for OoOOo00OoO00 in range ( 0 , 64 ) :
    ooo00o00O0oo0 [ ii1ii * 64 + OoOOo00OoO00 ] = O0o00OOOooOoo [ OoOOo00OoO00 ]
  return ooo00o00O0oo0
 
 @ staticmethod
 def cmdgetrecord1024_Card4ByCloudServer ( sn , recordIndexToGetStart , xid ) :
  ooo00o00O0oo0 = [
 0 ] * 1024
  ii1ii = 0
  O0o00OOOooOoo = WGCommand . cmdgetrecord64ByCloudServer ( sn , recordIndexToGetStart + ii1ii , xid + ii1ii )
  for OoOOo00OoO00 in range ( 0 , 64 ) :
   ooo00o00O0oo0 [ ii1ii * 64 + OoOOo00OoO00 ] = O0o00OOOooOoo [ OoOOo00OoO00 ]
  ooo00o00O0oo0 [ 64 ] = 0xaa
  ooo00o00O0oo0 [ 65 ] = 0x55
  ooo00o00O0oo0 [ 66 ] = 0x02
  ooo00o00O0oo0 [ 67 ] = 0x01
  return ooo00o00O0oo0
  
 @ staticmethod
 def cmdgetrecord1024_Card8ByCloudServer ( sn , recordIndexToGetStart , xid ) :
  if wgGlobal . supportNXP4G > 0 :
   return WGCommand . cmdgetrecord1024_16ByteByCloudServer ( sn , recordIndexToGetStart , xid )
  ooo00o00O0oo0 = [
 0 ] * 1024
  ii1ii = 0
  O0o00OOOooOoo = WGCommand . cmdgetrecord64ByCloudServer ( sn , recordIndexToGetStart + ii1ii , xid + ii1ii )
  for OoOOo00OoO00 in range ( 0 , 64 ) :
   ooo00o00O0oo0 [ ii1ii * 64 + OoOOo00OoO00 ] = O0o00OOOooOoo [ OoOOo00OoO00 ]
  ooo00o00O0oo0 [ 64 ] = 0xaa
  ooo00o00O0oo0 [ 65 ] = 0x55
  ooo00o00O0oo0 [ 66 ] = 0x02
  ooo00o00O0oo0 [ 67 ] = 0x02
  return ooo00o00O0oo0
  
 @ staticmethod
 def cmdgetrecord1024_16ByteByCloudServer ( sn , recordIndexToGetStart , xid ) :
  ooo00o00O0oo0 = [
 0 ] * 1024
  ii1ii = 0
  O0o00OOOooOoo = WGCommand . cmdgetrecord64ByCloudServer ( sn , recordIndexToGetStart + ii1ii , xid + ii1ii )
  for OoOOo00OoO00 in range ( 0 , 64 ) :
   ooo00o00O0oo0 [ ii1ii * 64 + OoOOo00OoO00 ] = O0o00OOOooOoo [ OoOOo00OoO00 ]
  ooo00o00O0oo0 [ 64 ] = 0xaa
  ooo00o00O0oo0 [ 65 ] = 0x55
  ooo00o00O0oo0 [ 66 ] = 0x02
  ooo00o00O0oo0 [ 67 ] = 0x03
  return ooo00o00O0oo0
 
 @ staticmethod
 def cmdsetrecordIndexReadByCloudServer ( sn , recordIndex , xid ) :
  O0o00OOOooOoo = [ 0x17 , 0xB2 , 0x00 , 0x00 , 0xFF , 0xFF , 0xFF , 0xFF , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ]
  O0o00OOOooOoo [ 0 ] = CMDTYPE_37
 
  WGTools . longToByte ( sn , O0o00OOOooOoo , 4 , 4 )
  WGTools . longToByte ( xid , O0o00OOOooOoo , 40 , 4 )
  WGTools . longToByte ( recordIndex , O0o00OOOooOoo , 8 , 4 )
  IiI = 0x55AAAA55
  WGTools . longToByte ( IiI , O0o00OOOooOoo , 12 , 4 )
  return O0o00OOOooOoo
  
 @ staticmethod
 def cmduploadAllPriviege64ByCloudServer ( sn , currentvalOfPrivilege , cardCount , indexOfPrivilege , xid ) :
  O0o00OOOooOoo = [ 0x17 , 0x56 , 0x00 , 0x00 , 0xFF , 0xFF , 0xFF , 0xFF , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ]
  O0o00OOOooOoo [ 0 ] = CMDTYPE_37
  WGTools . longToByte ( sn , O0o00OOOooOoo , 4 , 4 )
  WGTools . longToByte ( xid , O0o00OOOooOoo , 40 , 4 )
  WGTools . longToByte ( currentvalOfPrivilege [ 0 ] , O0o00OOOooOoo , 8 , 4 )
  
  i1i11i1iI1i1I = currentvalOfPrivilege [ 0 ] >> 16
  OoO = i1i11i1iI1i1I >> 16
  WGTools . longToByte ( OoO , O0o00OOOooOoo , 44 , 4 )
  
  O0o00OOOooOoo [ 8 + 4 ] = WGTools . getBCD ( currentvalOfPrivilege [ 1 ] . year // 100 )
  O0o00OOOooOoo [ 8 + 5 ] = WGTools . getBCD ( currentvalOfPrivilege [ 1 ] . year % 100 )
  O0o00OOOooOoo [ 8 + 6 ] = WGTools . getBCD ( currentvalOfPrivilege [ 1 ] . month )
  O0o00OOOooOoo [ 8 + 7 ] = WGTools . getBCD ( currentvalOfPrivilege [ 1 ] . day )
  
  O0o00OOOooOoo [ 8 + 8 ] = WGTools . getBCD ( currentvalOfPrivilege [ 2 ] . year // 100 )
  O0o00OOOooOoo [ 8 + 9 ] = WGTools . getBCD ( currentvalOfPrivilege [ 2 ] . year % 100 )
  O0o00OOOooOoo [ 8 + 10 ] = WGTools . getBCD ( currentvalOfPrivilege [ 2 ] . month )
  O0o00OOOooOoo [ 8 + 11 ] = WGTools . getBCD ( currentvalOfPrivilege [ 2 ] . day )
  O0o00OOOooOoo [ 38 ] = WGTools . getBCD ( currentvalOfPrivilege [ 2 ] . hour )
  O0o00OOOooOoo [ 39 ] = WGTools . getBCD ( currentvalOfPrivilege [ 2 ] . minute )
  if currentvalOfPrivilege [ 9 ] == 0 :
   if sn < 300000000 :
    O0o00OOOooOoo [ 49 ] = WGTools . getBCD ( currentvalOfPrivilege [ 2 ] . second )
    O0o00OOOooOoo [ 50 ] = WGTools . getBCD ( currentvalOfPrivilege [ 1 ] . hour )
    O0o00OOOooOoo [ 51 ] = WGTools . getBCD ( currentvalOfPrivilege [ 1 ] . minute )
    O0o00OOOooOoo [ 52 ] = WGTools . getBCD ( currentvalOfPrivilege [ 1 ] . second )
    
  O0o00OOOooOoo [ 8 + 12 ] = currentvalOfPrivilege [ 3 ]
  O0o00OOOooOoo [ 8 + 13 ] = currentvalOfPrivilege [ 4 ]
  O0o00OOOooOoo [ 8 + 14 ] = currentvalOfPrivilege [ 5 ]
  O0o00OOOooOoo [ 8 + 15 ] = currentvalOfPrivilege [ 6 ]
  WGTools . longToByte ( currentvalOfPrivilege [ 7 ] , O0o00OOOooOoo , 24 , 3 )
  WGTools . longToByte ( cardCount , O0o00OOOooOoo , 32 , 3 )
  WGTools . longToByte ( indexOfPrivilege + 1 , O0o00OOOooOoo , 35 , 3 )
  if currentvalOfPrivilege [ 9 ] == 3 or currentvalOfPrivilege [ 9 ] == 2 :
   O0o00OOOooOoo [ 48 ] = currentvalOfPrivilege [ 9 ]
  if len ( currentvalOfPrivilege [ 10 ] ) > 0 :
   ooo = currentvalOfPrivilege [ 10 ]
   O0o00OOOooOoo [ 21 ] , O0o00OOOooOoo [ 22 ] , O0o00OOOooOoo [ 23 ] , O0o00OOOooOoo [ 29 ] , O0o00OOOooOoo [ 30 ] , O0o00OOOooOoo [ 31 ] = ooo [ 0 ] , ooo [ 1 ] , ooo [ 2 ] , ooo [ 3 ] , ooo [ 4 ] , ooo [ 5 ]
  return O0o00OOOooOoo
 
 @ staticmethod
 def cmduploadAllPriviege1024ByCloudServer ( sn , privilegeList , cardCount , indexOfPrivilege ,
 xid ) :
  if ( indexOfPrivilege >= cardCount ) :
   return None
  ooo00o00O0oo0 = [
 0 ] * 1024
  for ii1ii in range ( 0 , 16 ) :
   O0o00OOOooOoo = WGCommand . cmduploadAllPriviege64ByCloudServer ( sn , privilegeList [ indexOfPrivilege + ii1ii ] , cardCount ,
 indexOfPrivilege + ii1ii , xid + ii1ii )
   for OoOOo00OoO00 in range ( 0 , 64 ) :
    ooo00o00O0oo0 [ ii1ii * 64 + OoOOo00OoO00 ] = O0o00OOOooOoo [ OoOOo00OoO00 ]
   if ( indexOfPrivilege + ii1ii + 1 >= cardCount ) :
    if ( ii1ii == 0 ) :
     return O0o00OOOooOoo
    break
  return ooo00o00O0oo0
  
 @ staticmethod
 def cmduploadAllPriviege1024_Card4ByCloudServer ( sn , privilegeList , cardCount , indexOfPrivilege , xid ) :
  if ( indexOfPrivilege >= cardCount ) :
   return None
  ooo00o00O0oo0 = [
 0 ] * 1024
  ii1ii = 0
  O0o00OOOooOoo = WGCommand . cmduploadAllPriviege64ByCloudServer ( sn , privilegeList [ indexOfPrivilege + ii1ii ] , cardCount ,
 indexOfPrivilege + ii1ii , xid + ii1ii )
  if indexOfPrivilege + ii1ii + 1 >= cardCount :
   return O0o00OOOooOoo
  for OoOOo00OoO00 in range ( 0 , 64 ) :
   ooo00o00O0oo0 [ ii1ii * 64 + OoOOo00OoO00 ] = O0o00OOOooOoo [ OoOOo00OoO00 ]
  ooo00o00O0oo0 [ 64 ] = 0xaa
  ooo00o00O0oo0 [ 65 ] = 0x55
  ooo00o00O0oo0 [ 66 ] = 0x01
  ooo00o00O0oo0 [ 67 ] = 0x01
  for iIi1IIii1iIii in range ( 0 , ( ( 1024 - 64 - 4 ) >> 2 ) ) :
   WGTools . longToByte ( privilegeList [ indexOfPrivilege + iIi1IIii1iIii + 1 ] [ 0 ] , ooo00o00O0oo0 , 68 + iIi1IIii1iIii * 4 , 4 )
   if ( cardCount <= indexOfPrivilege + iIi1IIii1iIii + 1 + 1 ) :
    break
  return ooo00o00O0oo0
  
 @ staticmethod
 def cmduploadAllPriviege1024_Card8ByCloudServer ( sn , privilegeList , cardCount , indexOfPrivilege , xid ) :
  if ( indexOfPrivilege >= cardCount ) :
   return None
  ooo00o00O0oo0 = [
 0 ] * 1024
  ii1ii = 0
  O0o00OOOooOoo = WGCommand . cmduploadAllPriviege64ByCloudServer ( sn , privilegeList [ indexOfPrivilege + ii1ii ] , cardCount ,
 indexOfPrivilege + ii1ii , xid + ii1ii )
  if ( indexOfPrivilege + ii1ii + 1 >= cardCount ) :
   if ( ii1ii == 0 ) :
    return O0o00OOOooOoo
  for OoOOo00OoO00 in range ( 0 , 64 ) :
   ooo00o00O0oo0 [ ii1ii * 64 + OoOOo00OoO00 ] = O0o00OOOooOoo [ OoOOo00OoO00 ]
  ooo00o00O0oo0 [ 64 ] = 0xaa
  ooo00o00O0oo0 [ 65 ] = 0x55
  ooo00o00O0oo0 [ 66 ] = 0x01
  ooo00o00O0oo0 [ 67 ] = 0x02
  for iIi1IIii1iIii in range ( 0 , ( ( 1024 - 64 - 4 ) >> 3 ) ) :
   WGTools . longToByte ( privilegeList [ indexOfPrivilege + iIi1IIii1iIii + 1 ] [ 0 ] , ooo00o00O0oo0 , 68 + iIi1IIii1iIii * 8 , 8 )
   if ( cardCount <= indexOfPrivilege + iIi1IIii1iIii + 1 + 1 ) :
    break
  return ooo00o00O0oo0
  
 @ staticmethod
 def cmduploadAllPriviege1024PostByCloudServer ( sn , privilegeList , cardCount , indexOfPrivilege , xid , totalPrivileges ,
 sentPrivileges ) :
  if ( indexOfPrivilege >= cardCount ) :
   return None
  ooo00o00O0oo0 = [
 0 ] * 1024
  for ii1ii in range ( 0 , 16 ) :
   O0o00OOOooOoo = WGCommand . cmduploadAllPriviege64ByCloudServer ( sn , privilegeList [ indexOfPrivilege + ii1ii ] ,
 totalPrivileges , indexOfPrivilege + ii1ii + sentPrivileges ,
 xid + ii1ii )
   for OoOOo00OoO00 in range ( 0 , 64 ) :
    ooo00o00O0oo0 [ ii1ii * 64 + OoOOo00OoO00 ] = O0o00OOOooOoo [ OoOOo00OoO00 ]
   if ( indexOfPrivilege + ii1ii + 1 >= cardCount ) :
    if ( ii1ii == 0 ) :
     return O0o00OOOooOoo
    break
  return ooo00o00O0oo0
 
 @ staticmethod
 def cmduploadAllPriviege1024_Card4PostByCloudServer ( sn , privilegeList , cardCount , indexOfPrivilege , xid ,
 totalPrivileges , sentPrivileges ) :
  if ( indexOfPrivilege >= cardCount ) :
   return None
  ooo00o00O0oo0 = [
 0 ] * 1024
  ii1ii = 0
  O0o00OOOooOoo = WGCommand . cmduploadAllPriviege64ByCloudServer ( sn , privilegeList [ indexOfPrivilege + ii1ii ] , totalPrivileges ,
 indexOfPrivilege + ii1ii + sentPrivileges , xid + ii1ii )
  if ( indexOfPrivilege + ii1ii + 1 >= cardCount ) :
   return O0o00OOOooOoo
  for OoOOo00OoO00 in range ( 0 , 64 ) :
   ooo00o00O0oo0 [ ii1ii * 64 + OoOOo00OoO00 ] = O0o00OOOooOoo [ OoOOo00OoO00 ]
  ooo00o00O0oo0 [ 64 ] = 0xaa
  ooo00o00O0oo0 [ 65 ] = 0x55
  ooo00o00O0oo0 [ 66 ] = 0x01
  ooo00o00O0oo0 [ 67 ] = 0x01
  for iIi1IIii1iIii in range ( 0 , ( ( 1024 - 64 - 4 ) >> 2 ) ) :
   WGTools . longToByte ( privilegeList [ indexOfPrivilege + iIi1IIii1iIii + 1 ] [ 0 ] , ooo00o00O0oo0 , 68 + iIi1IIii1iIii * 4 , 4 )
   if ( cardCount <= indexOfPrivilege + iIi1IIii1iIii + 1 + 1 ) :
    break
  return ooo00o00O0oo0
 
 @ staticmethod
 def cmduploadAllPriviege1024_Card8PostByCloudServer ( sn , privilegeList , cardCount , indexOfPrivilege , xid ,
 totalPrivileges , sentPrivileges ) :
  if ( indexOfPrivilege >= cardCount ) :
   return None
  ooo00o00O0oo0 = [
 0 ] * 1024
  ii1ii = 0
  O0o00OOOooOoo = WGCommand . cmduploadAllPriviege64ByCloudServer ( sn , privilegeList [ indexOfPrivilege + ii1ii ] , totalPrivileges ,
 indexOfPrivilege + ii1ii + sentPrivileges , xid + ii1ii )
  if indexOfPrivilege + ii1ii + 1 >= cardCount :
   if ii1ii == 0 :
    return O0o00OOOooOoo
  for OoOOo00OoO00 in range ( 0 , 64 ) :
   ooo00o00O0oo0 [ ii1ii * 64 + OoOOo00OoO00 ] = O0o00OOOooOoo [ OoOOo00OoO00 ]
  ooo00o00O0oo0 [ 64 ] = 0xaa
  ooo00o00O0oo0 [ 65 ] = 0x55
  ooo00o00O0oo0 [ 66 ] = 0x01
  ooo00o00O0oo0 [ 67 ] = 0x02
  for iIi1IIii1iIii in range ( 0 , ( ( 1024 - 64 - 4 ) >> 3 ) ) :
   WGTools . longToByte ( privilegeList [ indexOfPrivilege + iIi1IIii1iIii + 1 ] [ 0 ] , ooo00o00O0oo0 , 68 + iIi1IIii1iIii * 8 , 8 )
   if cardCount <= indexOfPrivilege + iIi1IIii1iIii + 1 + 1 :
    break
  return ooo00o00O0oo0
 @ staticmethod
 def cmduploadPrivieges0x50ByCloudServer ( sn , privilegeList , cardCount , indexOfPrivilege , xid ) :
  if indexOfPrivilege >= cardCount :
   return None
  ooo00o00O0oo0 = [
 0 ] * 1024
  for ii1ii in range ( 0 , 16 ) :
   O0o00OOOooOoo = WGCommand . cmduploadAllPriviege64ByCloudServer ( sn , privilegeList [ indexOfPrivilege + ii1ii ] , cardCount ,
 indexOfPrivilege + ii1ii , xid + ii1ii )
   O0o00OOOooOoo [ 1 ] = 0x50
   for OoOOo00OoO00 in range ( 0 , 64 ) :
    ooo00o00O0oo0 [ ii1ii * 64 + OoOOo00OoO00 ] = O0o00OOOooOoo [ OoOOo00OoO00 ]
   if indexOfPrivilege + ii1ii + 1 >= cardCount :
    if ii1ii == 0 :
     return O0o00OOOooOoo
    break
  return ooo00o00O0oo0
  if 29 - 29: Ooo0Ooo . i1 * I11iiIi11i1I
 @ staticmethod
 def cmdDeletePriviegeByCloudServer ( sn , privilegeList , cardCount , indexOfPrivilege , xid ) :
  if ( indexOfPrivilege >= cardCount ) :
   return None
  ooo00o00O0oo0 = [
 0 ] * 1024
  for ii1ii in range ( 0 , 16 ) :
   O0o00OOOooOoo = WGCommand . cmduploadAllPriviege64ByCloudServer ( sn , privilegeList [ indexOfPrivilege + ii1ii ] , cardCount ,
 indexOfPrivilege + ii1ii , xid + ii1ii )
   O0o00OOOooOoo [ 1 ] = 0x52
   for OoOOo00OoO00 in range ( 0 , 64 ) :
    ooo00o00O0oo0 [ ii1ii * 64 + OoOOo00OoO00 ] = O0o00OOOooOoo [ OoOOo00OoO00 ]
   if ( indexOfPrivilege + ii1ii + 1 >= cardCount ) :
    if ( ii1ii == 0 ) :
     return O0o00OOOooOoo
    break
  return ooo00o00O0oo0
 @ staticmethod
 def cmdEditPrivilegeLostCardByCloudServer ( sn , privilegeList , cardCount , indexOfPrivilege ,
 xid ) :
  if ( indexOfPrivilege >= cardCount ) :
   return None
  I1IO0OoOooo0oooO = privilegeList [ 0 ] [ 0 ]
  oO0oooooOoOOO = privilegeList [ 1 ] [ 0 ]
  
  if oO0oooooOoOOO == 0 and I1IO0OoOooo0oooO == 0 :
   return None
  if oO0oooooOoOOO == 0 :
   O0o00OOOooOoo = WGCommand . cmduploadAllPriviege64ByCloudServer ( sn , privilegeList [ 0 ] , 0 , 0 , xid + 0 )
   O0o00OOOooOoo [ 1 ] = 0x50
   return O0o00OOOooOoo
  if I1IO0OoOooo0oooO == 0 :
   O0o00OOOooOoo = WGCommand . cmduploadAllPriviege64ByCloudServer ( sn , privilegeList [ 1 ] , 0 , 0 , xid + 0 )
   O0o00OOOooOoo [ 1 ] = 0x52
   return O0o00OOOooOoo
   if 25 - 25: Iii1i - i1 . ooo000
  ooo00o00O0oo0 = [
 0 ] * 1024
  O0o00OOOooOoo = WGCommand . cmduploadAllPriviege64ByCloudServer ( sn , privilegeList [ 0 ] , 0 , 0 , xid + 0 )
  O0o00OOOooOoo [ 1 ] = 0x50
  for OoOOo00OoO00 in range ( 0 , 64 ) :
   ooo00o00O0oo0 [ 0 * 64 + OoOOo00OoO00 ] = O0o00OOOooOoo [ OoOOo00OoO00 ]
  O0o00OOOooOoo = WGCommand . cmduploadAllPriviege64ByCloudServer ( sn , privilegeList [ 1 ] , 0 , 0 , xid + 1 )
  O0o00OOOooOoo [ 1 ] = 0x52
  for OoOOo00OoO00 in range ( 0 , 64 ) :
   ooo00o00O0oo0 [ 1 * 64 + OoOOo00OoO00 ] = O0o00OOOooOoo [ OoOOo00OoO00 ]
  return ooo00o00O0oo0
 @ staticmethod
 def cmdclearPriviege64ByCloudServer ( sn , xid ) :
  O0o00OOOooOoo = [ 0x17 , 0x54 , 0x00 , 0x00 , 0xFF , 0xFF , 0xFF , 0xFF , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ]
  O0o00OOOooOoo [ 0 ] = CMDTYPE_37
  O0o00OOOooOoo [ 1 ] = 0x54
  WGTools . longToByte ( sn , O0o00OOOooOoo , 4 , 4 )
  WGTools . longToByte ( xid , O0o00OOOooOoo , 40 , 4 )
  IiI = 0x55AAAA55
  WGTools . longToByte ( IiI , O0o00OOOooOoo , 8 , 4 )
  return O0o00OOOooOoo
  if 86 - 86: ooo000 - oOo0O00
 @ staticmethod
 def cmdgetPriviegeNum64ByCloudServer ( sn , xid ) :
  O0o00OOOooOoo = [ 0x17 , 0x58 , 0x00 , 0x00 , 0xFF , 0xFF , 0xFF , 0xFF , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ]
  O0o00OOOooOoo [ 0 ] = CMDTYPE_37
  O0o00OOOooOoo [ 1 ] = 0x58
  WGTools . longToByte ( sn , O0o00OOOooOoo , 4 , 4 )
  WGTools . longToByte ( xid , O0o00OOOooOoo , 40 , 4 )
  return O0o00OOOooOoo
 @ staticmethod
 def cmdgetPriviegeInfoByCardNO64ByCloudServer ( sn , cardNO , xid ) :
  O0o00OOOooOoo = [ 0x17 , 0x5A , 0x00 , 0x00 , 0xFF , 0xFF , 0xFF , 0xFF , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ]
  O0o00OOOooOoo [ 0 ] = CMDTYPE_37
  O0o00OOOooOoo [ 1 ] = 0x5A
  WGTools . longToByte ( cardNO , O0o00OOOooOoo , 8 , 4 )
  i1i11i1iI1i1I = cardNO >> 16
  OoO = i1i11i1iI1i1I >> 16
  WGTools . longToByte ( OoO , O0o00OOOooOoo , 44 , 4 )
  WGTools . longToByte ( sn , O0o00OOOooOoo , 4 , 4 )
  WGTools . longToByte ( xid , O0o00OOOooOoo , 40 , 4 )
  return O0o00OOOooOoo
 @ staticmethod
 def cmdgetPriviegeInfoByIndex64ByCloudServer ( sn , cardNOIndex , xid ) :
  O0o00OOOooOoo = [ 0x17 , 0x5C , 0x00 , 0x00 , 0xFF , 0xFF , 0xFF , 0xFF , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ]
  O0o00OOOooOoo [ 0 ] = CMDTYPE_37
  O0o00OOOooOoo [ 1 ] = 0x5C
  WGTools . longToByte ( cardNOIndex , O0o00OOOooOoo , 8 , 4 )
  WGTools . longToByte ( sn , O0o00OOOooOoo , 4 , 4 )
  WGTools . longToByte ( xid , O0o00OOOooOoo , 40 , 4 )
  return O0o00OOOooOoo
 @ staticmethod
 def cmdgetPriviegeInfoByIndex1024ByCloudServer ( sn , cardNOIndexStart , xid ) :
  ooo00o00O0oo0 = [ 0 ] * 1024
  oO = 0
  II11I = xid
  while oO < 16 :
   ooo00o00O0oo0 [ 0 + 64 * oO ] = CMDTYPE_37
   ooo00o00O0oo0 [ 1 + 64 * oO ] = 0x5C
   WGTools . longToByte ( cardNOIndexStart + oO , ooo00o00O0oo0 , 8 + 64 * oO , 4 )
   WGTools . longToByte ( sn , ooo00o00O0oo0 , 4 + 64 * oO , 4 )
   WGTools . longToByte ( II11I , ooo00o00O0oo0 , 40 + 64 * oO , 4 )
   oO += 1
   II11I += 1
  return ooo00o00O0oo0
 @ staticmethod
 def cmdgetComm64ByCloudServer ( sn , strCommCommand , xid ) :
  O0o00OOOooOoo = [ 0x17 , 0x00 , 0x00 , 0x00 , 0xFF , 0xFF , 0xFF , 0xFF , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ]
  O0o0O = strCommCommand . replace ( " " , "" )
  if len ( O0o0O ) == 64 * 2 :
   O00oo0 = ( binascii . unhexlify ( O0o0O ) )
  else :
   return None
  for ii1ii in range ( 0 , 64 ) :
   O0o00OOOooOoo [ ii1ii ] = O00oo0 [ ii1ii ]
  O0o00OOOooOoo [ 0 ] = CMDTYPE_37
  WGTools . longToByte ( sn , O0o00OOOooOoo , 4 , 4 )
  WGTools . longToByte ( xid , O0o00OOOooOoo , 40 , 4 )
  return O0o00OOOooOoo
  
 @ staticmethod
 def cmdgetComm64X37 ( sn , strCommCommand , xid ) :
  if type ( strCommCommand ) is str :
   O0o00OOOooOoo = bytearray ( binascii . unhexlify ( strCommCommand . replace ( " " , "" ) ) )
  else :
   O0o00OOOooOoo = bytearray ( binascii . unhexlify ( strCommCommand ) )
  if ( len ( O0o00OOOooOoo ) < 64 ) :
   iiii = [ 0 ] * 64
   for ii1ii in range ( 0 , len ( O0o00OOOooOoo ) ) :
    iiii [ ii1ii ] = O0o00OOOooOoo [ ii1ii ]
   O0o00OOOooOoo = iiii
  O0o00OOOooOoo [ 0 ] = CMDTYPE_37
  WGTools . longToByte ( sn , O0o00OOOooOoo , 4 , 4 )
  WGTools . longToByte ( xid , O0o00OOOooOoo , 40 , 4 )
  return O0o00OOOooOoo
 
 @ staticmethod
 def cmdAdjustTimeByCloudServer ( sn , newtime , xid ) :
  O0o00OOOooOoo = [ 0x17 , 0x30 , 0x00 , 0x00 , 0xFF , 0xFF , 0xFF , 0xFF , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ]
  O0o00OOOooOoo [ 0 ] = CMDTYPE_37
  O0o00OOOooOoo [ 1 ] = 0x30
  WGTools . longToByte ( sn , O0o00OOOooOoo , 4 , 4 )
  WGTools . longToByte ( xid , O0o00OOOooOoo , 40 , 4 )
  II1 = time . localtime ( time . time ( ) )
  if not ( newtime is None ) :
   II1 = time . strptime ( newtime ,
 '%Y-%m-%d %H:%M:%S' )
  O0o00OOOooOoo [ 8 ] = WGTools . getBCD ( II1 . tm_year // 100 )
  O0o00OOOooOoo [ 8 + 1 ] = WGTools . getBCD ( II1 . tm_year % 100 )
  O0o00OOOooOoo [ 8 + 2 ] = WGTools . getBCD ( II1 . tm_mon )
  O0o00OOOooOoo [ 8 + 3 ] = WGTools . getBCD ( II1 . tm_mday )
  O0o00OOOooOoo [ 8 + 4 ] = WGTools . getBCD ( II1 . tm_hour )
  O0o00OOOooOoo [ 8 + 5 ] = WGTools . getBCD ( II1 . tm_min )
  O0o00OOOooOoo [ 8 + 6 ] = WGTools . getBCD ( II1 . tm_sec )
  return O0o00OOOooOoo
  
 @ staticmethod
 def cmdSetControlModeByCloudServer ( sn , doorno , mode , doordelay , xid ) :
  O0o00OOOooOoo = [ 0x17 , 0x30 , 0x00 , 0x00 , 0xFF , 0xFF , 0xFF , 0xFF , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ]
  O0o00OOOooOoo [ 0 ] = CMDTYPE_37
  O0o00OOOooOoo [ 1 ] = 0x80
  WGTools . longToByte ( sn , O0o00OOOooOoo , 4 , 4 )
  O0o00OOOooOoo [ 8 ] = doorno
  O0o00OOOooOoo [ 9 ] = mode
  O0o00OOOooOoo [ 10 ] = doordelay
  WGTools . longToByte ( xid , O0o00OOOooOoo , 40 , 4 )
  return O0o00OOOooOoo
  if 69 - 69: I1I / i1 % I1Ii1I1 % oOO
  if 96 - 96: Oo - i1I * iI1iII1I1I1i + Ooo0Ooo * Oo
 @ staticmethod
 def cmdGetControlModeByCloudServer ( sn , xid ) :
  ooo00o00O0oo0 = [ 0 ] * 1024
  iI1I1i11II = (
 '820000FFFFFFFF01' , '820000FFFFFFFF02' , '820000FFFFFFFF03' ,
 '820000FFFFFFFF04' )
  oO = 0
  while oO < len ( iI1I1i11II ) :
   if 41 - 41: IiIIii11Ii + Ooo0Ooo - i1iiIII111 * i1 % i1I
   I1IIIIIi1i = '17{}0000FFFFFFFF' . format ( iI1I1i11II [ oO ] )
   O0o00OOOooOoo = WGCommand . cmdgetComm64X37 ( sn , I1IIIIIi1i , xid + oO )
   ooo00o00O0oo0 [ oO * 64 : ( oO + 1 ) * 64 ] = O0o00OOOooOoo [ 0 : 64 ]
   oO += 1
  return ooo00o00O0oo0
  if 37 - 37: I11iiIi11i1I . oOo0O00 / oOo0O00 . I1I / i1iiIII111
  if 3 - 3: oOO + oOO % i1I % Oo / iI1iII1I1I1i . IiIIii11Ii
 @ staticmethod
 def cmdAdjustTime ( sn , newtime , xid ) :
  O0o00OOOooOoo = [ 0x17 , 0x30 , 0x00 , 0x00 , 0xFF , 0xFF , 0xFF , 0xFF , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ]
  O0o00OOOooOoo [ 0 ] = CMDTYPE_37
  O0o00OOOooOoo [ 1 ] = 0x30
  WGTools . longToByte ( sn , O0o00OOOooOoo , 4 , 4 )
  WGTools . longToByte ( xid , O0o00OOOooOoo , 40 , 4 )
  II1 = time . localtime ( time . time ( ) )
  if ( not ( newtime == None ) ) :
   II1 = time . strptime ( newtime ,
 '%Y-%m-%d %H:%M:%S' )
  O0o00OOOooOoo [ 8 ] = WGTools . getBCD ( II1 . tm_year // 100 )
  O0o00OOOooOoo [ 8 + 1 ] = WGTools . getBCD ( II1 . tm_year % 100 )
  O0o00OOOooOoo [ 8 + 2 ] = WGTools . getBCD ( II1 . tm_mon )
  O0o00OOOooOoo [ 8 + 3 ] = WGTools . getBCD ( II1 . tm_mday )
  O0o00OOOooOoo [ 8 + 4 ] = WGTools . getBCD ( II1 . tm_hour )
  O0o00OOOooOoo [ 8 + 5 ] = WGTools . getBCD ( II1 . tm_min )
  O0o00OOOooOoo [ 8 + 6 ] = WGTools . getBCD ( II1 . tm_sec )
  return O0o00OOOooOoo
  if 20 - 20: IiIIii11Ii + i1I
  if 32 - 32: oOo0O00 + i1i1i1111I
  if 74 - 74: I1I % i1i1i1111I * i1iiIII111 * IIiIIiIi11I1
 @ staticmethod
 def checkCompressSend ( wgCommStatusVal ) :
  I11i11Ii11Iii = wgCommStatusVal . privilegesAll [ wgCommStatusVal . privilegesSentIndex ]
  OOoo000o = 240
  if wgCommStatusVal . cardbyte8 :
   OOoo000o = 120
  if OOoo000o > wgCommStatusVal . totalPrivilege - wgCommStatusVal . privilegesSentIndex :
   OOoo000o = wgCommStatusVal . totalPrivilege - wgCommStatusVal . privilegesSentIndex
  if OOoo000o > wgCommStatusVal . cardCount :
   OOoo000o = wgCommStatusVal . cardCount
  II1 = datetime . datetime . now ( )
  o0oO00 = len ( I11i11Ii11Iii )
  for ii1ii in range ( 1 , OOoo000o ) :
   I1iii11II1 = wgCommStatusVal . privilegesAll [ ii1ii ]
   if 74 - 74: i1 . oOo0O00 - OooOoo - i1iiIII111 / i1i1i1111I
   if ( ( ( I11i11Ii11Iii [ 1 ] == I1iii11II1 [ 1 ] )
   or ( ( II1 >= I11i11Ii11Iii [ 1 ] ) and ( II1 >= I1iii11II1 [ 1 ] ) ) )
   # Ii % ooo000 % i1i1i1111I + ooo000
   and ( I11i11Ii11Iii [ 2 : o0oO00 ] == next [ 2 : o0oO00 ] ) ) :
    pass
   else :
    return False
  return True
  if 65 - 65: OooOoo * IIiIIiIi11I1 / I1I % IIiIIiIi11I1
  if 51 - 51: I1I % IiI11Ii111 % I11iiIi11i1I * i1 / ooOOO . Ooo0Ooo
 @ staticmethod
 def cmdgetRunInformationByCloudServer ( sn , xid ) :
  ooo00o00O0oo0 = [ 0 ] * 1024
  iI1I1i11II = (
 '20' , '58' , 'B4' , '94' , '820000FFFFFFFF01' , '820000FFFFFFFF02' , '820000FFFFFFFF03' ,
 '820000FFFFFFFF04' )
  oO = 0
  while oO < len ( iI1I1i11II ) :
   if 42 - 42: i1i1i1111I % Ooo0Ooo . IiIIii11Ii - I1I + IiIIii11Ii + IiI11Ii111
   I1IIIIIi1i = '17{}0000FFFFFFFF' . format ( iI1I1i11II [ oO ] )
   O0o00OOOooOoo = WGCommand . cmdgetComm64X37 ( sn , I1IIIIIi1i , xid + oO )
   ooo00o00O0oo0 [ oO * 64 : ( oO + 1 ) * 64 ] = O0o00OOOooOoo [ 0 : 64 ]
   oO += 1
  return ooo00o00O0oo0
  if 84 - 84: oOo0O00
 @ staticmethod
 def cmdgetConfigure1024ByCloudServer ( sn , xid ) :
  ooo00o00O0oo0 = [ 0 ] * 1024
  ooo00o00O0oo0 [ 0 ] = CMDTYPE_37
  ooo00o00O0oo0 [ 1 ] = 0xF4
  WGTools . longToByte ( sn , ooo00o00O0oo0 , 4 , 4 )
  WGTools . longToByte ( xid , ooo00o00O0oo0 , 40 , 4 )
  ooo00o00O0oo0 [ 64 + 4 ] = 0x55
  ooo00o00O0oo0 [ 65 + 4 ] = 0xaa
  ooo00o00O0oo0 [ 66 + 4 ] = 0xaa
  ooo00o00O0oo0 [ 67 + 4 ] = 0x55
  return ooo00o00O0oo0
  if 22 - 22: iI1iII1I1I1i % OooOoo % iI1iII1I1I1i
 @ staticmethod
 def cmduploadConfigure1024ByCloudServer ( sn , dataNeedUpdate , dataParam ,
 xid ) :
  ooo00o00O0oo0 = [ 0 ] * 1024
  ooo00o00O0oo0 [ 0 ] = CMDTYPE_37
  ooo00o00O0oo0 [ 1 ] = 0xF2
  WGTools . longToByte ( sn , ooo00o00O0oo0 , 4 , 4 )
  WGTools . longToByte ( xid , ooo00o00O0oo0 , 40 , 4 )
  ooo00o00O0oo0 [ 64 + 4 ] = 0x55
  ooo00o00O0oo0 [ 65 + 4 ] = 0xaa
  ooo00o00O0oo0 [ 66 + 4 ] = 0xaa
  ooo00o00O0oo0 [ 67 + 4 ] = 0x55
  if 6 - 6: IiIIii11Ii / OooOoo
  if 97 - 97: Oo . Ii * IiI11Ii111 / oOo0O00 / i1iiIII111 . Oo
  ooo00o00O0oo0 [ 72 : ( 72 + 64 ) ] = dataNeedUpdate [ 0 : 64 ]
  ooo00o00O0oo0 [ 136 : ( 136 + 512 ) ] = dataParam [ 0 : 512 ]
  return ooo00o00O0oo0
  if 40 - 40: Iii1i - I1I + oOO * I1I
 @ staticmethod
 def cmdgetControlSeg1024ByCloudServer ( sn , controlseglist , start , xid ) :
  if start >= len ( controlseglist ) :
   return None
  ooo00o00O0oo0 = [ 0 ] * 1024
  oO = 0
  II11i111iI = len ( controlseglist )
  while oO < 16 and oO + start < II11i111iI :
   ooo00o00O0oo0 [ 0 + 64 * oO ] = CMDTYPE_37
   ooo00o00O0oo0 [ 1 + 64 * oO ] = 0x98
   ooo00o00O0oo0 [ 8 + 64 * oO ] = controlseglist [ start + oO ] [ 8 ]
   WGTools . longToByte ( sn , ooo00o00O0oo0 , 4 + 64 * oO , 4 )
   WGTools . longToByte ( xid , ooo00o00O0oo0 , 40 + 64 * oO , 4 )
   oO += 1
  return ooo00o00O0oo0
  if 75 - 75: Ii % I1Ii1I1 + oOo0O00 . IiI11Ii111 / Ii + iI1iII1I1I1i
 @ staticmethod
 def cmdclearControlSeg64ByCloudServer ( sn , xid ) :
  O0o00OOOooOoo = [ 0x17 , 0x8A , 0x00 , 0x00 , 0xFF , 0xFF , 0xFF , 0xFF , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ]
  O0o00OOOooOoo [ 0 ] = CMDTYPE_37
  O0o00OOOooOoo [ 1 ] = 0x8A
  WGTools . longToByte ( sn , O0o00OOOooOoo , 4 , 4 )
  WGTools . longToByte ( xid , O0o00OOOooOoo , 40 , 4 )
  IiI = 0x55AAAA55
  WGTools . longToByte ( IiI , O0o00OOOooOoo , 8 , 4 )
  return O0o00OOOooOoo
  if 84 - 84: i1i1i1111I
 @ staticmethod
 def cmduploadControlSeg1024ByCloudServer ( sn , controlseglist , start , xid ) :
  if start >= len ( controlseglist ) :
   return None
  ooo00o00O0oo0 = [ 0 ] * 1024
  oO = 0
  II11i111iI = len ( controlseglist )
  while oO < 16 and oO + start < II11i111iI :
   ooo00o00O0oo0 [ 0 + 64 * oO ] = CMDTYPE_37
   ooo00o00O0oo0 [ 1 + 64 * oO ] = 0x88
   ooo00o00O0oo0 [ 8 + 64 * oO : 36 + 1 + 64 * oO ] = controlseglist [ start + oO ] [ 8 : 36 + 1 ]
   WGTools . longToByte ( sn , ooo00o00O0oo0 , 4 + 64 * oO , 4 )
   WGTools . longToByte ( xid + oO , ooo00o00O0oo0 , 40 + 64 * oO , 4 )
   oO += 1
  return ooo00o00O0oo0
  if 50 - 50: IiIIii11Ii + Iii1i . ooo000 + ooo000 / Oo % i1iiIII111
  if 63 - 63: i1i1i1111I % I1I / iI1iII1I1I1i % Iii1i % Ii
 @ staticmethod
 def cmdgetrecord1024_960ByCloudServer ( sn , recordIndexToGetStart , xid , spec = 0 ) :
  ooo00o00O0oo0 = [
 0 ] * 1024
  ii1ii = 0
  O0o00OOOooOoo = WGCommand . cmdgetrecord64ByCloudServer ( sn , recordIndexToGetStart + ii1ii , xid + ii1ii )
  if spec > 0 :
   WGTools . longToByte ( spec , O0o00OOOooOoo , 4 + 8 , 4 )
  for OoOOo00OoO00 in range ( 0 , 64 ) :
   ooo00o00O0oo0 [ ii1ii * 64 + OoOOo00OoO00 ] = O0o00OOOooOoo [ OoOOo00OoO00 ]
  ooo00o00O0oo0 [ 64 ] = 0xaa
  ooo00o00O0oo0 [ 65 ] = 0x55
  ooo00o00O0oo0 [ 66 ] = 0x02
  ooo00o00O0oo0 [ 67 ] = 0x99
  return ooo00o00O0oo0
  if 32 - 32: i1iiIII111 + ooo000 - I1Ii1I1 * IiIIii11Ii . IiIIii11Ii
 @ staticmethod
 def cmdgetControlSegmentInfoByIndex1024ByCloudServer ( sn , IndexStart , xid ) :
  if 46 - 46: i1 + ooOOO % ooOOO . Iii1i - ooOOO % i1
  if IndexStart > 254 :
   return None
  ooo00o00O0oo0 = [ 0 ] * 1024
  oO = 0
  if 20 - 20: OooOoo - ooo000 . I11iiIi11i1I
  II11I = xid
  while oO < 16 :
   ooo00o00O0oo0 [ 0 + 64 * oO ] = CMDTYPE_37
   ooo00o00O0oo0 [ 1 + 64 * oO ] = 0x98
   WGTools . longToByte ( IndexStart + oO , ooo00o00O0oo0 , 8 + 64 * oO , 4 )
   WGTools . longToByte ( sn , ooo00o00O0oo0 , 4 + 64 * oO , 4 )
   WGTools . longToByte ( II11I , ooo00o00O0oo0 , 40 + 64 * oO , 4 )
   oO += 1
   II11I += 1
   if IndexStart + oO > 254 :
    break
  return ooo00o00O0oo0
  if 87 - 87: i1 * i1 - OooOoo % oOo0O00 - IiI11Ii111
 @ staticmethod
 def cmdclearAllcontrolseg64ByCloudServer ( sn , xid ) :
  O0o00OOOooOoo = [ 0x17 , 0x8A , 0x00 , 0x00 , 0xFF , 0xFF , 0xFF , 0xFF , 0x55 , 0xaa , 0xaa , 0x55 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ]
  O0o00OOOooOoo [ 0 ] = CMDTYPE_37
  WGTools . longToByte ( sn , O0o00OOOooOoo , 4 , 4 )
  WGTools . longToByte ( xid , O0o00OOOooOoo , 40 , 4 )
  return O0o00OOOooOoo
  if 43 - 43: OooOoo % OooOoo / oOO % I1I
 @ staticmethod
 def cmdEraseFlash4PrivilegeByCloudServer ( sn , validprivlen , xid ) :
  if 18 - 18: I11iiIi11i1I * Ooo0Ooo / OooOoo
  ooo00o00O0oo0 = [
 0 ] * 1024
  if not validprivlen % 512 == 0 :
   return None
  if validprivlen == 0 :
   return None
  I11 = validprivlen * 8
  I11IIiiI1 = [ I11 , I11 + 4096 , I11 + 800 * 1024 , I11 + 800 * 1024 + 4096 ]
  for ii1ii in range ( 0 , 4 ) :
   O0o00OOOooOoo = WGCommand . cmdEraseFlash4Privilege64ByCloudServer ( sn , I11IIiiI1 [ ii1ii ] , xid + ii1ii )
   for OoOOo00OoO00 in range ( 0 , 64 ) :
    ooo00o00O0oo0 [ ii1ii * 64 + OoOOo00OoO00 ] = O0o00OOOooOoo [ OoOOo00OoO00 ]
  return ooo00o00O0oo0
  if 93 - 93: I1Ii1I1
 @ staticmethod
 def cmdEraseFlash4Privilege64ByCloudServer ( sn , flashloc , xid ) :
  O0o00OOOooOoo = [ 0x17 , 0xba , 0x00 , 0x00 , 0xFF , 0xFF , 0xFF , 0xFF , 0x55 , 0xaa , 0xaa , 0x55 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ]
  O0o00OOOooOoo [ 0 ] = CMDTYPE_37
  WGTools . longToByte ( sn , O0o00OOOooOoo , 4 , 4 )
  WGTools . longToByte ( flashloc , O0o00OOOooOoo , 12 , 4 )
  WGTools . longToByte ( xid , O0o00OOOooOoo , 40 , 4 )
  return O0o00OOOooOoo
  if 41 - 41: Iii1i * i1iiIII111
  if 53 - 53: iI1iII1I1I1i + ooOOO * I1I / Oo
  if 17 - 17: IiI11Ii111 . IiI11Ii111
  if 35 - 35: IiI11Ii111 % IiI11Ii111 / i1 / Iii1i * IiIIii11Ii
  if 11 - 11: OooOoo - IiI11Ii111 % IiIIii11Ii - ooo000 / IIiIIiIi11I1 - OooOoo
  if 21 - 21: Ii / Ooo0Ooo
  if 98 - 98: ooOOO
  if 53 - 53: I1I * I1I
  if 9 - 9: IiI11Ii111 - IIiIIiIi11I1
  if 89 - 89: i1 - ooo000 - Ii
  if 78 - 78: i1iiIII111 - IiI11Ii111 - i1I * oOO % Ii % I11iiIi11i1I
  if 14 - 14: Ii - I11iiIi11i1I / ooo000 % Ii
  if 72 - 72: Ii % oOo0O00 / ooo000 - oOo0O00
  if 100 - 100: I1Ii1I1 - oOo0O00 - IiI11Ii111
  if 7 - 7: OooOoo % iI1iII1I1I1i - I11iiIi11i1I . I1Ii1I1 . oOO % OooOoo
  if 51 - 51: iI1iII1I1I1i + I1Ii1I1 . i1I - I1I
 @ staticmethod
 def cmduploadAllcontrolseg1024PostByCloudServer ( sn , controlsegList , cardCount , indexOfcontrolseg , xid ,
 totalcontrolsegs ,
 sentcontrolsegs ) :
  ooo00o00O0oo0 = [
 0 ] * 1024
  for ii1ii in range ( 0 , 16 ) :
   if controlsegList [ indexOfcontrolseg + ii1ii ] [ 0 ] > 254 :
    if ii1ii == 0 :
     return None
    break
   O0o00OOOooOoo = WGCommand . cmduploadAllcontrolseg64ByCloudServer ( sn , controlsegList [ indexOfcontrolseg + ii1ii ] , xid + ii1ii )
   for OoOOo00OoO00 in range ( 0 , 64 ) :
    ooo00o00O0oo0 [ ii1ii * 64 + OoOOo00OoO00 ] = O0o00OOOooOoo [ OoOOo00OoO00 ]
   if ( indexOfcontrolseg + ii1ii + 1 >= cardCount ) :
    if ( ii1ii == 0 ) :
     return O0o00OOOooOoo
    break
  return ooo00o00O0oo0
  if 59 - 59: ooOOO
 @ staticmethod
 def cmduploadAllcontrolseg64ByCloudServer ( sn , currentvalOfcontrolseg , xid ) :
  O0o00OOOooOoo = [ 0x17 , 0x88 , 0x00 , 0x00 , 0xFF , 0xFF , 0xFF , 0xFF , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ]
  O0o00OOOooOoo [ 0 ] = CMDTYPE_37
  WGTools . longToByte ( sn , O0o00OOOooOoo , 4 , 4 )
  WGTools . longToByte ( xid , O0o00OOOooOoo , 40 , 4 )
  O0o00OOOooOoo [ 8 ] = currentvalOfcontrolseg [ 0 ]
  O0o00OOOooOoo [ 5 + 4 ] = WGTools . getBCD ( currentvalOfcontrolseg [ 1 ] . year // 100 )
  O0o00OOOooOoo [ 5 + 5 ] = WGTools . getBCD ( currentvalOfcontrolseg [ 1 ] . year % 100 )
  O0o00OOOooOoo [ 5 + 6 ] = WGTools . getBCD ( currentvalOfcontrolseg [ 1 ] . month )
  O0o00OOOooOoo [ 5 + 7 ] = WGTools . getBCD ( currentvalOfcontrolseg [ 1 ] . day )
  O0o00OOOooOoo [ 9 + 4 ] = WGTools . getBCD ( currentvalOfcontrolseg [ 2 ] . year // 100 )
  O0o00OOOooOoo [ 9 + 5 ] = WGTools . getBCD ( currentvalOfcontrolseg [ 2 ] . year % 100 )
  O0o00OOOooOoo [ 9 + 6 ] = WGTools . getBCD ( currentvalOfcontrolseg [ 2 ] . month )
  O0o00OOOooOoo [ 9 + 7 ] = WGTools . getBCD ( currentvalOfcontrolseg [ 2 ] . day )
  for o0ooo0O0Oo00O in range ( 7 ) :
   O0o00OOOooOoo [ 17 + o0ooo0O0Oo00O ] = currentvalOfcontrolseg [ o0ooo0O0Oo00O + 3 ]
  for IIiiI11iii in range ( 6 ) :
   O0o00OOOooOoo [ 24 + 2 * IIiiI11iii ] = WGTools . getBCD ( currentvalOfcontrolseg [ 10 + IIiiI11iii ] . hour )
   O0o00OOOooOoo [ 24 + 2 * IIiiI11iii + 1 ] = WGTools . getBCD ( currentvalOfcontrolseg [ 10 + IIiiI11iii ] . minute )
  O0o00OOOooOoo [ 36 ] = currentvalOfcontrolseg [ 16 ]
  O0o00OOOooOoo [ 47 ] = currentvalOfcontrolseg [ 17 ]
  return O0o00OOOooOoo
  if 23 - 23: Ooo0Ooo . oOo0O00 + iI1iII1I1I1i * I1Ii1I1 + OooOoo . I1I
 @ staticmethod
 def cmdgetrecord1024_64byteByCloudServer ( sn , recordIndexToGetStart , recordIndexToGetEnd , xid ) :
  ooo00o00O0oo0 = [
 0 ] * 1024
  ii1ii = 0
  O0o00OOOooOoo = WGCommand . cmdgetrecord64ByCloudServer ( sn , recordIndexToGetStart + ii1ii , xid + ii1ii )
  II = int ( ( recordIndexToGetEnd - recordIndexToGetStart ) / 15 ) + 1
  for ii1ii in range ( 0 , 16 ) :
   WGTools . longToByte ( recordIndexToGetStart + ii1ii * II , O0o00OOOooOoo , 8 , 4 )
   if ii1ii == 15 :
    WGTools . longToByte ( recordIndexToGetEnd , O0o00OOOooOoo , 8 , 4 )
   if ii1ii == 0 :
    WGTools . longToByte ( recordIndexToGetStart , O0o00OOOooOoo , 8 , 4 )
   for OoOOo00OoO00 in range ( 0 , 64 ) :
    ooo00o00O0oo0 [ ii1ii * 64 + OoOOo00OoO00 ] = O0o00OOOooOoo [ OoOOo00OoO00 ]
    if 64 - 64: Iii1i % IIiIIiIi11I1 % I1I / i1I
  return ooo00o00O0oo0
  if 85 - 85: Ooo0Ooo - i1i1i1111I - IiI11Ii111 % Iii1i
 @ staticmethod
 def cmduploadAllHolidayConfig1024PostByCloudServer ( sn , controlsegList , cardCount , indexOfcontrolseg ,
 xid ) :
  ooo00o00O0oo0 = [ 0 ] * 1024
  for ii1ii in range ( 0 , 16 ) :
   O0o00OOOooOoo = WGCommand . cmduploadAllHolidayConfig64ByCloudServer ( sn , controlsegList [ indexOfcontrolseg + ii1ii ] , xid + ii1ii )
   for OoOOo00OoO00 in range ( 0 , 64 ) :
    ooo00o00O0oo0 [ ii1ii * 64 + OoOOo00OoO00 ] = O0o00OOOooOoo [ OoOOo00OoO00 ]
   if indexOfcontrolseg + ii1ii + 1 >= cardCount :
    if ( ii1ii == 0 ) :
     return O0o00OOOooOoo
    break
  return ooo00o00O0oo0
  if 32 - 32: IiI11Ii111 + oOO * Ii / OooOoo / Ii
 @ staticmethod
 def cmduploadAllHolidayConfig64ByCloudServer ( sn , currentvalOfcontrolseg , xid ) :
  O0o00OOOooOoo = [ 0x17 , 0xCC , 0x00 , 0x00 , 0xFF , 0xFF , 0xFF , 0xFF , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ,
 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 , 0x00 ]
  O0o00OOOooOoo [ 0 ] = CMDTYPE_37
  WGTools . longToByte ( sn , O0o00OOOooOoo , 4 , 4 )
  WGTools . longToByte ( xid , O0o00OOOooOoo , 40 , 4 )
  O0o00OOOooOoo [ 8 ] = currentvalOfcontrolseg [ 0 ]
  O0o00OOOooOoo [ 5 + 4 ] = WGTools . getBCD ( currentvalOfcontrolseg [ 1 ] . year // 100 )
  O0o00OOOooOoo [ 5 + 5 ] = WGTools . getBCD ( currentvalOfcontrolseg [ 1 ] . year % 100 )
  O0o00OOOooOoo [ 5 + 6 ] = WGTools . getBCD ( currentvalOfcontrolseg [ 1 ] . month )
  O0o00OOOooOoo [ 5 + 7 ] = WGTools . getBCD ( currentvalOfcontrolseg [ 1 ] . day )
  O0o00OOOooOoo [ 5 + 8 ] = WGTools . getBCD ( currentvalOfcontrolseg [ 1 ] . hour )
  O0o00OOOooOoo [ 5 + 9 ] = WGTools . getBCD ( currentvalOfcontrolseg [ 1 ] . minute )
  if 84 - 84: OooOoo . i1I . IiI11Ii111
  O0o00OOOooOoo [ 11 + 4 ] = WGTools . getBCD ( currentvalOfcontrolseg [ 2 ] . year // 100 )
  O0o00OOOooOoo [ 11 + 5 ] = WGTools . getBCD ( currentvalOfcontrolseg [ 2 ] . year % 100 )
  O0o00OOOooOoo [ 11 + 6 ] = WGTools . getBCD ( currentvalOfcontrolseg [ 2 ] . month )
  O0o00OOOooOoo [ 11 + 7 ] = WGTools . getBCD ( currentvalOfcontrolseg [ 2 ] . day )
  O0o00OOOooOoo [ 11 + 8 ] = WGTools . getBCD ( currentvalOfcontrolseg [ 2 ] . hour )
  O0o00OOOooOoo [ 11 + 9 ] = WGTools . getBCD ( currentvalOfcontrolseg [ 2 ] . minute )
  return O0o00OOOooOoo
  if 39 - 39: Ii . Ooo0Ooo . I1Ii1I1
  if 21 - 21: IiI11Ii111 + IiI11Ii111 * oOO % iI1iII1I1I1i / i1I * IiIIii11Ii
 @ staticmethod
 def cmdgetCommFromUARTInfo ( sn , strCommCommand , xid ) :
  if 5 - 5: oOo0O00
  try :
   if type ( strCommCommand ) is str :
    OoO0oOOo = bytearray ( binascii . unhexlify ( strCommCommand . replace ( " " , "" ) ) )
   else :
    OoO0oOOo = bytearray ( binascii . unhexlify ( strCommCommand ) )
  except Exception as iIi1I1I :
   pass
   print ( iIi1I1I )
   return None
   if 16 - 16: i1iiIII111 + Ooo0Ooo % I1I % I1I * Ii % Oo
  O0o00OOOooOoo = [ 0 ] * 64
  if 74 - 74: I11iiIi11i1I * IIiIIiIi11I1 . IiI11Ii111 * oOo0O00 * IiI11Ii111 - i1iiIII111
  if len ( OoO0oOOo ) >= 1024 - 64 - 64 :
   return None
   if 34 - 34: IiI11Ii111 % OooOoo + i1I % I11iiIi11i1I - IIiIIiIi11I1
  if len ( OoO0oOOo ) <= 30 :
   O0o00OOOooOoo [ 8 ] = len ( OoO0oOOo )
   for ii1ii in range ( 0 , len ( OoO0oOOo ) ) :
    O0o00OOOooOoo [ ii1ii + 8 + 2 ] = OoO0oOOo [ ii1ii ]
  else :
   O0o00OOOooOoo = [ 0 ] * 1024
   O0o00OOOooOoo [ 8 ] = ( len ( OoO0oOOo ) & 0xff )
   O0o00OOOooOoo [ 9 ] = ( ( len ( OoO0oOOo ) >> 8 ) & 0xff )
   for ii1ii in range ( 0 , len ( OoO0oOOo ) ) :
    O0o00OOOooOoo [ ii1ii + 8 + 64 ] = OoO0oOOo [ ii1ii ]
  O0o00OOOooOoo [ 0 ] = CMDTYPE_37
  O0o00OOOooOoo [ 1 ] = 0x24
  WGTools . longToByte ( sn , O0o00OOOooOoo , 4 , 4 )
  WGTools . longToByte ( xid , O0o00OOOooOoo , 40 , 4 )
  return O0o00OOOooOoo
  if 64 - 64: i1 % oOo0O00
 @ staticmethod
 def cmdgetComm1024X37 ( sn , cmdarr , xid ) :
  ooo00o00O0oo0 = [ 0 ] * 1024
  if 25 - 25: Oo
  if 4 - 4: Oo * I1I * Ooo0Ooo % Ooo0Ooo
  if 6 - 6: oOO + I1I * Iii1i
  oO = 0
  while oO < len ( cmdarr ) :
   if 82 - 82: oOo0O00 * ooOOO
   I1IIIIIi1i = '17{}0000FFFFFFFF' . format ( cmdarr [ oO ] )
   O0o00OOOooOoo = WGCommand . cmdgetComm64X37 ( sn , I1IIIIIi1i , xid + oO )
   ooo00o00O0oo0 [ oO * 64 : ( oO + 1 ) * 64 ] = O0o00OOOooOoo [ 0 : 64 ]
   oO += 1
  return ooo00o00O0oo0
  if 9 - 9: I11iiIi11i1I + i1iiIII111 % Iii1i
  if 15 - 15: i1iiIII111 + i1I - Iii1i % I1I / i1iiIII111 + IIiIIiIi11I1
  if 61 - 61: OooOoo
class WGSwipeRecord16PrimByte ( WGSwipeRecord ) :
 def __init__ ( self , data , loc , swipeIndex ) :
  self . controllerSN = struct . unpack_from ( "I" , data , 4 ) [ 0 ]
  if 62 - 62: iI1iII1I1I1i * oOO
  if 43 - 43: Ii - oOo0O00 % i1iiIII111 % oOO
  if 69 - 69: I1I
  self . recordIndex = struct . unpack_from ( "I" , data , 8 ) [ 0 ]
  self . recordIndex = self . recordIndex + swipeIndex + 1
  if 74 - 74: IiIIii11Ii + OooOoo . Iii1i + ooo000 + oOO * I1Ii1I1
  ooO0O0oOOoO = data [ loc + 12 ]
  IIi1IiiIi = data [ loc + 13 ]
  if 100 - 100: iI1iII1I1I1i . I11iiIi11i1I
  if 4 - 4: OooOoo % i1iiIII111 / I11iiIi11i1I - oOo0O00
  o00 = 0
  o00 += ( ( ooO0O0oOOoO >> 1 ) & 0x01 ) << 2
  o00 += ( ( ooO0O0oOOoO >> 2 ) & 0x01 ) << 1
  o00 += ( ( IIi1IiiIi >> 7 ) & 0x01 )
  if 17 - 17: Ii * iI1iII1I1I1i
  if 50 - 50: Oo % oOo0O00 . IiI11Ii111 . i1iiIII111 . Ii - Oo
  if 67 - 67: oOo0O00 * i1I . I1I + I1I + oOo0O00 / ooOOO
  if 69 - 69: Oo - OooOoo + I1Ii1I1
  if 36 - 36: Iii1i
  if 80 - 80: Oo % oOO / oOO + ooOOO + OooOoo
  if 91 - 91: i1 % i1i1i1111I / oOo0O00
  if 79 - 79: iI1iII1I1I1i % OooOoo . Iii1i
  oOo = [ 0 ] * 32
  if 12 - 12: I1Ii1I1 - IiI11Ii111 * iI1iII1I1I1i % IiI11Ii111
  if o00 in ( 0 , 1 , 2 , 3 ) :
   oOo [ 4 ] = 1
   if o00 in ( 0 , 2 ) :
    oOo [ 5 ] = 1
  elif o00 == 4 or o00 == 6 :
   oOo [ 4 ] = 2
  elif o00 == 5 :
   oOo [ 4 ] = 3
   if 46 - 46: I1I + oOO * i1i1i1111I
   if 97 - 97: OooOoo % iI1iII1I1I1i . iI1iII1I1I1i . oOo0O00
   if 88 - 88: iI1iII1I1I1i * i1 - OooOoo / ooOOO % ooo000 + I1Ii1I1
   if 90 - 90: i1iiIII111 + IIiIIiIi11I1 - i1i1i1111I . Oo - IIiIIiIi11I1 + iI1iII1I1I1i
   if 22 - 22: IiI11Ii111 + OooOoo % I11iiIi11i1I
   if 14 - 14: Oo * oOO + i1i1i1111I * oOo0O00
   if 69 - 69: i1I - i1 - i1 % oOO
   if 21 - 21: i1i1i1111I - I1I + i1I * Ooo0Ooo
  O0ooooOoo0o0o = struct . unpack_from ( "I" , data , loc ) [ 0 ]
  I11I11111 = struct . unpack_from ( "I" , data , loc + 4 ) [ 0 ]
  self . recordcurrentval = O0ooooOoo0o0o + ( I11I11111 << 32 )
  if self . recordcurrentval >= 0x8000000000000000 :
   self . recordcurrentval = self . recordcurrentval - 0x10000000000000000
   if 56 - 56: oOO + i1 * i1i1i1111I / i1I * IIiIIiIi11I1
  if 170000000 < self . controllerSN < 179999999 :
   I1iIiII = ( IIi1IiiIi >> 2 ) & 0x1f
   I1iIiII = ( ooO0O0oOOoO & 0xE0 ) + I1iIiII
   oOo [ 6 ] = I1iIiII
   oOo [ 7 ] = 1
  elif ooO0O0oOOoO & REC_BIDIRECTION :
   if 9 - 9: IiI11Ii111 . i1iiIII111 - Ii - I1I . OooOoo
   if oOo [ 4 ] == 1 :
    oOo [ 6 ] = ( ( IIi1IiiIi >> 1 ) & 0x01 ) + 1
    oOo [ 7 ] = ( IIi1IiiIi & 0x01 ) + 1
   elif self . recordcurrentval == 0x0A :
    if 75 - 75: OooOoo . OooOoo * oOO - ooo000 + i1I % iI1iII1I1I1i
    oOo [ 6 ] = ( ( IIi1IiiIi >> 1 ) & 0x01 ) + 1
    oOo [ 7 ] = ( IIi1IiiIi & 0x01 ) + 1
   elif ( o00 == 6 ) and ( IIi1IiiIi & 0x4 ) > 0 :
    oOo [ 6 ] = ( IIi1IiiIi & 0x01 ) + 1
    oOo [ 7 ] = 2
   else :
    if 26 - 26: i1iiIII111 * oOo0O00
    oOo [ 6 ] = ( IIi1IiiIi & 0x01 ) + 1
    oOo [ 7 ] = 1
  else :
   oOo [ 6 ] = ( IIi1IiiIi & 0x3 ) + 1
   oOo [ 7 ] = 1
   if 73 - 73: Ooo0Ooo + IiIIii11Ii * i1I . IiI11Ii111 . ooo000 % OooOoo
   if 38 - 38: IiIIii11Ii
   if 71 - 71: Iii1i
   if 91 - 91: Oo + Iii1i + Ooo0Ooo / i1I * ooo000
   if 81 - 81: ooo000 * ooo000 - Ooo0Ooo
   if 70 - 70: I1Ii1I1 * IIiIIiIi11I1
   if 18 - 18: ooo000 % IiIIii11Ii
   if 54 - 54: OooOoo + OooOoo
   if 2 - 2: Iii1i
   if 19 - 19: Ooo0Ooo - i1i1i1111I / Ooo0Ooo / IiI11Ii111 - IiI11Ii111 - I1Ii1I1
   if 59 - 59: oOO - ooo000 - i1 + Ooo0Ooo / IiI11Ii111
   if 1 - 1: i1 - I11iiIi11i1I * Ooo0Ooo + i1I % IiIIii11Ii
   if 5 - 5: i1I
   if 62 - 62: Oo + IIiIIiIi11I1 % i1i1i1111I * I11iiIi11i1I / iI1iII1I1I1i + I11iiIi11i1I
  self . recordType = oOo [ 4 ]
  if 11 - 11: i1i1i1111I % IIiIIiIi11I1 / i1i1i1111I * oOO * i1I
  if 40 - 40: i1iiIII111 . Iii1i % iI1iII1I1I1i - IIiIIiIi11I1 % i1I
  if 94 - 94: IiIIii11Ii - oOo0O00 + I1Ii1I1
  self . recordValid = oOo [ 5 ]
  if 5 - 5: oOo0O00 % i1I * Ii + IIiIIiIi11I1 * I1Ii1I1 % i1I
  if 7 - 7: IiI11Ii111 + oOo0O00 . i1i1i1111I - I11iiIi11i1I / ooOOO . ooOOO
  if 17 - 17: ooOOO + Iii1i + Oo * I1Ii1I1 % i1I
  self . recordDoorNO = oOo [ 6 ]
  if 95 - 95: iI1iII1I1I1i * IiIIii11Ii
  if 23 - 23: i1 * I1Ii1I1 - I11iiIi11i1I
  if 5 - 5: OooOoo . OooOoo % IIiIIiIi11I1
  self . recordInOrOut = oOo [ 7 ]
  if 97 - 97: i1 - iI1iII1I1I1i * I1Ii1I1 * I1I
  if 74 - 74: Ii + ooOOO * Ii . iI1iII1I1I1i / IIiIIiIi11I1 - oOo0O00
  if 61 - 61: i1 % ooo000 - ooOOO - I11iiIi11i1I / Iii1i - oOo0O00
  OO00oo00OO00 = int ( data [ loc + 8 + 0 ] | ( data [ loc + 8 + 1 ] << 8 ) )
  OOoO00 = int ( data [ loc + 8 + 2 ] | ( data [ loc + 8 + 3 ] << 8 ) )
  O0o000o0O00o = int ( ( OOoO00 & 0x1F ) << 1 )
  O0o000o0O00o = int ( O0o000o0O00o + ( ( O0o000o0O00o - ( O0o000o0O00o % 10 ) ) / 10 ) * 6 )
  if 41 - 41: Iii1i . Iii1i . Oo - Oo % iI1iII1I1I1i
  oOOooo0oo00o0 = int ( ( ( OOoO00 >> 5 ) & 0x3F ) )
  oOOooo0oo00o0 = int ( oOOooo0oo00o0 + ( ( oOOooo0oo00o0 - ( oOOooo0oo00o0 % 10 ) ) / 10 ) * 6 )
  if 82 - 82: Oo
  i111ii1i = int ( OOoO00 >> 11 )
  i111ii1i = int ( i111ii1i + ( ( i111ii1i - ( i111ii1i % 10 ) ) / 10 ) * 6 )
  if 33 - 33: i1i1i1111I - iI1iII1I1I1i * ooOOO
  OooOoO = int ( OO00oo00OO00 & 0x1F )
  OooOoO = int ( OooOoO + ( ( OooOoO - ( OooOoO % 10 ) ) / 10 ) * 6 )
  if 50 - 50: ooOOO . I1Ii1I1 + iI1iII1I1I1i
  I1Ii1 = int ( ( OO00oo00OO00 >> 5 ) & 0x0F )
  I1Ii1 = int ( I1Ii1 + ( ( I1Ii1 - ( I1Ii1 % 10 ) ) / 10 ) * 6 )
  if 63 - 63: OooOoo
  o0oO0Ooooo0 = int ( ( OO00oo00OO00 >> 9 ) )
  o0oO0Ooooo0 = int ( o0oO0Ooooo0 + ( ( o0oO0Ooooo0 - ( o0oO0Ooooo0 % 10 ) ) / 10 ) * 6 )
  if ( ooO0O0oOOoO ) & REC_SECOND :
   O0o000o0O00o = O0o000o0O00o | 1
  oOo [ 12 ] = 0x20
  oOo [ 13 ] = o0oO0Ooooo0
  oOo [ 14 ] = I1Ii1
  oOo [ 15 ] = OooOoO
  oOo [ 16 ] = i111ii1i
  oOo [ 17 ] = oOOooo0oo00o0
  oOo [ 18 ] = O0o000o0O00o
  oOo [ 19 ] = getReason ( IIi1IiiIi , ooO0O0oOOoO , self . recordcurrentval )
  if oOo [ 19 ] in ( 20 , 25 , 44 ) :
   oOo [ 5 ] = 1
  elif ( oOo [ 19 ] == 29 ) or ( oOo [ 19 ] == 28 ) :
   oOo [ 6 ] = 1
   if 94 - 94: Iii1i - OooOoo - Iii1i
   if 5 - 5: ooOOO - i1iiIII111 / i1I - I11iiIi11i1I . IIiIIiIi11I1 * IIiIIiIi11I1
   if 56 - 56: i1i1i1111I * i1 % ooo000 . IIiIIiIi11I1
   if 16 - 16: IiIIii11Ii % oOo0O00 + Ii - i1i1i1111I * IiIIii11Ii
   if 69 - 69: iI1iII1I1I1i . I1I + I1Ii1I1
   if 71 - 71: ooo000
   if 85 - 85: ooo000 + Oo
   if 81 - 81: IIiIIiIi11I1 + iI1iII1I1I1i . I1I * Ii / Iii1i / i1I
   if 31 - 31: i1i1i1111I - oOo0O00 % oOO - iI1iII1I1I1i
   if 3 - 3: i1iiIII111
   if 8 - 8: Ii * Oo - I1I
  I11i = "{0:0>2X}{1:0>2X}-{2:0>2X}-{3:0>2X} {4:0>2X}:{5:0>2X}:{6:0>2X}" . format ( oOo [ 0 - 8 + 20 ] ,
 oOo [ 0 - 8 + 21 ] ,
 oOo [ 0 - 8 + 22 ] ,
 oOo [ 0 - 8 + 23 ] ,
 oOo [ 0 - 8 + 24 ] ,
 oOo [ 0 - 8 + 25 ] ,
 oOo [ 0 - 8 + 26 ] )
  if 84 - 84: iI1iII1I1I1i % oOO * i1I / i1i1i1111I / OooOoo . IIiIIiIi11I1
  try :
   self . recordTime = datetime . datetime . strptime ( I11i , "%Y-%m-%d %H:%M:%S" )
  except Exception as iIi1I1I :
   pass
   self . recordTime = datetime . datetime . strptime ( "2000-01-19 19:19:19" ,
 "%Y-%m-%d %H:%M:%S" )
   if 84 - 84: IIiIIiIi11I1
   if 80 - 80: i1
   if 90 - 90: Iii1i / Ii / Oo + IiI11Ii111 - i1I / i1i1i1111I
   if 14 - 14: IIiIIiIi11I1
  self . reason = oOo [ 0 - 8 + 27 ]
  self . option = [ 0 , 0 , 0 , 0 ]
  if 77 - 77: i1i1i1111I / Ooo0Ooo / ooo000 + Oo + i1I
  if 70 - 70: I1I + Ii
EVENTYPE_BUTTON_OPENDOOR = 1
EVENTYPE_BUTTON_SWITCH_OPEN = 2
EVENTYPE_BUTTON_SWITCH_CLOSE = 3
EVENTYPE_REMOTEOPEN_OPENDOOR = 3
EVENTYPE_REMOTEOPEN_SWITCH_OPEN = 4
EVENTYPE_REMOTEOPEN_SWITCH_CLOSE = 5
EVENTYPE_CARDREAD_OPENDOOR = ( 0 << 4 )
EVENTYPE_CARDREAD_SWITCH_OPEN = ( 1 << 4 )
EVENTYPE_CARDREAD_SWITCH_CLOSE = ( 2 << 4 )
CARDTYPE_WIEGAND26 = 0
CARDTYPE_WIEGAND4BYTE = ( 1 << 0 )
REC_CARD = 0
REC_CARD_BITLOC = 1
REC_EVENT = ( 1 << 1 )
REC_EVENT_REMOTEOPENDOOR = ( 1 << 2 )
REC_SECOND = ( 1 << 3 )
REC_BIDIRECTION = ( 1 << 4 )
CARDRECORD_10BYTE = ( 1 << 2 )
EVENTYPE_SUPERPASSWORD_OPENDOOR = 0x0A
EVENTYPE_SUPERPASSWORD_SWITCH_OPEN = 0x0B
EVENTYPE_SUPERPASSWORD_SWITCH_CLOSE = 0x0C
if 76 - 76: i1i1i1111I + Oo
EVENTYPE_XPPASSWORD_OPENDOOR = 0x51
EVENTYPE_XPPASSWORD_SWITCH_OPEN = 0x52
EVENTYPE_XPPASSWORD_SWITCH_CLOSE = 0x53
if 36 - 36: I1Ii1I1 - IiIIii11Ii
EVENTYPE_DOOR_OPENTOOLONG = 0x54
EVENTYPE_DOOR_INVALIDOPEN = 0x55
EVENTYPE_CONTROLLER_FIRE = 0x56
EVENTYPE_CONTROLLER_FORCELOCK = 0x57
EVENTYPE_ALARM_SETBYCARD = 0x58
EVENTYPE_ALARM_24HOUR = 0x59
EVENTYPE_ALARM_HELP = 0x5A
SYSCTL_RESC_POR = 0x00000002
STATUS_FAIL = ( 1 << 7 )
if 71 - 71: i1 - i1I
if 6 - 6: IiI11Ii111 . ooo000
def getReason ( pmjrecstatus , pmjrecoption , pmjreclngCardId ) :
 iiiiii111 = 0
 OO0ooo0O0OOoo = pmjrecstatus
 if 79 - 79: IiI11Ii111 . IIiIIiIi11I1 / i1i1i1111I % oOo0O00 * Ooo0Ooo + Iii1i
 if pmjrecoption & ( 1 << REC_CARD_BITLOC ) :
  if 72 - 72: Oo / I11iiIi11i1I
  if pmjrecoption & REC_EVENT_REMOTEOPENDOOR :
   if 13 - 13: oOO + i1 % I1I - Ii + I1I
   iiiiii111 = 44
  else :
   while True :
    if pmjreclngCardId == 0x00 :
     if 15 - 15: IIiIIiIi11I1 * IIiIIiIi11I1
     iiiiii111 = 28
     if 23 - 23: Ii * Ii
     if OO0ooo0O0OOoo == 0 :
      pass
     elif ( OO0ooo0O0OOoo & ( 0x80 | SYSCTL_RESC_POR ) ) == ( 0x80 | SYSCTL_RESC_POR ) :
      pass
     else :
      iiiiii111 = 29
     break
    if pmjreclngCardId == 0x01 :
     if 83 - 83: I1I + ooOOO - i1iiIII111
     iiiiii111 = 20
     break
     if 79 - 79: Oo . Ii * I1Ii1I1 % I1Ii1I1
    if pmjreclngCardId == 0x08 :
     if 4 - 4: Oo % i1 . iI1iII1I1I1i * i1I
     iiiiii111 = 23
     break
    if pmjreclngCardId == 0x09 :
     if 75 - 75: I1I - i1iiIII111 * i1
     iiiiii111 = 24
     break
    if pmjreclngCardId == 0x0A :
     if pmjrecoption & REC_BIDIRECTION :
      pass
     else :
      pass
      if 100 - 100: i1iiIII111
      if 30 - 30: i1
      if 95 - 95: ooo000 / i1i1i1111I / i1I - IIiIIiIi11I1
     iiiiii111 = 25
     break
     if 7 - 7: I1I / iI1iII1I1I1i % ooo000 / IiIIii11Ii
     if 18 - 18: I1I * IiIIii11Ii * I1I + i1iiIII111
     if 17 - 17: i1I
     if 8 - 8: Oo / iI1iII1I1I1i - Ooo0Ooo
     if 22 - 22: oOo0O00 / I1Ii1I1 % IiI11Ii111
     if 22 - 22: i1 % Ooo0Ooo . IIiIIiIi11I1 % i1I / IIiIIiIi11I1
     if 60 - 60: Ooo0Ooo . i1 * i1
     if 42 - 42: i1 % OooOoo % Iii1i % Ooo0Ooo
     if 6 - 6: IIiIIiIi11I1
     if 94 - 94: Ooo0Ooo . ooo000 % Oo - IIiIIiIi11I1 - i1
     if 11 - 11: Ooo0Ooo . OooOoo / oOo0O00 + i1i1i1111I / Iii1i
     if 62 - 62: I1Ii1I1 + iI1iII1I1I1i * i1I % iI1iII1I1I1i . OooOoo - ooo000
     if 24 - 24: iI1iII1I1I1i * Iii1i * i1i1i1111I
    if pmjreclngCardId == 0x04 :
     if ( OO0ooo0O0OOoo >= 0x80 ) and ( OO0ooo0O0OOoo <= 0x83 ) :
      iiiiii111 = 30
     break
    if pmjreclngCardId == 0x05 :
     if ( OO0ooo0O0OOoo >= 0x80 ) and ( OO0ooo0O0OOoo <= 0x83 ) :
      iiiiii111 = 31
     break
    if pmjreclngCardId == 0x06 :
     if ( OO0ooo0O0OOoo >= 0x80 ) and ( OO0ooo0O0OOoo <= 0x83 ) :
      iiiiii111 = 32
     break
    if pmjreclngCardId == 0x07 :
     if ( OO0ooo0O0OOoo >= 0x80 ) and ( OO0ooo0O0OOoo <= 0x83 ) :
      iiiiii111 = 33
     break
    if pmjreclngCardId == 0x51 :
     if ( OO0ooo0O0OOoo >= 0x80 ) and ( OO0ooo0O0OOoo <= 0x83 ) :
      iiiiii111 = 34
     break
    if pmjreclngCardId == 0x52 :
     if ( OO0ooo0O0OOoo >= 0x80 ) and ( OO0ooo0O0OOoo <= 0x83 ) :
      iiiiii111 = 35
     break
    if pmjreclngCardId == 0x53 :
     if ( OO0ooo0O0OOoo >= 0x80 ) and ( OO0ooo0O0OOoo <= 0x83 ) :
      iiiiii111 = 36
     break
    if pmjreclngCardId == 0x54 :
     if ( OO0ooo0O0OOoo >= 0x80 ) and ( OO0ooo0O0OOoo <= 0x83 ) :
      iiiiii111 = 37
     break
    if pmjreclngCardId == 0x55 :
     if ( OO0ooo0O0OOoo >= 0x80 ) and ( OO0ooo0O0OOoo <= 0x83 ) :
      iiiiii111 = 38
     break
    if pmjreclngCardId == 0x56 :
     if OO0ooo0O0OOoo == 0x80 :
      iiiiii111 = 39
     break
    if pmjreclngCardId == 0x57 :
     if OO0ooo0O0OOoo == 0x80 :
      iiiiii111 = 40
     break
    if pmjreclngCardId == 0x58 :
     if OO0ooo0O0OOoo == 0x80 :
      iiiiii111 = 41
     break
    if pmjreclngCardId == 0x59 :
     if OO0ooo0O0OOoo == 0x80 :
      iiiiii111 = 42
     break
    if pmjreclngCardId == 0x5A :
     if OO0ooo0O0OOoo == 0x80 :
      iiiiii111 = 43
     break
     if 50 - 50: I11iiIi11i1I + oOo0O00 . ooOOO - IiI11Ii111 * i1I % I1I
     if 88 - 88: IiI11Ii111
     if 43 - 43: I11iiIi11i1I . IiIIii11Ii * Oo . IiIIii11Ii - IiI11Ii111 - Ii
    iiiiii111 = 255
    break
 else :
  if ( pmjrecstatus & STATUS_FAIL ) == 0 :
   if 47 - 47: oOO / i1i1i1111I * oOO
   if 0 < OO0ooo0O0OOoo <= 3 :
    iiiiii111 = 0
   if OO0ooo0O0OOoo in ( 0 , 1 , 2 , 3 ) :
    iiiiii111 = 1
    if 91 - 91: i1iiIII111 / i1
   if OO0ooo0O0OOoo in ( 0x10 , 0x11 , 0x12 , 0x13 ) :
    iiiiii111 = 2
    if 70 - 70: IIiIIiIi11I1
   if OO0ooo0O0OOoo in ( 0x20 , 0x21 , 0x22 , 0x23 ) :
    iiiiii111 = 3
  else :
   while ( True ) :
    if pmjrecstatus in ( 0x84 , 0x85 , 0x86 , 0x87 ) :
     iiiiii111 = 5
     break
    if pmjrecstatus in ( 0x90 , 0x91 , 0x92 , 0x93 ) :
     iiiiii111 = 6
     break
    if pmjrecstatus in ( 0xA0 , 0xA1 , 0xA2 , 0xA3 ) :
     iiiiii111 = 7
     break
    if pmjrecstatus in ( 0xC4 , 0xC5 , 0xC6 , 0xC7 ) :
     iiiiii111 = 8
     break
    if pmjrecstatus in ( 0xC8 , 0xC9 , 0xCA , 0xCB ) :
     iiiiii111 = 9
     break
    if pmjrecstatus in ( 0xCC , 0xCD , 0xCE , 0xCF ) :
     iiiiii111 = 10
     break
    if pmjrecstatus in ( 0xD0 , 0xD1 , 0xD2 , 0xD3 ) :
     iiiiii111 = 11
     break
    if pmjrecstatus in ( 0xD4 , 0xD5 , 0xD6 , 0xD7 ) :
     iiiiii111 = 12
     break
    if pmjrecstatus in ( 0xD8 , 0xD9 , 0xDA , 0xDB ) :
     iiiiii111 = 13
     break
    if pmjrecstatus in ( 0xDC , 0xDD , 0xDE , 0xDF ) :
     iiiiii111 = 14
     break
    if pmjrecstatus in ( 0xE0 , 0xE1 , 0xE2 , 0xE3 ) :
     iiiiii111 = 15
     break
    if pmjrecstatus in ( 0xE4 , 0xE5 , 0xE6 , 0xE7 ) :
     iiiiii111 = 16
     break
    if pmjrecstatus in ( 0xE8 , 0xE9 , 0xEA , 0xEB ) :
     iiiiii111 = 17
     break
    if True :
     iiiiii111 = 18
     break
 return iiiiii111
# dd678faae9ac167bc83abf78e5cb2f3f0688d3a3
