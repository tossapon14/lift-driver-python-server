import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ArrayNode;
import com.fasterxml.jackson.databind.node.ObjectNode;

public class http_999_2022UARTTransparentTransmission {
    public static void main(String[] args) {
        String url = WgWebapi.testUrl;         //"http://localhost:61080/";
        int controllerSN = WgWebapi.testControllerSN; //451000003;

        WgWebapi.logInfo("SerialPortTransparentTransmission");
        String op = "SerialPortTransparentTransmission";
        try {

            ObjectMapper mapper = new ObjectMapper();
            ObjectNode webcmd = mapper.createObjectNode();
            webcmd.put("jsonrpc", "2.0");
            webcmd.put("method", "SerialPortTransparentTransmission");
            ArrayNode params = webcmd.putArray("params");
            ObjectNode param = mapper.createObjectNode();
            param.put("ControllerSN", controllerSN);
            //param.put("HexCommandPacket", "17400000FFFFFFFF01");
            param.put("HexCommandPacket", "7E 05 41 00 1C 58 EF 7E 05 41 00 0B 4F EF 7E 05 41 00 05 41 EF 7E 05 41 00 1D 59 EF 7E 05 41 00 1E 5A EF");
            params.add(param);
            webcmd.put("id", 3002);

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
            }
        } catch (Exception e) {
            throw new RuntimeException(e);
        }
    }
}