import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ArrayNode;
import com.fasterxml.jackson.databind.node.ObjectNode;

public class http_7dUploadHolidaysControl {
    public static void main(String[] args) {
        String url = WgWebapi.testUrl;         //"http://localhost:61080/";
        int controllerSN = WgWebapi.testControllerSN; //451000003;

        String op = "UploadHolidayControl";

        int timesegnum  = 2;                  //Total
        String startTime = "2022-05-10 00:00:00";  //dtpActivate.Value.ToString("yyyy-MM-dd ") + dateBeginHMS1.Value.ToString("HH:mm:ss");
        String endTime = "2099-12-31 23:59:00";   //dtpDeactivate.Value.ToString("yyyy-MM-dd ") + dateEndHMS1.Value.ToString("HH:mm:ss");


        WgWebapi.logInfo(String.format("UploadHolidayControl, Total=%d ",timesegnum*2));
        try {

            ObjectMapper mapper = new ObjectMapper();
            ObjectNode webcmd = mapper.createObjectNode();
            webcmd.put("jsonrpc", "2.0");
            webcmd.put("method", "UploadHolidayControl");

            ArrayNode params = webcmd.putArray("params");
            ObjectNode param = mapper.createObjectNode();
            param.put("ControllerSN", controllerSN);

            ArrayNode arrHolidays = param.putArray("Holiday(OffWork)");
            //创建2个
            for (int i = 0; i < timesegnum; i++) {
                ObjectNode seg = mapper.createObjectNode();
                seg.put("BeginDateTime", startTime);
                seg.put("EndDateTime", endTime);
                arrHolidays.add(seg);
            }
            ArrayNode arrWorkdays = param.putArray("NeedWork");  //Sunday,Saturday[Need work]--
            //创建2个
            for (int i = 0; i < timesegnum; i++) {
                ObjectNode seg = mapper.createObjectNode();
                seg.put("BeginDateTime", startTime);
                seg.put("EndDateTime", endTime);
                arrWorkdays.add(seg);
            }
            params.add(param);

            webcmd.put("id", 5001);

            String body = webcmd.toString();

            WgWebapi.logInfo(body);

            int timeout = 3000;
            if (timesegnum > 10)
            {
                timeout = timesegnum*200 + timeout;  //4ms per one
                WgWebapi.logInfo(String.format("it takes about %d seconds", timeout / 1000));
            }
            WgWebapi webapi = new WgWebapi();
            String strResult = webapi.PushToWebWithjson(url,body, timeout);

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