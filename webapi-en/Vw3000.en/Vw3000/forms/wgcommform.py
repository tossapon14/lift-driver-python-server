from . baseform import BaseForm
from wtforms import *
from wtforms . validators import Email , InputRequired , Length , NumberRange
if 82 - 82: Iii1i
__all__ = [
 "LoginForm" ,
 "AddControllerForm" ,
 "AddDepartmentForm" ,
 "AddUserForm" ,
 "AddUserForm5678" ,
 "AddUserFormWithoutCard5678" ,
 "AddUserFormWithoutCard" ,
 "AddUserFormWithoutCard5678" ,
 "AddControllerNetConfigureForm" ,
 "AddTimeProfileForm" ,
 "AddControllerWifiConfigureForm" ,
 "EditOperatorForm" ,
"AddThirdpartynetdeviceForm" ,
]
if 87 - 87: Ii % i1i1i1111I . Oo / OooOoo * I1Ii1I1 - I1I
if 81 - 81: i1 + ooOOO / oOo0O00 * i1iiIII111 * IiIIii11Ii
class LoginForm ( BaseForm ) :
 password = StringField ( validators = [ Length ( min = 2 , max = 20 , message = "Please input valid password！" ) ] )
 operatorname = StringField ( validators = [ Length ( min = 2 , max = 20 , message = "Please input valid username！" ) ] )
 if 84 - 84: ooo000 - Ooo0Ooo + iI1iII1I1I1i . IIiIIiIi11I1
 if 98 - 98: I11iiIi11i1I % oOO
