import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ArrayNode;
import com.fasterxml.jackson.databind.node.ObjectNode;

import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;

public class http_11_QRCode_CreateQRCodeOf12345678901 {
    public static void main(String[] args) {
        String url = WgWebapi.testUrl;         //"http://localhost:61080/";
        int controllerSN = WgWebapi.testControllerSN; //451000003;

        WgWebapi.logInfo("CreateQRCode");
        String op = "CreateQRCode";
        long cardno = 12345678901l;         //Card NO start
        int validMinute  = 10;              //valid time 10 minutes

        String formatStr = "yyyy-MM-dd HH:mm:ss";
        LocalDateTime now = LocalDateTime.now();
        now = now.plusMinutes(validMinute); //valid time 10 minutes
        DateTimeFormatter dateTimeFormatter = DateTimeFormatter.ofPattern(formatStr);
        String endTime = now.format(dateTimeFormatter);
//        endTime= "2029-12-31 23:59:00";
        try {

            ObjectMapper mapper = new ObjectMapper();
            ObjectNode webcmd = mapper.createObjectNode();
            webcmd.put("jsonrpc", "2.0");
            webcmd.put("method", "CreateQRCode");

            ArrayNode params = webcmd.putArray("params");
            ObjectNode param = mapper.createObjectNode();
            param.put("CardNO", cardno);
            param.put("EndDateTime", endTime);

            params.add(param);
            webcmd.put("id", 4003);
            String body = webcmd.toString();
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
                ObjectMapper objectMapper = new ObjectMapper();
                JsonNode jsonNode = objectMapper.readTree(strResult);
                JsonNode result = jsonNode.get("result");
                if (result.has("Reason"))
                {
                    WgWebapi.logInfo(String.format("Reason: %s",result.get("Reason").asText()));
                }
            }
        } catch (Exception e) {
            throw new RuntimeException(e);
        }
    }
}