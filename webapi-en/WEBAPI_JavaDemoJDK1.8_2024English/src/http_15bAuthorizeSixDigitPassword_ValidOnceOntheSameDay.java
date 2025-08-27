import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ArrayNode;
import com.fasterxml.jackson.databind.node.ObjectNode;

import java.text.SimpleDateFormat;
import java.util.Date;

public class http_15bAuthorizeSixDigitPassword_ValidOnceOntheSameDay {
    public static void main(String[] args) {
        String url = WgWebapi.testUrl;         //"http://localhost:61080/";
        int controllerSN = WgWebapi.testControllerSN; //451000003;

        String op = "AddEditPrivilege";

        long cardno = 123456;         //card no as 6 digits password

        String startTime = "2022-05-10 00:00:00";  //dtpActivate.Value.ToString("yyyy-MM-dd ") + dateBeginHMS1.Value.ToString("HH:mm:ss");
        String endTime = "2099-12-31 23:59:59";   //dtpDeactivate.Value.ToString("yyyy-MM-dd ") + dateEndHMS1.Value.ToString("HH:mm:ss");
        boolean chkOnlyforTheSameDay = true;
        boolean chkOnlyOnce = true;
        if (chkOnlyforTheSameDay)
        {
            startTime =new SimpleDateFormat("yyyy-MM-dd 00:00:00").format( new Date());
            endTime =new SimpleDateFormat("yyyy-MM-dd 23:59:59").format( new Date());
        }

        WgWebapi.logInfo("AddEditPrivileges  [Please enable SixDigitPasswordAsCardNO function in advance]");
        try {

            ObjectMapper mapper = new ObjectMapper();
            ObjectNode webcmd = mapper.createObjectNode();
            webcmd.put("jsonrpc", "2.0");
            webcmd.put("method", "AddEditPrivilege");

            ArrayNode params = webcmd.putArray("params");
            ObjectNode param = mapper.createObjectNode();
            param.put("ControllerSN", controllerSN);

            ArrayNode arrprivs = param.putArray("Privilege");
            ObjectNode userpriv = mapper.createObjectNode();
            ArrayNode arrcard = userpriv.putArray("CardNO");
            arrcard.add(cardno);
            userpriv.put("BeginDateTime", startTime);
            userpriv.put("EndDateTime", endTime);
            userpriv.put("Door1TimeProfileID", 1);
            userpriv.put("Door2TimeProfileID", 1);
            userpriv.put("Door3TimeProfileID", 1);
            userpriv.put("Door4TimeProfileID", 1);
            if (chkOnlyOnce)
            {
                userpriv.put("OnlyOnce", "Enabled");
            }

            arrprivs.add(userpriv);

            params.add(param);
            webcmd.put("id", 4001);
            String body = webcmd.toString();
            WgWebapi webapi = new WgWebapi();
            WgWebapi.logInfo("Send Command:\r\n" + (new ObjectMapper()).readTree(body).toPrettyString());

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