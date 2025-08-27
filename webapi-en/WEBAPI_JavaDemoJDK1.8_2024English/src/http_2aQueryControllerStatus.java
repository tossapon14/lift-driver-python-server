import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ArrayNode;
import com.fasterxml.jackson.databind.node.ObjectNode;

public class http_2aQueryControllerStatus {
    public static void main(String[] args) {
        String url = WgWebapi.testUrl;         //"http://localhost:61080/";
        int controllerSN = WgWebapi.testControllerSN; //451000003;

        WgWebapi.logInfo("QueryControllerStatus");
        String op = "QueryControllerStatus";
        int doorno = 1;
        try {
            ObjectMapper mapper = new ObjectMapper();
            ObjectNode webcmd = mapper.createObjectNode();
            webcmd.put("jsonrpc", "2.0");
            webcmd.put("method", "QueryControllerStatus");
            ArrayNode params = webcmd.putArray("params");
            ObjectNode param = mapper.createObjectNode();
            param.put("ControllerSN", controllerSN);
            params.add(param);
            webcmd.put("id", 1002);

            String body = webcmd.toString();
            WgWebapi webapi = new WgWebapi();
            String strResult = webapi.PushToWebWithjson(url,body);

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
                if (bvalid) {
//                    WgWebapi.logInfo(String.format("%d %s  %s ", controllerSN, op,  "Success." ));
                    ObjectMapper objectMapper = new ObjectMapper();
                    JsonNode jsonNode = objectMapper.readTree(strResult);
                    JsonNode result = jsonNode.get("result");
                    if (result != null)
                    {
                        JsonNode jcontrollerInfo = result.get("ControllerInformation");
                        String info = "";
                        info += String.format("ControllerTime = %s\r\n", jcontrollerInfo.get("Time").asText());
                        info += String.format("Door 1# Status = %s\r\n", jcontrollerInfo.get("Door1#").asText());
                        if (controllerSN > 200000000)
                            info += String.format("Door 2# Status = %s\r\n", jcontrollerInfo.get("Door2#").asText());
                        if (controllerSN > 400000000)
                        {
                            info += String.format("Door 3# Status = %s\r\n", jcontrollerInfo.get("Door3#").asText());
                            info += String.format("Door 4# Status = %s\r\n", jcontrollerInfo.get("Door4#").asText());

                        }
                        WgWebapi.logInfo(info);
                        ArrayNode arrDoor = jcontrollerInfo.withArray("LastSixRecords");
//                        WgWebapi.logInfoInJson(arrDoor.toPrettyString());
                        for (int i =0; i<arrDoor.size(); i++)
                        {
                            JsonNode rec = arrDoor.get(i);
                            int recordtype = rec.get("RecordType").asInt();
                            info = "";
                            if (i==0)
                                info += "The latest record\r\n";
                            info += String.format("Index = %d\r\n", rec.get("RecordIndex").asInt());
                            info += String.format("Time = %s\r\n", rec.get("Time").asText());
                            info += String.format("Description = %s\r\n", rec.get("Description").asText());
                            info += String.format("CardNO = %d\r\n", rec.get("CardNO").asLong());
                            info += String.format("DoorNO = %d\r\n", rec.get("DoorNO").asInt());
                            info += String.format("InExit = %s\r\n", rec.get("InExit").asText());
                            info += String.format("Valid = %s\r\n", rec.get("Valid").asText());
                            if (!info.isEmpty())
                                WgWebapi.logInfo(info);
                        }
                    }
                }
            }
        } catch (Exception e) {
            throw new RuntimeException(e);
        }
    }
}