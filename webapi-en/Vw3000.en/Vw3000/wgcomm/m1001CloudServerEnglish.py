#为了演示，我们把下面的脚本新建到main.py脚本文件中，并且从mylib中引入测试函数。
#在问题返回时 出现版本信息 其他正常指令不回复[减少问题的处理  -- 因为不涉及与控制器的通信]
#softwareVersion = "2.31" #2021-03-14 23:26:18 软件版本 
#softwareVersion = "2.32 (2021-04-21)" #2021-04-21 11:08:01 修改HTML架构 #2021-03-14 23:26:18 软件版本 
#2021-04-24 18:08:58 dataserverIP = ""   #服务器IP
#dataserverPort = 61005           #服务器端口
# 2023-11-20 18:08:08 import operator
# from m1006debugmem import * #2023-03-03 19:06:39
import sys
from . m1001CloudServerUDP import *
from . m1001CloudServerTCP import *
from . m1002CloudServerWEBAPI import *
from . m1004websocketServer import WGWSServerProtocol
from . mMonitorInfo import wgcontrollerDoorStatus , mMonitorInfo , wgConRPCLongTime
from autobahn . twisted . websocket import WebSocketServerFactory , WebSocketServerProtocol
import paho . mqtt . publish as publish
import paho . mqtt . client as mqtt
from . wgAppConfig import wgAppConfig
from . m1005rsa import *

def getConfigString ( paramval , paramName ) :
 OO0o000o = configparser . ConfigParser ( allow_no_value = True )
 OO0o000o . read ( "wgconfig.ini" , encoding = "utf-8-sig" )
 if ( OO0o000o . has_option ( 'wgconf' , paramName ) ) :
  paramval = OO0o000o [ 'wgconf' ] [ paramName ]
 return paramval
 if 8 - 8: i1iiIII111 * i1 . I1I / oOO
def getConfigInt ( paramval , paramName ) :
 OO0o000o = configparser . ConfigParser ( allow_no_value = True )
 OO0o000o . read ( "wgconfig.ini" , encoding = "utf-8-sig" )
 if ( OO0o000o . has_option ( 'wgconf' , paramName ) ) :
  paramval = int ( OO0o000o [ 'wgconf' ] [ paramName ] )
 return paramval
 
