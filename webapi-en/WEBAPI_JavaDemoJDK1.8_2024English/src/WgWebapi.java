/*
 版权所有(C) 2022 深圳市微耕实业有限公司. 保留所有权利.
 2022-05-10 09:03:36  Remote door opening and uploading all permissions
                      JSON Adopt jackson
                      HTTP Adopt java.net.http.HttpClient
                      Websocket Adopt https://github.com/TakahikoKawasaki/nv-websocket-client
 2022-05-12 11:16:35  Websocket Adopt java.net.http.WebSocket
                      --
 2022-05-25 22:51:17  Support JDK1.8
                      HTTP Adopt org.apache.hc.client5
                      Websocket Adopt org.java_websocket
*/
import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.apache.hc.client5.http.fluent.Content;
import org.apache.hc.client5.http.fluent.Request;
import org.apache.hc.core5.http.ContentType;
import org.apache.hc.core5.util.Timeout;

import java.io.BufferedWriter;
import java.io.FileWriter;
import java.io.IOException;
import java.util.Calendar;

public class WgWebapi {
    //----
//    public static  String testUrl = "http://webapi.wiegand.com.cn:61080";;
//    public static  int testControllerSN = 253118302;  //253118302

    //localhost
        public static  String testUrl = "http://192.168.1.100:61080/";
        public static  int testControllerSN = 175101425; //256000002; //451000003;


    //url: 1001 Server domain name or IP, and Port
    //cmdBody: command To Send
    //timeoutMs: receive timeout, default 3000ms
    public  String PushToWebWithjson(String url , String cmdBody, int timeoutMs)  
    {
        String retInfo = "";
        int timeout = 3000;
        try {
            if (timeoutMs > timeout) {
                timeout = timeoutMs;
            }
            Content content2 = Request.post(url)
                    .connectTimeout(Timeout.ofMilliseconds(5000))
                    .responseTimeout(Timeout.ofMilliseconds(timeout))
                    .setHeader("Accept", "application/json")
                    .setHeader("Content-Type", "application/json")
                    .bodyString(cmdBody, ContentType.APPLICATION_JSON)
                    .execute()
                    .returnContent();
            retInfo = content2.asString();
        }
        catch (IOException ioException)
        {

        }
        return retInfo;
    }

    public String PushToWebWithjson( String url , String body)
    {
        return PushToWebWithjson(url,body,3000);
    }

    public boolean successIsTrue(String strResult)
    {
        boolean bRet = false;
        try {
            ObjectMapper objectMapper = new ObjectMapper();
            JsonNode jsonNode = objectMapper.readTree(strResult);

            JsonNode result = jsonNode.get("result");
            if (result != null)
            {
                JsonNode success = result.get("success");
                if (success != null)
                {
                    if (success.asBoolean())
                    {
                        bRet = true;
                    }
                }
            }
        } catch (JsonProcessingException e) {
            //throw new RuntimeException(e);
        }
        return bRet;
    }
    //bShowTime: Indicates whether to display the current time
    public static void logInfoWithTime(String info, boolean bShowTime) //log information
    {
        Calendar cal = null;
        if (bShowTime) {
            cal = (Calendar.getInstance());
            System.out.print(cal.getTime().toString());
            System.out.print(" ");
        }
        System.out.println(info);
        String filepath = "wglog.log";
        try {
            BufferedWriter out = new BufferedWriter(new FileWriter(filepath,true));
            if (bShowTime) {
                out.write(cal.getTime().toString());
                out.write(" ");
            }
            out.write(info);
            out.newLine();
            out.close();
        }
        catch (IOException e) {

        }
    }

    public static void logInfo(String info) //log information
    {
        Calendar cal = (Calendar.getInstance());
        System.out.print(cal.getTime().toString());
        System.out.print(" ");
        System.out.println(info);
        String filepath = "wglog.log";
        try {
            BufferedWriter out = new BufferedWriter(new FileWriter(filepath,true));
            out.write(cal.getTime().toString());
            out.write(" ");
            out.write(info);
            out.newLine();
            out.close();
        }
        catch (IOException e) {

        }
    }
    public static void logInfoInJson(String info) //log information
    {
        try {
            logInfo((new ObjectMapper()).readTree(info).toPrettyString());
        } catch (JsonProcessingException e) {
            //throw new RuntimeException(e);
        }
    }
    public static void logInfoInJsonWithoutTime(String info) //log information
    {
        try {
            logInfoWithTime((new ObjectMapper()).readTree(info).toPrettyString(),false);
        } catch (JsonProcessingException e) {
            //throw new RuntimeException(e);
        }
    }
}
