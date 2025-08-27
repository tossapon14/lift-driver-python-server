import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ArrayNode;
import com.fasterxml.jackson.databind.node.ObjectNode;

public class http_12_Elevator_5dAllowFloorsNormalOpen {
    public static void main(String[] args) {
        String url = WgWebapi.testUrl;         //"http://localhost:61080/";
        int controllerSN = WgWebapi.testControllerSN; //451000003;

        WgWebapi.logInfo("FunctionConfig");
        String op = "FunctionConfig";
        int[] floors = {1,2,3,4,20};  //Floors NormalOpen
        //int[] floors = {0};  //Remove all
        try {

            ObjectMapper mapper = new ObjectMapper();
            ObjectNode webcmd = mapper.createObjectNode();
            webcmd.put("jsonrpc", "2.0");
            webcmd.put("method", "FunctionConfig");
            ArrayNode params = webcmd.putArray("params");
            ObjectNode param = mapper.createObjectNode();
            param.put("ControllerSN", controllerSN);
            ArrayNode arrfloors = param.putArray("AllowNormalOpenFloors");
            for (int i=0; i< floors.length; i++)
            {
                arrfloors.add(floors[i]);
            }
            params.add(param);
            webcmd.put("id", 1004);
            String body = webcmd.toString();
            WgWebapi.logInfo("Send Command:\r\n" + (new ObjectMapper()).readTree(body).toPrettyString());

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
            }
        } catch (Exception e) {
            throw new RuntimeException(e);
        }
    }
}