class AddControllerForm ( BaseForm ) :
 if 31 - 31: i1I
 f_ControllerNO = IntegerField ( label = 'Controller #' , validators = [ InputRequired ( message = "please input ID!" ) ] )
 if 9 - 9: IiI11Ii111 / oOo0O00 / IiIIii11Ii - I11iiIi11i1I - iI1iII1I1I1i
 f_ControllerSN = IntegerField ( label = 'Controller SN' ,
 validators = [ NumberRange ( 110000001 , 459999999 , message = "please input Controller SN!" ) ] )
 f_Enabled = BooleanField ( label = 'Enabled' , default = 'True' )
 if 16 - 16: i1i1i1111I / i1iiIII111
 if 3 - 3: i1 % i1 % i1i1i1111I . Ii * i1
 f_DoorName1 = StringField ( label = '1# Door Name' )
 if 9 - 9: i1iiIII111
 if 10 - 10: ooOOO / IIiIIiIi11I1 * oOO / i1I / i1I
 f_DoorControl1 = SelectField ( label = '1#DoorControlMode' ,
 choices = [ ( 3 , 'OnLine' ) , ( 2 , 'NormalClosed' ) , ( 1 , 'NormalOpen' ) ] , default = 3 )
 if 61 - 61: Ooo0Ooo - I1I
 f_DoorDelay1 = IntegerField ( label = '1#DoorOpenDelay(seconds)' , default = 3 ,
 validators = [ NumberRange ( 0 , 6550 , message = "please input valid delay" ) ] )
 if 13 - 13: Ooo0Ooo
 f_DoorEnabled1 = BooleanField ( label = '1# Door Enabled' , default = 1 )
 if 46 - 46: iI1iII1I1I1i - Ii * Oo * Ii
 if 52 - 52: Oo + I1I / oOO / OooOoo - I1Ii1I1 - ooOOO
 if 60 - 60: iI1iII1I1I1i . oOO
 f_DoorName2 = StringField ( label = '2# Door Name' )
 if 13 - 13: oOO
 f_DoorControl2 = SelectField ( label = '2#DoorControlMode' ,
 choices = [ ( 3 , 'OnLine' ) , ( 2 , 'NormalClosed' ) , ( 1 , 'NormalOpen' ) ] , default = 3 )
 if 2 - 2: i1
 f_DoorDelay2 = IntegerField ( label = '2#DoorOpenDelay(seconds)' , default = 3 ,
 validators = [ NumberRange ( 0 , 6550 , message = "please input valid delay" ) ] )
 f_DoorEnabled2 = BooleanField ( label = '2# Door Enabled' , default = 1 )
 if 22 - 22: IIiIIiIi11I1 - ooo000 / I1Ii1I1 . ooo000
 if 1 - 1: iI1iII1I1I1i + Ooo0Ooo + oOO * IIiIIiIi11I1
 if 20 - 20: I1I + Ii
 f_DoorName3 = StringField ( label = '3# Door Name' )
 if 75 - 75: Ii % i1iiIII111 * Ii . IIiIIiIi11I1 % I11iiIi11i1I % I1Ii1I1
 f_DoorControl3 = SelectField ( label = '3#DoorControlMode' ,
 choices = [ ( 3 , 'OnLine' ) , ( 2 , 'NormalClosed' ) , ( 1 , 'NormalOpen' ) ] , default = 3 )
 if 8 - 8: I1Ii1I1 . IiI11Ii111 . i1 . Oo - i1I
 f_DoorDelay3 = IntegerField ( label = '3#DoorOpenDelay(seconds)' , default = 3 ,
 validators = [ NumberRange ( 0 , 6550 , message = "please input valid delay" ) ] )
 f_DoorEnabled3 = BooleanField ( label = '3# Door Enabled' , default = 1 )
 if 32 - 32: Ii % i1i1i1111I % i1I - I11iiIi11i1I % i1iiIII111
 if 34 - 34: i1iiIII111 * i1
 if 34 - 34: oOo0O00 / i1iiIII111 - Iii1i . iI1iII1I1I1i
 f_DoorName4 = StringField ( label = '4# Door Name' )
 f_DoorControl4 = SelectField ( label = '4#DoorControlMode' ,
 choices = [ ( 3 , 'OnLine' ) , ( 2 , 'NormalClosed' ) , ( 1 , 'NormalOpen' ) ] , default = 3 )
 if 80 - 80: i1i1i1111I . I1I % ooOOO % IiIIii11Ii / i1i1i1111I
 f_DoorDelay4 = IntegerField ( label = '4#DoorOpenDelay(seconds)' , default = 3 ,
 validators = [ NumberRange ( 0 , 6550 , message = "please input valid delay" ) ] )
 f_DoorEnabled4 = BooleanField ( label = '4# Door Enabled' , default = 1 )
 if 32 - 32: I1Ii1I1 + oOO - oOo0O00
 submitsave = SubmitField ( label = "Save" )
 submitcancel = SubmitField ( label = "Cancel" )
 producttype = IntegerField ( label = 'Product Type' , default = 0 ,
 validators = [ NumberRange ( 0 , 4 , message = "Please input valid type" ) ] )
 f_ControllerID = IntegerField ( label = 'Controller ID' )
 submitsaveandadd = SubmitField ( label = "Save And Continue" )
 if 79 - 79: Iii1i % oOO * Oo + ooOOO / Oo . oOO
 if 20 - 20: IiI11Ii111 + i1iiIII111 / I1I
 if 88 - 88: I11iiIi11i1I + ooOOO - i1i1i1111I . Ooo0Ooo * Ii + Iii1i
 if 43 - 43: ooOOO * I1Ii1I1
 if 95 - 95: Ooo0Ooo % Iii1i % i1i1i1111I . OooOoo
 if 70 - 70: IiIIii11Ii
 if 75 - 75: Ooo0Ooo / Ii / IiIIii11Ii + IiIIii11Ii . I1I
 if 88 - 88: Oo * IiIIii11Ii
 if 100 - 100: IiI11Ii111 - OooOoo * I1Ii1I1 / Ooo0Ooo / Iii1i
 if 23 - 23: Ooo0Ooo + i1 * I1Ii1I1 + Oo * Ii - IIiIIiIi11I1
 if 29 - 29: IiIIii11Ii - oOo0O00
class AddDepartmentForm ( BaseForm ) :
 f_GroupNO = IntegerField ( label = 'ID' , default = 0 , validators = [ InputRequired ( message = "please input ID!" ) ] )
 f_GroupName = StringField ( label = 'Department Name [ / Branch]' , validators = [ Length ( min = 1 , message = "Please input department name！" ) ] )
 f_GroupID = IntegerField ( label = 'Department ID' )
 submitsave = SubmitField ( label = "Save" )
 submitcancel = SubmitField ( label = "Cancel" )
 if 30 - 30: I1I . ooo000
 if 43 - 43: ooOOO . I11iiIi11i1I + ooo000