if 1 > 0 :
 mMonitorInfo . printCHS ( "1001CloudServer V{0:s}" . format ( wgGlobal . softwareVersion ) )
 
 try :
 
  if sys . platform == 'win32' :
   if sys . maxsize > 2 ** 32 :
    mMonitorInfo . printCHS ( "Software: {0:s}" . format ( "win64" ) )
   else :
    mMonitorInfo . printCHS ( "Software: {0:s}" . format ( "win32" ) )
  else :
   mMonitorInfo . printCHS ( "OS: {0:s}" . format ( sys . platform ) )
  mMonitorInfo . printCHS ( "Starting..." )
 except Exception as e :
  try :
   pass
   print ( e )
   print ( "the System don't support Chinese print...?" )
  finally :
   pass
  wgGlobal . printSupportChinese = False
 wgGlobal . testModeDebugPrint = 0
 
 cp = configparser . ConfigParser ( allow_no_value = True )
 cp . read ( "wgconfig.ini" , encoding = "utf-8-sig" )
 if cp . has_section ( 'wgconf' ) :
  config = cp . items ( "wgconf" )
  if cp . has_option ( 'wgconf' , 'cloudserverIP' ) :
   wgGlobal . dataserverIP = cp [ 'wgconf' ] [ 'cloudserverIP' ]
  if cp . has_option ( 'wgconf' , 'cloudserverPort' ) :
   wgGlobal . dataserverPort = int ( cp [ 'wgconf' ] [ 'cloudserverPort' ] )
   
  if cp . has_option ( 'wgconf' , 'testModeAllowAutoRemoteOpenDoor' ) :
   WGControllerCenter . setTestMode ( int ( cp [ 'wgconf' ] [ 'testModeAllowAutoRemoteOpenDoor' ] ) )
   if int ( cp [ 'wgconf' ] [ 'testModeAllowAutoRemoteOpenDoor' ] ) > 0 :
    mMonitorInfo . printCHS ( "testModeAllowAutoRemoteOpenDoor:  Swipe OpenDoor...\r\n[wgconfig.ini: testModeAllowAutoRemoteOpenDoor =0 disable]" )
    mMonitorInfo . wglog ( "testModeAllowAutoRemoteOpenDoor:  Swipe OpenDoor...\r\n[wgconfig.ini: testModeAllowAutoRemoteOpenDoor =0 disable]" )
  if cp . has_option ( 'wgconf' , 'testModeDebugPrint' ) :
   WGControllerCenter . setModeDebugPrint ( int ( cp [ 'wgconf' ] [ 'testModeDebugPrint' ] ) )
  if cp . has_option ( 'wgconf' , 'commPID' ) :
   WGControllerCenter . setCommPID ( ( cp [ 'wgconf' ] [ 'commPID' ] ) )
  WGControllerCenter . commTimeControl = getConfigInt ( WGControllerCenter . commTimeControl , "commTimeControl" )
  mMonitorInfo . websocketHeartCycle = getConfigInt ( mMonitorInfo . websocketHeartCycle , "websocketHeartCycle" )
  mMonitorInfo . backupLogfile = getConfigInt ( mMonitorInfo . backupLogfile , "backupLogfile" )
  if cp . has_option ( 'wgconf' , 'commSM4' ) :
   strinfo = cp [ 'wgconf' ] [ 'commSM4' ]
   WGControllerCenter . setCommSM4 ( strinfo )
   mMonitorInfo . printCHS ( "commSM4...\r\n[ wgconfig.ini  commSM4 =0 disable]" )
   mMonitorInfo . wglog ( "commSM4...\r\n[ wgconfig.ini  commSM4 =0 disable]" )
  if cp . has_option ( 'wgconf' , 'allowpcip' ) :
   wgGlobal . allowpcip = ( cp [ 'wgconf' ] [ 'allowpcip' ] )
  if cp . has_option ( 'wgconf' , 'whitelist' ) :
   wgGlobal . whitelist = ( cp [ 'wgconf' ] [ 'whitelist' ] ) . split ( ',' )
   mMonitorInfo . printCHS ( "IP whitelist Enabled..." )
   mMonitorInfo . wglog ( "IP whitelist Enabled..." )
  if cp . has_option ( 'wgconf' , 'controllersWhiteList' ) :
   try :
    val = ( cp [ 'wgconf' ] [ 'controllersWhiteList' ] ) . split ( ',' )
    wgGlobal . controllersWhiteList = [ ]
    for itm in val :
     wgGlobal . controllersWhiteList . append ( int ( itm ) )
    mMonitorInfo . printCHS ( "Controllers whitelist Enabled..." )
    mMonitorInfo . wglog ( "Controllers whitelist Enabled..." )
   except Exception as ex :
    wgGlobal . controllersWhiteList = None
    pass
  if cp . has_option ( 'wgconf' , 'supportNXP4G' ) :
   try :
    wgGlobal . supportNXP4G = int ( cp [ 'wgconf' ] [ 'supportNXP4G' ] )
    if wgGlobal . supportNXP4G :
     mMonitorInfo . printCHS ( "NXP 4G Enabled..." )
     mMonitorInfo . wglog ( "NXP 4G Enabled..." )
   except Exception as ex :
    pass
    if 12 - 12: i1i1i1111I
 if len ( wgGlobal . dataserverIP ) < 1 :
  mMonitorInfo . printCHS ( "??? wgconfig.ini..." )
  mMonitorInfo . wglog ( "??? wgconfig.ini ..." )
  if wgGlobal . printSupportChinese :
   input ( "press Enter exit 111..." )
  else :
   input ( "press Enter exit 111" )
  sys . exit ( 0 )
  
 mMonitorInfo . printCHS (
 "2021-02-04  start 1001CloudServer IP: [{0:s}:{1:d}  udp]" . format ( wgGlobal . dataserverIP ,
 wgGlobal . dataserverPort ) )
 mMonitorInfo . wglog (
 "1001CloudServer V{2:s} 2021-02-04 start 1001CloudServerEnglish IP: [{0:s}:{1:d}  udp]" . format (
 wgGlobal . dataserverIP , wgGlobal . dataserverPort , wgGlobal . softwareVersion ) )
 
 portSocket = socket . socket ( socket . AF_INET , socket . SOCK_DGRAM )
 
 portSocket . setblocking ( False )
 try :
  portSocket . bind ( ( wgGlobal . dataserverIP , wgGlobal . dataserverPort ) )
 except Exception as e :
  pass
  mMonitorInfo . printCHS ( "{0}: {1} {2} {3}\r\n" . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) , wgGlobal . dataserverIP , wgGlobal . dataserverPort , e ) )
  mMonitorInfo . printCHS ( "Check if already started 1001CloudServer..." )
  mMonitorInfo . wglog ( "{0}: {1} {2} {3}\r\n" . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) , wgGlobal . dataserverIP , wgGlobal . dataserverPort , e ) )
  mMonitorInfo . wglog ( "check communication port not occupied..." )
 
  input ( "press Enter exit (IP Port Already in use.  occupied udpport)..." )
  sys . exit ( 0 )
  
 wgControllerCenter = WGControllerCenter ( )
 port = reactor . adoptDatagramPort (
 portSocket . fileno ( ) , socket . AF_INET , wgControllerCenter )
 
 portSocket . close ( )
 mMonitorInfo . wgControllerCenter = wgControllerCenter
 
 portSocketUDPWS = socket . socket ( socket . AF_INET , socket . SOCK_DGRAM )
 portSocketUDPWS . setblocking ( False )
 try :
  portSocketUDPWS . bind ( ( wgGlobal . dataserverIP , wgGlobal . dataserverPort + 2 ) )
  wgControllerCenterUDPWS = WGControllerCenterUDPWS ( )
  port = reactor . adoptDatagramPort (
 portSocketUDPWS . fileno ( ) , socket . AF_INET , wgControllerCenterUDPWS )
  
  portSocketUDPWS . close ( )
  mMonitorInfo . wsudp = wgControllerCenterUDPWS
  mMonitorInfo . bSendBywsudp = 0
 except Exception as e :
  pass
  mMonitorInfo . printCHS ( "{0}: {1} {2} {3}\r\n" . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) , wgGlobal . dataserverIP , wgGlobal . dataserverPort + 2 , e ) )
  
  mMonitorInfo . printCHS ( "Check if already started 1001CloudServer..." )
  mMonitorInfo . wglog ( "{0}: {1} {2} {3}\r\n" . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) , wgGlobal . dataserverIP , wgGlobal . dataserverPort + 2 , e ) )
  mMonitorInfo . wglog ( "Check if already started 1001CloudServer--2..." )
  
  input ( "press Enter exit (IP Port Already in use.  occupied udpport)..." )
  sys . exit ( 0 )
 tcpport = getConfigInt ( wgGlobal . dataserverPort , "tcpport" )
 try :
  if tcpport > 0 :
   
   endpoints . serverFromString ( reactor , "tcp:{0}:interface={1}" . format ( tcpport , wgGlobal . dataserverIP ) ) . listen ( WGControllerCenterTCP ( ) )
   
   mMonitorInfo . printCHS ( "2021-09-19  start 1001CloudServer IP: [{0:s}:{1:d}  tcp]" . format ( wgGlobal . dataserverIP , tcpport ) )
   mMonitorInfo . wglog ( "2021-09-19  start 1001CloudServer IP: [{0:s}:{1:d}  tcp]" . format ( wgGlobal . dataserverIP , tcpport ) )
   
 except Exception as e :
  pass
 
  mMonitorInfo . printCHS ( "{0}: {1} {2} {3}\r\n" . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) , wgGlobal . dataserverIP , tcpport , e ) )
 
  mMonitorInfo . printCHS ( "Check if already started 1001CloudServer..." )
  mMonitorInfo . wglog ( "{0}: {1} {2} {3}\r\n" . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) , wgGlobal . dataserverIP , tcpport , e ) )
  mMonitorInfo . wglog ( "Check if already started 1001CloudServer--2..." )
  
  input ( "press Enter exit (IP Port Already in use.  occupied tcpport)..." )
  sys . exit ( 0 )
  
 wgGlobal . webServerPort = getConfigInt ( wgGlobal . webServerPort , "webServerPort" )
 if wgGlobal . webServerPort > 0 :
  root = wgDoorControllerWEBApi ( )
  factory = Site ( root )
  try :
   if ( httpsCert == "" ) or ( httpsKey == "" ) :
    mMonitorInfo . printCHS ( "2021-02-22 support json-rpc HTTP: [{0:s}:{1:d}]" . format ( wgGlobal . dataserverIP , wgGlobal . webServerPort ) )
    mMonitorInfo . wglog ( "2021-02-22 support json-rpc HTTP: [{0:s}:{1:d}]" . format ( wgGlobal . dataserverIP , wgGlobal . webServerPort ) )
    endpoint = endpoints . TCP4ServerEndpoint ( reactor , wgGlobal . webServerPort , interface = wgGlobal . dataserverIP )
    endpoint . listen ( factory )
   else :
    mMonitorInfo . printCHS ( "2023-11-20 18:09:04 don't support HTTPS: [{0:s}:{1:d}]" . format ( wgGlobal . dataserverIP , wgGlobal . webServerPort ) )
    mMonitorInfo . wglog ( "2023-11-20 18:09:04 don't support  HTTPS: [{0:s}:{1:d}]" . format ( wgGlobal . dataserverIP , wgGlobal . webServerPort ) )
    
    input ( "press Enter exit (don't support HTTPS Server)..." )
    sys . exit ( 0 )
    
  except Exception as e :
   pass
   mMonitorInfo . printCHS ( "{0}: {1} {2} {3}\r\n" . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) , wgGlobal . dataserverIP , wgGlobal . webServerPort , e ) )
   mMonitorInfo . printCHS ( "Check if already started 1001CloudServer..." )
   mMonitorInfo . wglog (
 "{0}: {1} {2} {3}\r\n" . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) , wgGlobal . dataserverIP , tcpport ,
 e ) )
   mMonitorInfo . wglog ( "Check if already started 1001CloudServer--2..." )
   input ( "press Enter exit (IP Port Already in use.  occupied tcpport)..." )
   sys . exit ( 0 )
   
 wsport = 61081
 wsport = getConfigInt ( wsport , "wsport" )
 if wsport > 1 :
  try :
   factory = WebSocketServerFactory ( "ws://{0:s}:{1:d}" . format ( wgGlobal . dataserverIP , wsport ) )
   factory . protocol = WGWSServerProtocol
   factory . doStart ( )
   reactor . listenTCP ( wsport , factory )
   mMonitorInfo . printCHS ( "2022-06-11 websocket: {0}" . format ( "ws://{0:s}:{1:d}" . format ( wgGlobal . dataserverIP , wsport ) ) )
  except Exception as e :
   pass
   
   mMonitorInfo . printCHS ( "{0}: {1} {2} {3}\r\n" . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) , wgGlobal . dataserverIP , wsport , e ) )
   mMonitorInfo . printCHS ( "Check if already started 1001CloudServer..." )
   mMonitorInfo . wglog (
 "{0}: {1} {2} {3}\r\n" . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) , wgGlobal . dataserverIP , tcpport ,
 e ) )
   mMonitorInfo . wglog ( "Check if already started 1001CloudServer--2..." )
   input ( "press Enter exit (IP Port Already in use.  occupied tcpport)..." )
   sys . exit ( 0 )
   
 wgGlobal . mqttHostName = getConfigString ( wgGlobal . mqttHostName , "mqttHostName" )
 wgGlobal . mqttHostPort = getConfigInt ( wgGlobal . mqttHostPort , "mqttHostPort" )
 if len ( wgGlobal . mqttHostName ) > 1 :
  try :
   mqttUserName = getConfigString ( "" , "mqttUserName" )
   mqttPassword = getConfigString ( "" , "mqttPassword" )
   if len ( mqttUserName ) > 0 :
    client = mqtt . Client ( )
    if len ( mqttPassword ) > 0 :
     client . username_pw_set ( mqttUserName , mqttPassword )
    else :
     client . username_pw_set ( mqttUserName )
   else :
    client_id = time . strftime ( '1001CloudServer%Y%m%d%H%M%S' , time . localtime ( time . time ( ) ) )
    client = mqtt . Client ( client_id )
   
   client . on_connect = mMonitorInfo . mqtt_on_connect
   client . on_message = mMonitorInfo . mqtt_on_message
   client . on_disconnect = mMonitorInfo . mqtt_on_disconnect
   
   mMonitorInfo . wgConRPC4MQTT = wgConRPCLongTime ( )
   reactor . listenUDP ( 0 , mMonitorInfo . wgConRPC4MQTT )
   client . connect ( wgGlobal . mqttHostName , wgGlobal . mqttHostPort , 5 )
   client . loop_start ( )
   client . subscribe ( 'OpenDoorCommand' , qos = 0 )
   client . subscribe ( 'kaimenzhiling' , qos = 0 )
   mMonitorInfo . mqttclient = client
   mMonitorInfo . bSendByMQTT = True
   
   if 1 > 0 :
    mMonitorInfo . printCHS ( "2021-10-13 mqtt server: [{0:s}:{1:d}] (title: DoorStatus, Swipe, QRCode, HeartBeat, Warn, RemoteOpenRecord, OtherRecord)[DoorStatus: 1=Open,0=Closed]" . format ( wgGlobal . mqttHostName , wgGlobal . mqttHostPort ) )
    mMonitorInfo . printCHS ( "2021-10-22          add title: OpenDoorCommand, msg: 4510000002,1 (description: controllerSN,DoorNO  --check if success by RemoteOpenRecord)" )
    mMonitorInfo . wglog ( "2021-10-13 mqtt server: [{0:s}:{1:d}] (Title: DoorStatus, Swipe, QRCode, HeartBeat, Warn, RemoteOpenRecord, OtherRecord)[DoorStatus: 1=Open,0=Closed]" . format ( wgGlobal . mqttHostName , wgGlobal . mqttHostPort ) )
    mMonitorInfo . wglog ( "2021-10-22          add title: OpenDoorCommand, msg: 4510000002,1 (description: controllerSN,DoorNO  --check if success by RemoteOpenRecord)" )
  except Exception as e :
   pass
  
   if not ( wgGlobal . mqttHostName == "127.0.0.1" ) :
    mMonitorInfo . printCHS ( "           mqtt not connected: [{0:s}:{1:d}..." . format ( wgGlobal . mqttHostName , wgGlobal . mqttHostPort ) )
    mMonitorInfo . wglog ( "           mqtt not connected: [{0:s}:{1:d}..." . format ( wgGlobal . mqttHostName , wgGlobal . mqttHostPort ) )
   pass
 wgAppConfig . timeStampEnable = getConfigInt ( wgAppConfig . timeStampEnable , "timeStampEnable" )
 try :
  mMonitorInfo . loadhttpconifg ( "" )
 except Exception as e :
  pass
 finally :
  pass
 try :
  mMonitorInfo . wgConRPCCommonWebapi = wgConRPCCommon ( )
  reactor . listenUDP ( 0 , mMonitorInfo . wgConRPCCommonWebapi )
 except Exception as e :
  pass
  mMonitorInfo . printCHS ( " wgConRPCCommonWebapi Create Failed" )
 finally :
  pass
 try :
  f = open ( 'favicon.ico' , 'rb' )
  info = f . read ( )
  if len ( info ) > 0 :
   wgAppConfig . htmlIconExisted = True
 except Exception as e2 :
  pass
  pass

 if getConfigInt ( 0 , "printAll" ) > 0 or '调试' in wgGlobal . softwareVersion :
  wgGlobal . testModeDebugPrint = 1
  wgGlobal . allowprint = True
 try :
  f = open ( './vistors.json' , 'rb' )
  info = f . read ( )
  if len ( info ) > 0 :
   if wgGlobal . visitorDB is None :
    wgGlobal . visitorDB = TinyDB ( 'vistors.json' )
   if not wgGlobal . visitorDBIsEnabled :
    wgGlobal . visitorDBIsEnabled = True
   if 1 > 0 :
    mMonitorInfo . printCHS ( "2023-02-23 Visitor Enabled" )
   wgGlobal . visitorDBConfigOnlyOnce = 0
   db = wgGlobal . visitorDB
   vistor = Query ( )
   foundvistor = db . search ( vistor [ "Description" ] == "VisitorConfiguration" )
   if foundvistor :
    if 'SwipeValidOnlyOnce' in foundvistor [ 0 ] :
     wgGlobal . visitorDBConfigOnlyOnce = foundvistor [ 0 ] [ "SwipeValidOnlyOnce" ]
 except Exception as e2 :
  pass
  pass
 mMonitorInfo . memAllocMaxMB = getConfigInt ( mMonitorInfo . memAllocMaxMB ,
 "memAllocMaxMB" )
 mMonitorInfo . mqtt_timesMaxInOneSecond = getConfigInt ( mMonitorInfo . mqtt_timesMaxInOneSecond ,
 "mqtt_timesMaxInOneSecond" )
 mMonitorInfo . mqtt_englishTopic = getConfigInt ( mMonitorInfo . mqtt_englishTopic ,
 "mqtt_englishTopic" )
 mMonitorInfo . mqtt_cycle_seconds = getConfigInt ( mMonitorInfo . mqtt_cycle_seconds ,
 "mqtt_cycle_seconds" )
