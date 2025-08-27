import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ArrayNode;
import com.fasterxml.jackson.databind.node.ObjectNode;

import java.util.ArrayList;

public class http_7cDownloadTimeProfiles {
    public static void main(String[] args) {
        String url = WgWebapi.testUrl;         //"http://localhost:61080/";
        int controllerSN = WgWebapi.testControllerSN; //451000003;

        WgWebapi.logInfo("GetTimeProfiles");
        String op = "GetPrivilege";
        
        ArrayList arrPrivileges = new ArrayList<>();
        op = "GetTimeProfiles";
        try {

            ObjectMapper mapper = new ObjectMapper();
            ObjectNode webcmd = mapper.createObjectNode();
            webcmd.put("jsonrpc", "2.0");
            webcmd.put("method", "GetTimeProfiles");
            ArrayNode params = webcmd.putArray("params");
            ObjectNode param = mapper.createObjectNode();
            param.put("ControllerSN", controllerSN);
            params.add(param);
            webcmd.put("id", 4005);

            int timeout = 3000;
//
//            if (privilegenum >= 1000)
//            {
//                timeout = privilegenum * 4 + timeout;  //4ms per one
//                WgWebapi.logInfo(String.format("it takes about %d seconds", privilegenum * 4 / 1000));
//            }
            String body = webcmd.toString();
            WgWebapi webapi = new WgWebapi();
            String strResult = webapi.PushToWebWithjson(url,body,timeout);
            if ( strResult.length() == 0)
            {
                WgWebapi.logInfo("Communication Failed!");
            }
            else
            {
                WgWebapi.logInfo((new ObjectMapper()).readTree(strResult).toPrettyString()); //.toString());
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
                    int segnum = result.get("GotTimeProfileNumber").asInt();
                    WgWebapi.logInfo("NumberOfTimeProfilesDownloaded: " + String.valueOf(segnum));
                    if (segnum > 0)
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
                        WgWebapi.logInfo("NumberOfTimeProfilesDownloaded: " + String.valueOf(segnum));
                    }
                }
            }
        } catch (Exception e) {
            throw new RuntimeException(e);
        }
    }
}