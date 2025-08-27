import configparser
import datetime
import logging
import time

import exts
from vwAppConfigParam import vwAppConfigParam
# from exts import vwroot_logger #2024-01-13 12:12:09
import http
import json

__all__ = [
    "wgMjControllerConfigure",
    "WGTools",
    "getProductType",
    "cleartable",
    "getStrNoneToSpace",
    "getStrOfDatetime",
    "getDateFromStr",
    "getDateTimeFromStr",
    "getStrOfDatetimeYMD",
    "isValidCardId",
    "logdebug",
    "logprint",
    "longToByte",
    "parseInt",
    "strtotime",
    "successIsTrue",
    "wglog",
    "WriteLine",
    "vwlog",
    "getStrFromArray",
    "sendByHttpWithMsg",
    "setcontrollerdoorChangeTime",
    "setusercardChangeTime"

]


def getProductType(SN):  # 2023-12-28 10:00:01 :int):  # 0表示无效
    if SN < 100000000:
        return 0
    if SN < 200000000:
        return 1
    if SN < 300000000:
        return 2
    if SN < 400000000:
        return 0
    if SN < 500000000:
        return 4
    return 0


def parseInt(strinfo):  # 2023-12-28 10:00:01 :str):  # 以0作为空来处理  因为ID为0 也表示空
    try:
        return int(strinfo)
    except ValueError:
        return 0  # None


def isValidCardId(CardNO):  # 2023-12-28 10:00:01 : int):  # 判断是否有效的卡号
    if CardNO < 0:
        pass
    elif (CardNO == 0xffffff) or (CardNO == 0xffffffff):
        pass
    elif 25565535 == CardNO:  # 防止wiegand26位 全为FF
        pass
    # elif ((!wgAppConfig.IsActivateCard19) & & 　(CardNO >= 0xffffffffL)) :#    大于4个字节    没有启用19位卡号时, 卡号大于4字节
    #     pass
    else:
        return True
    return False  # wgAppConfig.wgLog("Invalid CardNO = " + CardNO.ToString());


def WriteLine(info):  # 2023-12-28 10:00:01 :str):
    # wgAppConfig.logdebug(time.strftime('%Y-%m-%d %H:%M:%S'), " ",
    #                      f'[{time.time() - wgAppConfig.dtLast}sec]:\t{info}')
    # 2023-12-31 09:57:42  WGTools.logDebug('[{}sec]:\t{}'.format(time.time() - wgAppConfigParam.dtLast,info))
    logdebug(('[{}sec]:\t{}'.format(time.time() - vwAppConfigParam.dtLast, info)))
    vwAppConfigParam.dtLast = time.time()
    # wgTools.WriteLine("btnDelete_Click Start");


# def logdebug(*args):  # debug 日志使用
#     # 2022-05-06 09:53:06 发行考虑关闭
#     if wgAppConfigParam.allowprint:  # 允许打印出日志 只作测试使用
#         print(args)
#     pass

def logdebug(info):  # debug 日志使用
    print("{0} {1}".format(time.strftime('%Y-%m-%d %H:%M:%S'), info))


def wglog(info):  # 2023-12-28 10:00:01 : str):
    if vwAppConfigParam.allowprint:  # 允许打印出日志 只作测试使用
        # if (wgGlobal.testModeDebugPrint > 0):  # 2020-04-17 08:02:56
        print("{0} UDP.{1}\r".format(time.strftime('%Y-%m-%d %H:%M:%S'), info))
        # mMonitorInfo.wglog(
        #     "{0} UDP.{1}\r".format(time.strftime('%Y-%m-%d %H:%M:%S'), info))  # 2021-12-16 06:58:04 加入信息


def strtotime(strtime):
    # 时间以 2022-02-19 16:43:34 表达
    # if type(strtime)
    if type(strtime) is datetime.datetime:  # 是时间格式就直接返回
        return strtime
    if len(strtime) - 19 >= 0:
        return datetime.datetime.strptime(strtime[0:19], "%Y-%m-%d %H:%M:%S")  # 去掉 .00000
    if len(strtime) - 19 == 0:
        return datetime.datetime.strptime(strtime, "%Y-%m-%d %H:%M:%S")
    return datetime.datetime.strptime(strtime, "%Y-%m-%d %H:%M:%S"[:len(strtime) - 19])


def getStrOfDatetime(timeA):  # 2023-12-28 10:00:01 : datetime):
    return timeA.strftime("%Y-%m-%d %H:%M:%S")  # 去掉 .00000


