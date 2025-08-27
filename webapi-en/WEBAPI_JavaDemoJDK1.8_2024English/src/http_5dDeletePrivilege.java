import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ArrayNode;
import com.fasterxml.jackson.databind.node.ObjectNode;

public class http_5dDeletePrivilege {
    public static void main(String[] args) {
        String url = WgWebapi.testUrl;         //"http://localhost:61080/";
        int controllerSN = WgWebapi.testControllerSN; //451000003;

        String op = "DeletePrivilege";
        long cardno = 796840144;//9901230001l;         //Card NO

        WgWebapi.logInfo("DeletePrivilege");
        try {

            ObjectMapper mapper = new ObjectMapper();
            ObjectNode webcmd = mapper.createObjectNode();
            webcmd.put("jsonrpc", "2.0");
            webcmd.put("method", "DeletePrivilege");

            ArrayNode params = webcmd.putArray("params");
            ObjectNode param = mapper.createObjectNode();
            param.put("ControllerSN", controllerSN);

            ArrayNode arrprivs = param.putArray("Privilege");
            ObjectNode userpriv = mapper.createObjectNode();
            ArrayNode arrcard = userpriv.putArray("CardNO");
            arrcard.add(cardno);
            params.add(param);
            arrprivs.add(userpriv);

            webcmd.put("id", 4002);
            String body = webcmd.toString();
            System.out.println((new ObjectMapper()).readTree(body).toPrettyString());
            WgWebapi webapi = new WgWebapi();
            String strResult = webapi.PushToWebWithjson(url,body);  //add timeout

            if ( strResult.length() == 0)
            {
                WgWebapi.logInfo("Communication Failed!");
            }
            else
            {
                WgWebapi.logInfo((new ObjectMapper()).readTree(strResult).toPrettyString()); //Output received data in JSON format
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