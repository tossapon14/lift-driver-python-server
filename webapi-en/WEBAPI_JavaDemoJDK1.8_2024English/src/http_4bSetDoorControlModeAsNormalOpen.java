import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ArrayNode;
import com.fasterxml.jackson.databind.node.ObjectNode;

public class http_4bSetDoorControlModeAsNormalOpen {
    public static void main(String[] args) {
        String url = WgWebapi.testUrl;         //"http://localhost:61080/";
        int controllerSN = WgWebapi.testControllerSN; //451000003;

        WgWebapi.logInfo("SetDoorControlMode");
        String op = "SetDoorControlMode";
        int doorno = 1;
        //String doorMode = "OnLine";
        String    doorMode = "NormalOpen";
        //    doorMode = "NormalClosed";
        int doordelay= 3;  //default 3seconds

        try {

            ObjectMapper mapper = new ObjectMapper();
            ObjectNode webcmd = mapper.createObjectNode();
            webcmd.put("jsonrpc", "2.0");
            webcmd.put("method", "SetDoorControlMode");
            ArrayNode params = webcmd.putArray("params");
            ObjectNode param = mapper.createObjectNode();
            param.put("ControllerSN", controllerSN);
            param.put("DoorNO", doorno);
            param.put("DoorControlMode", doorMode);
            param.put("OpenDelay(seconds)", doordelay);
            params.add(param);
            webcmd.put("id", 1004);


            String body = webcmd.toString();
            System.out.println((new ObjectMapper()).readTree(body).toPrettyString());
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