#  try :         # this condition for check software which get data from server
#   rsa1 = WGRsa ( )
#   deferToThread ( DealRSAData )
#  except Exception as e :
#   pass
#   mMonitorInfo . printCHS ( " mWGRsa Create Failed" )
#   mMonitorInfo . printCHS ( e )
#  finally :
#   pass
 mMonitorInfo . OnlyVirtualCardOpenDoor = getConfigInt ( mMonitorInfo . OnlyVirtualCardOpenDoor ,
 "OnlyVirtualCardOpenDoor" )
 try :
  enablebroadcastCon = 1
  enablebroadcastCon = getConfigInt ( enablebroadcastCon , "enablebroadcastCon" )
  if enablebroadcastCon > 0 and wgGlobal . dataserverIP == "0.0.0.0" :
   broadcastCon = FrmADCT3000 ( )
   broadcastCon . start1001server ( )
 except Exception as e :
  pass
  mMonitorInfo . printCHS ( "Broadcast Create Failed??" )
  mMonitorInfo . printCHS ( e )
 finally :
  pass
  
#  mMonitorInfo . printCHS ( "2024-06-24 Add: auto reboot this application if all controllers' communication failed" )
#  mMonitorInfo . printCHS ( "2024-07-17 Edit: support remote open for Elevator" )
#  mMonitorInfo . printCHS ( "2024-07-20 Edit: Support 4G Controller(by setting supportNXP4G = 1)" )
#  mMonitorInfo . printCHS ( "2024-07-27 Edit: 4G/WIFI supportNXP4G=1" )
#  mMonitorInfo . printCHS ( "2024-07-27 Edit: Display 4G or WIFI mode" )
#  mMonitorInfo . printCHS ( "2024-07-27 Edit: Download Swipes" )
 
#  mMonitorInfo . printCHS ( "2024-08-26 Add: linux Service Support" )
#  mMonitorInfo . printCHS ( """
# !!!!!!!!!                    Notice                  !!!!!!!!!
#   Allow the followed port 
# ################################################################
# #     UDP: 61005                                               #   
# #     TCP: 61005, 61080, 61081, 61085, 1883                    #
# ################################################################
# """ )
 
#  wgGlobal . startuptime = time . strftime ( '%Y-%m-%d %H:%M:%S' )
#  mMonitorInfo . printCHS ( "{0} {1}" . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) , sys . modules [ 'twisted.internet.reactor' ] ) )
#  mMonitorInfo . wglog ( "{0} {1}" . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) , sys . modules [ 'twisted.internet.reactor' ] ) )
#  mMonitorInfo . printCHS ( "{0} Monitoring..." . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) ) )
#  mMonitorInfo . wglog ( "{0} Monitoring..." . format ( time . strftime ( '%Y-%m-%d %H:%M:%S' ) ) )

 reactor . run ( )
# dd678faae9ac167bc83abf78e5cb2f3f0688d3a3