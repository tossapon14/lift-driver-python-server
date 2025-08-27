import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ArrayNode;
import com.fasterxml.jackson.databind.node.ObjectNode;

import java.time.LocalDate;
import java.time.format.DateTimeFormatter;
import java.util.ArrayList;

public class http_3cDownloadRecordsByTime {
    public static void main(String[] args) {
        String url = WgWebapi.testUrl;         //"http://localhost:61080/";
        int controllerSN = WgWebapi.testControllerSN; //451000003;

        WgWebapi.logInfo("Prepare Downloading...");
        String op = "DownloadSwipe";

        int maxtime = 300000 / 1000;
        int runtimes = 1;
        int totalrecords = 0;
        Boolean bFinished = false;
        int newestIndex = 1;
        ArrayList arrSwipeRecords = new ArrayList(); //
        String formatStr = "yyyy-MM-dd 00:00:00";
        LocalDate now = LocalDate.now();
        DateTimeFormatter dateTimeFormatter = DateTimeFormatter.ofPattern(formatStr);
        String startTime = now.format(dateTimeFormatter);
//        String startTime = "2022-05-19 08:19:59";  //dtpActivate.Value.ToString("yyyy-MM-dd ") + dateBeginHMS1.Value.ToString("HH:mm:ss");
        String endTime = "2099-12-31 23:59:59";   //dtpDeactivate.Value.ToString("yyyy-MM-dd ") + dateEndHMS1.Value.ToString("HH:mm:ss");
        while (runtimes++ < maxtime) {
            try {
                ObjectMapper mapper = new ObjectMapper();
                ObjectNode webcmd = mapper.createObjectNode();
                webcmd.put("jsonrpc", "2.0");
                webcmd.put("method", "DownloadSwipe");
                ArrayNode params = webcmd.putArray("params");
                ObjectNode param = mapper.createObjectNode();
                param.put("ControllerSN", controllerSN);
                param.put("RecordNumberAtEveryTime", 1000);
                param.put("GotRecordLastIndex", newestIndex);
                param.put("BeginDateTime", startTime);
                param.put("EndDateTime", endTime);
                params.add(param);
                webcmd.put("id", 3001);

                String body = webcmd.toString();
                WgWebapi webapi = new WgWebapi();
                String strResult = webapi.PushToWebWithjson(url, body, 6000);

                if (strResult.length() == 0) {
                    WgWebapi.logInfo("Communication Failed!");
                    break;
                } else {
                    WgWebapi.logInfo((new ObjectMapper()).readTree(strResult).toPrettyString()); //.toString());
                    boolean bvalid = webapi.successIsTrue(strResult);
                    if (bvalid) {
//                        WgWebapi.logInfo(String.format("%d %s  %s ", controllerSN, op, "Success."));
                    } else {
                        WgWebapi.logInfo(String.format("%d %s  %s ", controllerSN, op, "Failed..."));
                        break;
                    }
                    if (bvalid) {
//                        WgWebapi.logInfo(String.format("%d %s  %s ", controllerSN, op, "Success."));
                        ObjectMapper objectMapper = new ObjectMapper();
                        JsonNode jsonNode = objectMapper.readTree(strResult);
                        JsonNode result = jsonNode.get("result");
                        if (result != null) {
                            int gotnum = result.get("GetSwipeNumber").asInt();
                            if (gotnum > 0) {
                                newestIndex = result.get("LastSwipeIndex").asInt(); // (int)jObj["result"]["LastSwipeIndex"]; //"LastSwipeIndex": 46560,
                                totalrecords += gotnum;
                                ArrayNode jarrRecords = result.withArray("RecordInformation");
//                        WgWebapi.logInfoInJson(arrDoor.toPrettyString());
                                for (int i = 0; i < jarrRecords.size(); i++) {
                                    JsonNode rec = jarrRecords.get(i);
                                    int recordtype = rec.get("RecordType").asInt();
                                    String info = "";
                                    info += String.format("Index = %d,", rec.get("RecordIndex").asInt());
                                    info += String.format("Time = %s,", rec.get("Time").asText());
                                    info += String.format("Description = %s,", rec.get("Description").asText());
                                    info += String.format("CardNO = %d,", rec.get("CardNO").asLong());
                                    info += String.format("DoorNO = %d,", rec.get("DoorNO").asInt());
                                    info += String.format("InExit = %s,", rec.get("InExit").asText());
                                    info += String.format("Valid = %s,", rec.get("Valid").asText());

                                    if (!info.isEmpty())
                                        arrSwipeRecords.add(info);
                                }
                            }
                            if (gotnum < 1000) {
                                WgWebapi.logInfo(String.format("%d %s   NumberOfRecords= %d, IndexOfTheLastRecord = %d, data stored in arrSwipeRecords",
                                        controllerSN, "Downloading Swipe Finished", totalrecords, newestIndex));
                                bFinished = true;
                                break;
                            }
                        }
                    }
                }
            } catch (Exception e) {
                throw new RuntimeException(e);
            }
        }
//        if (bFinished)
//        {
//            if (newestIndex > 0)
//            {
//                //Delete the downloaded records
//                try {
//
//                    ObjectMapper mapper = new ObjectMapper();
//                    ObjectNode webcmd = mapper.createObjectNode();
//                    webcmd.put("jsonrpc", "2.0");
//                    webcmd.put("method", "ConfirmGotSwipe");
//                    ArrayNode params = webcmd.putArray("params");
//                    ObjectNode param = mapper.createObjectNode();
//                    param.put("ControllerSN", controllerSN);
//                    param.put("LastSwipeIndex", newestIndex);
//                    params.add(param);
//                    webcmd.put("id", 3002);
//
//
//                    String body = webcmd.toString();
//                    WgWebapi webapi = new WgWebapi();
//                    String strResult = webapi.PushToWebWithjson(url,body);
//                    if ( strResult.length() == 0)
//                    {
//                        WgWebapi.logInfo("Communication Failed!");
//                    }
//                    else
//                    {
//                        WgWebapi.logInfo((new ObjectMapper()).readTree(strResult).toPrettyString()); //.toString());
//                        boolean bvalid = webapi.successIsTrue(strResult);
//                        op = "Download, Confirm the Downloaded Records";
//                        if (bvalid) {
//                            WgWebapi.logInfo(String.format("%d %s  %s ", controllerSN, op,  "Success." ));
//                        }
//                        else
//                        {
//                            WgWebapi.logInfo(String.format("%d %s  %s ", controllerSN, op, "Failed..."));
//                        }
//                    }
//                } catch (Exception e) {
//                    throw new RuntimeException(e);
//                }
//            }
//            WgWebapi.logInfo("Show the last 20 records....");
//            int start = 0;
//            if (arrSwipeRecords.size()>20)
//                start =arrSwipeRecords.size()-20;
//            for (;start<arrSwipeRecords.size(); start++)
//                WgWebapi.logInfoWithTime((String) (arrSwipeRecords.get(start)),false);
//        }
    }
}