def getStrOfDatetimeYMD(timeA):  # 2023-12-28 10:00:01 : datetime):
    return timeA.strftime("%Y-%m-%d")  # 去掉 .00000


def cleartable(strtablename):  # 2023-12-28 10:00:01 : str):
    if vwAppConfigParam.bmysql > 0:
        return "TRUNCATE TABLE {}".format(strtablename)
    else:
        return "Delete From {}".format(strtablename)


def successIsTrue(cmdjsonresult):
    ret = False
    try:
        return cmdjsonresult['success']
    except:
        ret = False
    return ret


# 返回日期格式
def getDateFromStr(strDate):  # 2023-12-28 10:00:01 : str):
    try:
        return datetime.datetime.strptime(strDate, "%Y-%m-%d")
    except:
        return None


# 返回日期时间格式
def getDateTimeFromStr(strDate):  # 2023-12-28 10:00:01 : str):
    try:
        datelen = len(strDate)
        if datelen <= 10:  # len("yyyy-mm-dd"):
            return datetime.datetime.strptime(strDate, "%Y-%m-%d")
        elif datelen == 16:  # len("yyyy-mm-dd %H:%M"):
            return datetime.datetime.strptime(strDate, "%Y-%m-%d %H:%M")
        return datetime.datetime.strptime(strDate, "%Y-%m-%d %H:%M:%S")
    except:
        return None


# @staticmethod
def longToByte(number, data, startIndex, bytlen):
    for i in range(0, bytlen):  # (int i = 0; i < 8; i++) {
        data[startIndex + i] = (number % 256)
        number >>= 8


# @staticmethod
def getStrNoneToSpace(strinfo):
    if strinfo is None:
        return ''
    else:
        if type(strinfo) is int:
            return str(strinfo)
        return strinfo


# @classmethod
def logprint(*args):  # 日志使用
    try:  # 2020-05-07 20:16:09 引入try
        # 2022-05-06 09:53:06 发行考虑关闭 print(args)
        if vwAppConfigParam.allowprint:  # 允许打印出日志 只作测试使用
            print(args)
        # if wgAppConfigParam.wglogEnable:
        #     info = time.strftime('%Y-%m-%d %H:%M:%S')
        #     for itm in args:
        #         info += " " + itm
        #     info += "\r\n"
        #     with open("vw3k.log", "a+") as f:
        #         f.write(info)  # info.write(f)
    except Exception as e:
        pass


# vwroot_logger = None


# @staticmethod  # 2023-03-07 09:58:47
def vwlog(msg):  # 2021-12-16 06:54:21 记录日志信息 以作后用
    try:  # 2021-10-23 18:29:29 引入数据保护  防止错误数据引发的异常
        if exts.vwroot_logger is None:
            # 2024-10-02 09:35:44
            # exts.vwroot_logger = logging.getLogger("vw_log")  # 2021-11-08 22:50:43
            # exts.vwroot_logger.setLevel(logging.INFO)  # or whatever
            # # 2024-08-25 12:24:50 handler = logging.FileHandler('vw_log.log', 'a', 'utf-8')  # or whatever
            # # handler = logging.FileHandler('vw_log.log', 'a', 'utf-8')  # or whatever
            # handler = logging.FileHandler(vwAppConfigParam.wgcloudpath1001vw_logName, 'a', 'utf-8')  # or whatever
            # formatter = logging.Formatter('%(asctime)s:%(message)s')  # or whatever
            # handler.setFormatter(formatter)  # Pass handler as a parameter, not assign
            # exts.vwroot_logger.addHandler(handler)

            # 2024-10-01 18:06:39 采用新格式 最大100M 作3个备份
            logger = logging.getLogger("vw_log")
            logger.setLevel(logging.INFO)  # or whatever
            from logging.handlers import RotatingFileHandler
            # handler = RotatingFileHandler(wgGlobal.wgcloudpath1001wg_logName, maxBytes=1000000*100, backupCount=3, mode='a', encoding='utf-8') #  2024-10-01 18:00:20 单个100M
            handler = RotatingFileHandler(vwAppConfigParam.wgcloudpath1001vw_logName, maxBytes=vwAppConfigParam.wglogmaxBytes,
                                          backupCount=3, mode='a', encoding='utf-8')  # 2024-10-01 18:00:20 单个100M
            # handler = RotatingFileHandler(wgGlobal.wgcloudpath1001wg_logName, maxBytes=10000, backupCount=3, mode='a', encoding='utf-8') #  2024-10-01 18:00:20 单个100M
            formatter = logging.Formatter('%(asctime)s:%(message)s')  # or whatever
            handler.setFormatter(formatter)  # Pass handler as a parameter, not assign
            logger.addHandler(handler)
            exts.vwroot_logger = logger
        if msg is not None:
            exts.vwroot_logger.info(msg)  # 2021-12-16 06:55:56 写入日志文件中  有些就不用print来完成   ---print只是用来打开启动及接入的控制器信息
    except Exception as e:
        pass  # print("stop内存溢出 10193--", e)  # 2024-01-01 16:32:38 专用调试用内存溢出

    finally:
        pass