class AddUserForm ( BaseForm ) :
 if 87 - 87: Iii1i + ooOOO . i1I / Ii + Oo
 f_ConsumerNO = StringField ( label = 'User ID' , validators = [ Length ( min = 1 , max = 20 , message = "Please input User ID! " ) ] )
 f_ConsumerName = StringField ( label = 'User Name' , validators = [ Length ( min = 1 , max = 50 , message = "Please input User Name! " ) ] )
 f_ConsumerID = IntegerField ( label = 'ID' )
 f_CardNO = IntegerField ( label = 'CardNO' , validators = [ NumberRange ( min = 1 , message = "Please input Card NO" ) ] )
 f_GroupID = IntegerField ( label = 'Department' )
 if 77 - 77: i1iiIII111 + IiI11Ii111 - Oo % ooo000
 if 74 - 74: Ii + Ooo0Ooo
 f_BeginYMD = StringField ( label = 'BeginDate' , default = '2023-01-01' )
 f_EndYMD = StringField ( label = 'EndDate' , default = '2099-12-31' )
 imagerandom = IntegerField ( label = 'imagerandom' , default = 0 )
 f_photostr = StringField ( label = 'PhotoInformation' )
 if 1 - 1: I1I % Ooo0Ooo + i1iiIII111 . i1iiIII111 % Oo
 submitsave = SubmitField ( label = "Save" )
 submitcancel = SubmitField ( label = "Cancel" )
 submitsaveandadd = SubmitField ( label = "Save And Continue" )
 if 93 - 93: oOo0O00 % Ooo0Ooo * i1iiIII111
 if 52 - 52: oOO + I1I / ooo000 - I1Ii1I1 * i1I % oOo0O00
class AddUserForm5678 ( BaseForm ) :
 if 52 - 52: oOo0O00 . I1I + i1I - i1iiIII111 % iI1iII1I1I1i
 f_ConsumerNO = StringField ( label = 'User ID' , validators = [ Length ( min = 1 , max = 20 , message = "Please input User ID! " ) ] )
 f_ConsumerName = StringField ( label = 'User Name' , validators = [ Length ( min = 1 , max = 50 , message = "Please input User Name! " ) ] )
 f_ConsumerID = IntegerField ( label = 'ID' )
 f_CardNO = IntegerField ( label = 'CardNO' , validators = [ NumberRange ( min = 1 , message = "Please input Card NO" ) ] )
 f_GroupID = IntegerField ( label = 'Department' )
 if 57 - 57: I1I * IIiIIiIi11I1 % I1Ii1I1 * i1i1i1111I
 if 37 - 37: IiI11Ii111 * i1i1i1111I + oOo0O00 / I1I / OooOoo
 f_BeginYMD = StringField ( label = 'BeginDate' , default = '2023-01-01' )
 f_EndYMD = StringField ( label = 'EndDate' , default = '2099-12-31' )
 f_BatchCnt = IntegerField ( label = 'Batch User Number' , default = 100 , validators = [ NumberRange ( min = 0 , max = 100000 ) ] )
 if 4 - 4: i1
 submitsave = SubmitField ( label = "Save" )
 submitcancel = SubmitField ( label = "Cancel" )
 submitsaveandadd = SubmitField ( label = "Save And Continue" )
 if 61 - 61: iI1iII1I1I1i . i1I - ooo000 / ooo000 - i1
 if 19 - 19: Iii1i * Ooo0Ooo . I1Ii1I1 / I11iiIi11i1I * Ii - oOO
