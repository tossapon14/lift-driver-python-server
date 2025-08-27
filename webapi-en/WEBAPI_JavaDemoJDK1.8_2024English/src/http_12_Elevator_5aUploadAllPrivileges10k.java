import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ArrayNode;
import com.fasterxml.jackson.databind.node.ObjectNode;

public class http_12_Elevator_5aUploadAllPrivileges10k {
    public static void main(String[] args) {
        String url = WgWebapi.testUrl;         //"http://localhost:61080/";
        int controllerSN = WgWebapi.testControllerSN; //451000003;

        String op = "UploadAllPrivileges";

        long cardnoStart = 1230001;         //Card NO start
        int total  = 10000;                  //Total Cards

        String startTime = "2022-05-10 00:00:00";  //dtpActivate.Value.ToString("yyyy-MM-dd ") + dateBeginHMS1.Value.ToString("HH:mm:ss");
        String endTime = "2099-12-31 23:59:59";   //dtpDeactivate.Value.ToString("yyyy-MM-dd ") + dateEndHMS1.Value.ToString("HH:mm:ss");

        WgWebapi.logInfo(String.format("UploadAllPrivileges %d",total));
        try {

            ObjectMapper mapper = new ObjectMapper();
            ObjectNode webcmd = mapper.createObjectNode();
            webcmd.put("jsonrpc", "2.0");
            webcmd.put("method", "UploadAllPrivileges");

            ArrayNode params = webcmd.putArray("params");
            ObjectNode param = mapper.createObjectNode();
            param.put("ControllerSN", controllerSN);

            ArrayNode arrprivs = param.putArray("Privilege");
            int[] floors = {1,2,3,4,40};  //FloorsAllowedToReach
            //
            for (int i = 0; i < total; i++)
            {
                ObjectNode userpriv = mapper.createObjectNode();
                ArrayNode arrcard = userpriv.putArray("CardNO");
                arrcard.add(cardnoStart);
                userpriv.put("BeginDateTime", startTime);
                userpriv.put("EndDateTime", endTime);
                userpriv.put("Door1TimeProfileID", 1);
                ArrayNode arrfloors = userpriv.putArray("AllowFloorsNO");
                for (int j=0; j< floors.length; j++)
                {
                    arrfloors.add(floors[j]);
                }
                userpriv.put("UserPassword", 0);
                arrprivs.add(userpriv);
                cardnoStart++;
            }
            params.add(param);
            webcmd.put("id", 4004);

            String body = webcmd.toString();

            int timeout = 3000;
            if (total >= 1000)
            {
                timeout = total*4 + timeout;  //4ms per one
                WgWebapi.logInfo(String.format("         It takes about %d seconds. If the difference is only at cardNO, it only takes %d seconds ", total*4 / 1000, total / 1000));
            }
            WgWebapi webapi = new WgWebapi();
            String strResult = webapi.PushToWebWithjson(url,body,timeout);  //add timeout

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