def getStrFromArray(arr):
    strcon = ''
    if arr:
        for itm in arr:
            if strcon == '':
                strcon ="{}".format(itm) # itm
            else:
                strcon = "{},{}".format(strcon, itm)
    return  strcon


def sendByHttpWithMsg(arrinfo, timeoutSec=3): #2024-03-28 07:44:27 获取http信息
    ret = None
    try:
        AHTTP_uri = vwAppConfigParam.server1001_ip  # "127.0.0.1"
        AHTTP_port = vwAppConfigParam.server1001_webport  # 61080
        conn = http.client.HTTPConnection(host=AHTTP_uri, port=AHTTP_port, timeout=3)
        params = bytes(json.dumps(arrinfo, sort_keys=False, indent=4), encoding='utf8')
        headers = {"Content-type": "application/json", "Accept": "application/json"}
        conn.timeout = timeoutSec  # 3 默认3秒
        conn.request("POST", AHTTP_uri, params, headers)
        res = conn.getresponse()
        retInfo = res.read()
        conn.close()  # 关闭
        try:
            jret = json.loads(retInfo.decode("utf-8"))
            ret = jret['result']
        except:
            ret = None
            return ret
        return ret
    except Exception as e:
        pass
        print(e)
    return None  # ValueError("通信异常") #None  #sn, doorNO, ""

def sendByHttp(arrinfo, timeoutSec=3): # 只返回成功或异常信息
    ret = None
    try:
        AHTTP_uri = vwAppConfigParam.server1001_ip  # "127.0.0.1"
        AHTTP_port = vwAppConfigParam.server1001_webport  # 61080
        conn = http.client.HTTPConnection(host=AHTTP_uri, port=AHTTP_port, timeout=3)
        # params = arrinfo
        params = bytes(json.dumps(arrinfo, sort_keys=False, indent=4), encoding='utf8')
        # jparams = json.loads(arrinfo.decode("utf-8"))
        # sn4send = jparams["params"][0]["SN"]
        headers = {"Content-type": "application/json", "Accept": "application/json"}
        conn.timeout = timeoutSec  # 3 默认3秒
        # print(params)
        conn.request("POST", AHTTP_uri, params, headers)
        res = conn.getresponse()
        # ret = res.read().decode('utf-8')
        retInfo = res.read()
        # print(ret)
        # print(ret)
        # mMonitorInfo.wglog20220618(f"接收 <= 来自 HTTP服务器: {ret}")  # 记录日志
        conn.close()  # 关闭
        try:
            # 2023-12-11 23:35:24
            # print(retInfo)
            jret = json.loads(retInfo.decode("utf-8"))

            if jret['result']['success']:
                ret = "OK"
            else:
                ret = jret['result']['msg']  # None #print(jret)
                # 2023-12-11 23:35:24 print(jret)
        except:
            # jret = None
            # mMonitorInfo.wglog("1505")  # 2023-07-15 14:20:25 标识位置
            # mMonitorInfo.wglog(ret)
            ret = None
            return ret

        # conn.close() # 关闭
        return ret
    except Exception as e:
        pass
        print(e)
        # if ret is not None:
        #     print(ret)
    return None  # ValueError("通信异常") #None  #sn, doorNO, ""