class AddUserFormWithoutCard5678 ( BaseForm ) :
 if 32 - 32: iI1iII1I1I1i
 f_ConsumerNO = StringField ( label = 'User ID' , validators = [ Length ( min = 1 , max = 20 , message = "Please input User ID! " ) ] )
 f_ConsumerName = StringField ( label = 'User Name' , validators = [ Length ( min = 1 , max = 50 , message = "Please input User Name! " ) ] )
 f_ConsumerID = IntegerField ( label = 'ID' )
 if 18 - 18: I11iiIi11i1I * IiI11Ii111 % iI1iII1I1I1i + IiI11Ii111
 f_CardNO = StringField ( label = 'CardNO' )
 f_GroupID = IntegerField ( label = 'Department' )
 if 93 - 93: oOO - I1Ii1I1 - IIiIIiIi11I1 * ooOOO - i1
 if 82 - 82: IIiIIiIi11I1 % i1 * ooOOO
 f_BeginYMD = StringField ( label = 'BeginDate' , default = '2023-01-01' )
 f_EndYMD = StringField ( label = 'EndDate' , default = '2099-12-31' )
 f_BatchCnt = IntegerField ( label = 'Batch User Number' , default = 100 , validators = [ NumberRange ( min = 0 , max = 100000 ) ] )
 if 57 - 57: oOo0O00
 submitsave = SubmitField ( label = "Save" )
 submitcancel = SubmitField ( label = "Cancel" )
 submitsaveandadd = SubmitField ( label = "Save And Continue" )
 if 31 - 31: i1iiIII111 + i1i1i1111I % OooOoo
 if 20 - 20: OooOoo - I1I
class AddUserFormWithoutCard ( BaseForm ) :
 if 9 - 9: i1iiIII111 - iI1iII1I1I1i % Ii - I1I
 f_ConsumerNO = StringField ( label = 'User ID' , validators = [ Length ( min = 1 , max = 20 , message = "Please input User ID! " ) ] )
 f_ConsumerName = StringField ( label = 'User Name' , validators = [ Length ( min = 1 , max = 50 , message = "Please input User Name! " ) ] )
 f_ConsumerID = IntegerField ( label = 'ID' )
 if 54 - 54: Iii1i % ooo000 % Iii1i - IiIIii11Ii
 f_CardNO = StringField ( label = 'CardNO' )
 f_GroupID = IntegerField ( label = 'Department' )
 if 39 - 39: oOO - oOO * i1 % IIiIIiIi11I1
 if 29 - 29: IIiIIiIi11I1 - ooo000 . i1iiIII111
 f_BeginYMD = StringField ( label = 'BeginDate' , default = '2023-01-01' )
 f_EndYMD = StringField ( label = 'EndDate' , default = '2099-12-31' )
 imagerandom = IntegerField ( label = 'imagerandom' , default = 0 )
 f_photostr = StringField ( label = 'PhotoInformation' )
 if 86 - 86: I1Ii1I1 - OooOoo - oOO % ooo000 . i1I % Iii1i
 submitsave = SubmitField ( label = "Save" )
 submitcancel = SubmitField ( label = "Cancel" )
 submitsaveandadd = SubmitField ( label = "Save And Continue" )
 if 11 - 11: OooOoo - I1Ii1I1 - ooOOO . i1iiIII111 - iI1iII1I1I1i / i1iiIII111
 if 44 - 44: Ooo0Ooo + i1i1i1111I + Iii1i - oOO
class AddControllerNetConfigureForm ( BaseForm ) :
 f_ControllerSN = IntegerField ( label = 'Controller SN' )
 f_MAC = StringField ( label = 'MAC Address' )
 f_DHCP = SelectField ( label = 'IP Mode' ,
 choices = [ ( 0 , 'Static IP' ) , ( 1 , 'DHCP地址' ) ] , default = 0 )
 if 7 - 7: i1i1i1111I / Ii * Iii1i
 f_IP = StringField ( label = 'IP Address(Required)' )
 f_MASK = StringField ( label = 'NetMask(Required)' , default = '255.255.255.0' )
 f_Gateway = StringField ( label = 'Gateway(Required)' )
 if 32 - 32: IiI11Ii111 . OooOoo
 f_UdpServerIP = StringField ( label = 'UDP DataServer IP(Optional)' )
 f_UdpServerPort = IntegerField ( label = 'UDP接收服务器Port(可选)' , default = 61005 ,
 validators = [ NumberRange ( 50 , 65500 , message = "Please input valid port" ) ] )
 f_TcpServerIP = StringField ( label = 'TCP DataServer IP(Optional)' )
 f_TcpServerPort = IntegerField ( label = 'TCP DataServer Port(Optional)' , default = 61005 ,
 validators = [ NumberRange ( 50 , 65500 , message = "Please input valid port" ) ] )
 if 31 - 31: Oo - i1I
 if 28 - 28: ooOOO * I1Ii1I1 + IiI11Ii111 % Oo
 if 100 - 100: Oo + i1I
 if 4 - 4: ooo000 % I1I - i1i1i1111I
 if 76 - 76: i1 * oOo0O00 . IiI11Ii111 * i1I . IiIIii11Ii . oOO
 if 55 - 55: i1i1i1111I + i1iiIII111 % Ooo0Ooo . Oo - IiIIii11Ii - iI1iII1I1I1i
 if 91 - 91: I1Ii1I1 - I11iiIi11i1I
 submitsave = SubmitField ( label = "Save" )
 submitcancel = SubmitField ( label = "Cancel" )
 submitsaveandadd = SubmitField ( label = "Save And Continue" )
 if 84 - 84: oOO % iI1iII1I1I1i - Ooo0Ooo
 if 94 - 94: i1iiIII111 + i1i1i1111I / iI1iII1I1I1i + iI1iII1I1I1i / i1I
