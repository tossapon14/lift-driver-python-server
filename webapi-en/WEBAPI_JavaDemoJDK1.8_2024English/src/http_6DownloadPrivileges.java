import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ArrayNode;
import com.fasterxml.jackson.databind.node.ObjectNode;

import java.util.ArrayList;

public class http_6DownloadPrivileges {
    public static void main(String[] args) {
        String url = WgWebapi.testUrl;         //"http://localhost:61080/";
        int controllerSN = WgWebapi.testControllerSN; //451000003;

        WgWebapi.logInfo("GetPrivilege");
        String op = "GetPrivilege";
        int privilegenum = -1;  //First Get Total Of Privileges
        try {
            op = "GetPrivilegeTotal";
            ObjectMapper mapper = new ObjectMapper();
            ObjectNode webcmd = mapper.createObjectNode();
            webcmd.put("jsonrpc", "2.0");
            webcmd.put("method", "GetPrivilegeTotal");
            ArrayNode params = webcmd.putArray("params");
            ObjectNode param = mapper.createObjectNode();
            param.put("ControllerSN", controllerSN);
            params.add(param);
            webcmd.put("id", 4003);

            String body = webcmd.toString();
            WgWebapi webapi = new WgWebapi();
            String strResult = webapi.PushToWebWithjson(url,body);

            if ( strResult.length() == 0)
            {
                WgWebapi.logInfo("Communication Failed!");
            }
            else
            {
//                WgWebapi.logInfo((new ObjectMapper()).readTree(strResult).toPrettyString()); //.toString());
                boolean bvalid = webapi.successIsTrue(strResult);
                if (bvalid) {
                    WgWebapi.logInfo(String.format("%d %s  %s ", controllerSN, op,  "Success." ));
                }
                else
                {
                    WgWebapi.logInfo(String.format("%d %s  %s ", controllerSN, op, "Failed..."));
                }
                if (bvalid) {
                    ObjectMapper objectMapper = new ObjectMapper();
                    JsonNode jsonNode = objectMapper.readTree(strResult);
                    JsonNode result = jsonNode.get("result");
                    privilegenum = result.get("PrivilegeTotal").asInt();
                }
            }
        } catch (Exception e) {
            throw new RuntimeException(e);
        }
        if (privilegenum <0)
        {
            return;
        }
        if (privilegenum == 0)
        {
            WgWebapi.logInfo("TotalOfPrivileges: " + "0");
            return;
        }
        WgWebapi.logInfo("TotalOfPrivileges: " + String.valueOf(privilegenum));
        ArrayList arrPrivileges = new ArrayList<>();
        op = "GetPrivilege";
        try {

            ObjectMapper mapper = new ObjectMapper();
            ObjectNode webcmd = mapper.createObjectNode();
            webcmd.put("jsonrpc", "2.0");
            webcmd.put("method", "GetPrivilege");
            ArrayNode params = webcmd.putArray("params");
            ObjectNode param = mapper.createObjectNode();
            param.put("ControllerSN", controllerSN);
            params.add(param);
            webcmd.put("id", 4005);

            int timeout = 3000;
            if (privilegenum >= 600)
            {
                timeout = privilegenum * 5 + timeout;  //控制 5ms 一个 [另加多3秒]
                WgWebapi.logInfo(String.format("it takes about %d seconds", privilegenum * 5 / 1000));
            }
            String body = webcmd.toString();
            WgWebapi webapi = new WgWebapi();
            String strResult = webapi.PushToWebWithjson(url,body,timeout);
            if ( strResult.length() == 0)
            {
                WgWebapi.logInfo("Communication Failed!");
            }
            else
            {
//                WgWebapi.logInfo((new ObjectMapper()).readTree(strResult).toPrettyString()); //.toString());
                boolean bvalid = webapi.successIsTrue(strResult);
                if (bvalid) {
                    WgWebapi.logInfo(String.format("%d %s  %s ", controllerSN, op,  "Success." ));
                }
                else
                {
                    WgWebapi.logInfo(String.format("%d %s  %s ", controllerSN, op, "Failed..."));
                }
                if (bvalid)
                {
                    ObjectMapper objectMapper = new ObjectMapper();
                    JsonNode jsonNode = objectMapper.readTree(strResult);
                    JsonNode result = jsonNode.get("result");
                    int privnum = result.get("GotPrivilegeNumber").asInt();
                    WgWebapi.logInfo("NumberOfPrivilegesDownloaded: " + String.valueOf(privnum));
                    if (privnum > 0)
                    {
                        ArrayNode  arrRecords = result.withArray("RecordInformation");
//                        JsonNode jrec;
//                        for (int i = 0; i < arrRecords.size(); i++)
//                        {
//                            jrec = arrRecords.get(i);
//                            Object[] subItems = new Object[] {
//                                    jrec.get("ID").asInt(),
//                                    jrec.get("CardNO").asLong(),
//                                    jrec.get("BeginDateTime").asText(),
//                                    jrec.get("EndDateTime").asText(),
//                                    jrec.get("Door1TimeProfileID").asInt(),
//                                     jrec.get("Door2TimeProfileID").asInt(),
//                                     jrec.get("Door3TimeProfileID").asInt(),
//                                    jrec.get("Door4TimeProfileID").asInt()
//                            };
//                            arrPrivileges.add(subItems);
//
//                        }
                        WgWebapi.logInfo("Show the last 20 records....");
                        int start = 0;
                        if (arrRecords.size()>20)
                            start =arrRecords.size()-20;
                        for (;start<arrRecords.size(); start++) {
                            //WgWebapi.logInfoInJsonWithoutTime(arrRecords.get(start).toPrettyString());
                            WgWebapi.logInfoWithTime(arrRecords.get(start).toString(), false);
                        }
                        WgWebapi.logInfo("NumberOfPrivilegesDownloaded: " + String.valueOf(privnum));
                    }
                }
            }
        } catch (Exception e) {
            throw new RuntimeException(e);
        }
    }
}