class wgMjControllerConfigure(object):
    def __init__(self):
        self.needUpdate = [0] * 64  # 128
        self.paramData = [0] * 512
        self.paramMaxLen = 512

    # def IsValidNO_ReaderDoor(self, value: int) -> bool:  # 有效读卡器或门的号码

    def IsValidNO_ReaderDoor(self, value):  # 2023-12-28 10:00:01 : int) -> bool:  # 有效读卡器或门的号码
        return (value >= 1) and (value <= 4)

    def SetUpdateBits(self, paramloc, paramByteLen):  # //用于对要更新的参数的位进行标识
        if (paramloc < self.paramMaxLen) and (paramloc + paramByteLen < self.paramMaxLen):
            for i in range(paramloc, paramloc + paramByteLen):
                self.needUpdate[i >> 3] |= (1 << (i & 0x7))  # //此位启用 要修改

    def SetIntValue(self, paramLoc, value):
        if paramLoc < len(self.paramData):  # //2015-06-14 16:26:28 引入限制
            self.paramData[paramLoc] = value & 0xff
            self.paramData[paramLoc + 1] = (value >> 8) & 0xff
            self.SetUpdateBits(paramLoc, 2)
            # m_param_Special[paramLoc] = LowByte(value); m_param_Special[paramLoc + 1] = HighByte(value);   //2012-6-7_11:15:53

    def SetByteValue(self, paramLoc, value):  #2024-03-18 18:29:03 单个字节
        if paramLoc < len(self.paramData):  # //2015-06-14 16:26:28 引入限制
            self.paramData[paramLoc] = value & 0xff
            self.SetUpdateBits(paramLoc, 1)


    # def DoorControlSet(self, DoorNO: int, value: int):

    def DoorControlSet(self, DoorNO, value):  # 2023-12-28 10:00:01 : int, value: int):
        if self.IsValidNO_ReaderDoor(DoorNO):
            self.paramData[2 + 8 + (DoorNO - 1)] = (value & 0xff)
            self.SetUpdateBits(2 + 8 + (DoorNO - 1), 1)  # ;门控制 默认为在线'''

    # def DoorDelaySet(self, DoorNO: int, value: int):
    def DoorDelaySet(self, DoorNO, value):  # 2023-12-28 10:00:01 : int, value: int):
        if DoorNO <= 4:
            self.SetIntValue(2 + (DoorNO - 1) * 2, (value * 10))  # //开门延时默认为3秒,

def setusercardChangeTime(): # 设置变更时间
    vwAppConfigParam.usercardChangeTime = time.time()

def setcontrollerdoorChangeTime(): # 设置变更时间
    vwAppConfigParam.controllerdoorChangeTime = time.time()


class WGTools(object):
    # @staticmethod
    # # @classmethod
    # def logDebug(info):  # 调试信息
    #     # if (self.verbose>0):
    #     print("{0} {1}".format(time.strftime('%Y-%m-%d %H:%M:%S'), info))

    # @staticmethod
    @classmethod
    def log(self, info):
        print("{0} {1}".format(time.strftime('%Y-%m-%d %H:%M:%S'), info))

    @staticmethod
    def getLongByByte(data, startIndex, bytlen):
        ret = -1
        if (bytlen >= 1) and (bytlen <= 8):
            ret = data[startIndex + bytlen - 1]
            for i in range(1, bytlen):
                ret <<= 8
                ret += (data[startIndex + bytlen - 1 - i])
        return ret

    # number 数据long, data 数组, startIndex 起始位置, bytlen 字节长度
    @staticmethod
    def longToByte(number, data, startIndex, bytlen):
        for i in range(0, bytlen):  # (int i = 0; i < 8; i++) {
            data[startIndex + i] = (number % 256)
            number >>= 8

    @staticmethod
    def getBCD(val):  # 获取BCD码, 主要用于日期时间格式
        return int(((val % 10) + (((val - (val % 10)) / 10) % 10) * 16))

    @staticmethod
    def getHexString1Byte(val):  # 获取1字节Hex值的字符串 (低位在前)
        strval = ""
        currentval = val
        strval = strval + "{0:02X}".format(currentval & 0xff)
        return strval

    @staticmethod
    def getHexString2Byte(val):  # 获取2字节Hex值的字符串 (低位在前)
        strval = ""
        currentval = val
        for x in range(0, 2):
            strval = strval + "{0:02X}".format(currentval & 0xff)
            currentval = currentval >> 8
        return strval

    @staticmethod
    def getHexString4Byte(val):  # 获取4字节Hex值的字符串 (低位在前)
        strval = ""
        currentval = val
        for x in range(0, 4):
            strval = strval + "{0:02X}".format(currentval & 0xff)
            currentval = currentval >> 8
        return strval

    @staticmethod
    def getHexString8Byte(val):  # 获取8字节Hex值的字符串 (低位在前)
        strval = ""
        currentval = val
        for x in range(0, 8):
            strval = strval + "{0:02X}".format(currentval & 0xff)
            currentval = currentval >> 8
        return strval

    # 用于二维码信息
    @staticmethod
    def crc8(buf, buflen):  # 返回一个字节, buf为字节数据, len长度
        crc = 0;
        for j in range(0, buflen):  # (j = 0; j < len; j++
            crc = (crc ^ (buf[j])) & 0xff
            for i in range(0, 8):  # (i = 8; i > 0; i--)
                if (crc & 0x80) > 0:
                    crc = ((crc << 1) ^ 0x31) & 0xff  # CRC=X8+X5+X4+1
                else:
                    crc = (crc << 1) & 0xff
        return crc;

    # 用于二维码信息
    @staticmethod
    def getYMD(Year, Month, Day):
        ymd = (Year % 100) << 9
        ymd += (Month << 5)
        ymd += Day
        return ymd

    # 用于二维码信息
    @staticmethod
    def getHMS(Hour, Minute, Second):
        hms = 0
        hms += (Second >> 1)
        hms += Minute << 5
        hms += Hour << 11
        return hms

    @staticmethod
    def getHexString(arrbyte):  # 获取8字节Hex值的字符串 (低位在前)
        strval = ""
        arrlen = len(arrbyte)
        for x in range(0, arrlen):
            strval = strval + "{0:02X}".format(arrbyte[x] & 0xff)
        return strval

    @staticmethod
    def getarrStringWithsplitDou(cmdarr):  # 获取字符串数组 以 ',' 分开
        cmdarrStr = ''
        for itm in cmdarr:
            if cmdarrStr == '':
                cmdarrStr += itm
            else:
                cmdarrStr += ',' + itm
        return cmdarrStr