class AddControllerWifiConfigureForm ( BaseForm ) :
 f_Wi_Fi_ControllerSN = IntegerField ( label = 'Controller SN' )
 f_Wi_Fi_Name = StringField ( label = 'Wi-Fi SSID(Required)' )
 f_Wi_Fi_Password = StringField ( label = 'Wi-Fi Password' )
 if 79 - 79: i1iiIII111 - IIiIIiIi11I1 . I1Ii1I1 + I1I - ooOOO + i1iiIII111
 f_Wi_Fi_UdpServerIP = StringField ( label = 'Wire Network 1001-UDP DataServer IP(Required)' )
 f_Wi_Fi_UdpServerPort = IntegerField ( label = '1001-UDP接收服务器Port(必填)' , default = 61005 ,
 validators = [ NumberRange ( 50 , 65500 , message = "Please input valid port" ) ] )
 f_Wi_Fi_TcpServerIP = StringField ( label = 'Wireless Network 1001-TDP DataServer IP(Required)' )
 f_Wi_Fi_TcpServerPort = IntegerField ( label = '1001-TCP接收服务器Port(必填, 默认61005)' , default = 61005 ,
 validators = [ NumberRange ( 50 , 65500 , message = "Please input valid port" ) ] )
 if 36 - 36: ooOOO * Iii1i % I1I % i1 . Ooo0Ooo
 wifisubmitsave = SubmitField ( label = "Save" )
 wifisubmitcancel = SubmitField ( label = "Cancel" )
 if 63 - 63: IIiIIiIi11I1 / IIiIIiIi11I1 * Iii1i - oOo0O00 . i1
 if 52 - 52: oOo0O00 / i1I * IIiIIiIi11I1 + I11iiIi11i1I % Ooo0Ooo + oOO
class AddTimeProfileForm ( BaseForm ) :
 if 43 - 43: iI1iII1I1I1i * oOo0O00 + ooOOO
 f_ControlSegID = IntegerField ( label = 'TimeProfileID' )
 f_ControlSegName = StringField ( label = 'Description' )
 if 30 - 30: I1I
 f_DateControl = IntegerField ( label = 'Weekday' )
 f_Monday = IntegerField ( label = 'Mon' , default = 1 )
 f_Tuesday = IntegerField ( label = 'Tue' , default = 1 )
 f_Wednesday = IntegerField ( label = 'Wed' , default = 1 )
 f_Thursday = IntegerField ( label = 'Thu' , default = 1 )
 f_Friday = IntegerField ( label = 'Fri' , default = 1 )
 f_Saturday = IntegerField ( label = 'Sat' , default = 1 )
 f_Sunday = IntegerField ( label = 'Sun' , default = 1 )
 f_BeginYMD = StringField ( label = 'BeginDate' , default = '2023-01-01' )
 f_EndYMD = StringField ( label = 'EndDate' , default = '2099-12-31' )
 if 41 - 41: oOO
 submitsave = SubmitField ( label = "Save" )
 submitcancel = SubmitField ( label = "Cancel" )
 submitsaveandadd = SubmitField ( label = "Save And Continue" )
 if 98 - 98: I1I / IIiIIiIi11I1 / i1I + IiI11Ii111 % Oo + I1I
 f_BeginHMS1 = StringField ( label = 'Begin Time' , default = '00:00' )
 f_EndHMS1 = StringField ( label = 'End Time' , default = '23:59' )
 f_BeginHMS2 = StringField ( label = 'Begin Time' , default = '00:00' )
 f_EndHMS2 = StringField ( label = 'End Time' , default = '00:00' )
 f_BeginHMS3 = StringField ( label = 'Begin Time' , default = '00:00' )
 f_EndHMS3 = StringField ( label = 'End Time' , default = '00:00' )
 if 38 - 38: I1Ii1I1 + oOo0O00
 f_ControlSegIDLinked = IntegerField ( label = 'Next Linked Time Profile ID' ,
 validators = [ NumberRange ( min = 0 , max = 254 , message = "Default = 0" ) ] ,
 default = 0 )
 if 2 - 2: OooOoo % Ii + oOO . OooOoo + IIiIIiIi11I1 * Oo
 if 2 - 2: IIiIIiIi11I1 + iI1iII1I1I1i - I1Ii1I1 + ooOOO . IIiIIiIi11I1
 if 15 - 15: ooo000
 if 63 - 63: i1I
 if 81 - 81: OooOoo . i1I / i1i1i1111I + Oo / Ooo0Ooo % IiI11Ii111
 f_ControlByHoliday = IntegerField ( label = 'If selected, not allow in holiday' ,
 default = 1 )
 if 77 - 77: I11iiIi11i1I / iI1iII1I1I1i - oOo0O00 - Ooo0Ooo % oOo0O00