# class operatorInConfig(object):
#     @staticmethod
#     def getConfigString(paramval, paramName):  # 2021-10-13 09:30:40 获取参数值-字符型
#         cp = configparser.ConfigParser(allow_no_value=True)
#         cp.read("wgconfig.ini", encoding="utf-8-sig")  # 采用UTF-8-sig格式
#         if (cp.has_option('wgconf', paramName)):
#             paramval = cp['wgconf'][paramName]
#         return paramval  # 2021-10-26 17:28:57 有配置返回新值, 或者保留旧值
#
#
#     @staticmethod
#     def getOperatorName():
#         val = operatorInConfig.getConfigString("", "OperaotrName")
#         # val = operatorInConfig.hex_to_str(val)
#         return val
#
#     @staticmethod
#     def getOperatorPwd():
#         return operatorInConfig.getConfigString("", "OperaotrPwd")
#
#     @staticmethod
#     def OperatorIsChanged():
#         if operatorInConfig.getOperatorName() != "" or operatorInConfig.getOperatorPwd() != "":
#             return True
#         return False
#
#     @staticmethod
#     def OperatorSave(strName,strPwd):
#         cp = configparser.ConfigParser(allow_no_value=True)
#         cp.read("wgconfig.ini", encoding="utf-8-sig")  # 采用UTF-8-sig格式
#         cp.set('wgconf', 'OperaotrName', strName)
#         cp.set('wgconf', 'OperaotrPwd', strPwd)
#         # 写回文件
#         with open('wgconfig.ini', 'w', encoding="utf-8-sig") as configfile:
#             cp.write(configfile)
#         # print(operatorInConfig.getOperatorName())
#
#
#     # @staticmethod
#     # def chinese_to_binary(text):
#     #     binary_list = [format(ord(char), 'b') for char in text]
#     #     return ' '.join(binary_list)
#     #
#     # @staticmethod
#     # def chinese_to_hex(text):
#     #     return hex(ord(text))
#     #     # return ''.join(format(ord(i), '02x') for i in text.encode('utf-8'))
#     #
#     # @staticmethod
#     # def hex_to_chinese(binary_str):
#     #     return bytes.fromhex(binary_str).decode('utf-8')
#     #
#     # @staticmethod
#     # def str_to_hex(s):
#     #     return ''.join(format(ord(c), '02x') for c in s)
#     #
#     # @staticmethod
#     # def hex_to_str(h):
#     #     return ''.join(chr(int(h[i:i + 2], 16)) for i in range(0, len(h), 2))
#
#     # # 示例使用
#     # hex_str = "4f60597d"
#     # chinese_str = hex_to_str(hex_str)
#     # print(chinese_str)  # 结果将是中文字符串：你好世界
#
#     # # 示例使用
#     # chinese_str = "你好世界"
#     # hex_str = str_to_hex(chinese_str)
#     # print(hex_str)  # 结果将是十六进制字符串