class EditOperatorForm ( BaseForm ) :
 if 73 - 73: IiI11Ii111 . Oo * I1I / i1i1i1111I + I1Ii1I1
 if 31 - 31: i1i1i1111I % I1Ii1I1
 f_OperatorPwdOld = StringField ( label = '原密码' , validators = [ Length ( min = 3 , max = 50 , message = "请输入 原密码！" ) ] , default = '' )
 f_OperatorName4Edit = StringField ( label = '新的操作员名' , validators = [ Length ( min = 0 , max = 50 , message = "请输入新操作员名！" ) ] , default = '' )
 f_OperatorName4EditConfirm = StringField ( label = '确认新的操作员名' , validators = [ Length ( min = 0 , max = 50 , message = "请输入新操作员名！" ) ] , default = '' )
 f_OperatorPwd = StringField ( label = '新的密码' , validators = [ Length ( min = 8 , max = 50 , message = "请输入 新密码, 要求8位以上！" ) ] , default = '' )
 f_OperatorPwdConfirm = StringField ( label = '确认新的密码' ,
 validators = [ Length ( min = 8 , max = 50 , message = "请输入 确认新的密码, 要求8位以上！" ) ] , default = '' )
 if 1 - 1: IiI11Ii111 - oOo0O00 - i1 . oOo0O00
 submitsave = SubmitField ( label = "Save" )
 submitcancel = SubmitField ( label = "Cancel" )
 submitsaveandadd = SubmitField ( label = "Save And Continue" )
 if 91 - 91: iI1iII1I1I1i * i1 . ooOOO
 if 81 - 81: I1I * Oo - i1 % OooOoo * ooOOO
 if 19 - 19: Ii
class AddThirdpartynetdeviceForm ( BaseForm ) :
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
 f_DeviceName = StringField ( label = 'Device Name' , validators = [ Length ( min = 1 , max = 20 , message = "Please Input Device Name" ) ] )
 f_DeviceIP = StringField ( label = 'IP Address' , validators = [ Length ( min = 7 , max = 20 , message = "Please Input IP Address" ) ] )
 f_DevicePort = IntegerField ( label = 'Port' , default = 8090 )
 if 91 - 91: IIiIIiIi11I1 - i1 - iI1iII1I1I1i
 if 71 - 71: I1I - IiI11Ii111
 f_DeviceId = IntegerField ( label = 'DeviceID' )
 if 66 - 66: i1i1i1111I / Ooo0Ooo + I11iiIi11i1I + Iii1i + oOo0O00 + i1I
 submitsave = SubmitField ( label = "Save" )
 submitcancel = SubmitField ( label = "Cancel" )
 submitsaveandadd = SubmitField ( label = "Save And Continue" )
# dd678faae9ac167bc83abf78e5cb2f3f0688d3a3
