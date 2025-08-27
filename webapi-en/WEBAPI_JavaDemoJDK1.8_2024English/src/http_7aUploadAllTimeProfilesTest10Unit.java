import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ArrayNode;
import com.fasterxml.jackson.databind.node.ObjectNode;

public class http_7aUploadAllTimeProfilesTest10Unit {
    public static void main(String[] args) {
        String url = WgWebapi.testUrl;         //"http://localhost:61080/";
        int controllerSN = WgWebapi.testControllerSN; //451000003;

        String op = "UploadAllTimeProfiles";

        int timesegnum  = 10;                  //Total
        String startTime = "2022-05-10";  //dtpActivate.Value.ToString("yyyy-MM-dd ") + dateBeginHMS1.Value.ToString("HH:mm:ss");
        String endTime = "2099-12-31";   //dtpDeactivate.Value.ToString("yyyy-MM-dd ") + dateEndHMS1.Value.ToString("HH:mm:ss");

        WgWebapi.logInfo(String.format("UploadAllTimeProfiles Test %d Units",timesegnum));
        WgWebapi.logInfo("         Allow Upload 253 TimeProfiles (2-254): ");
        try {

            ObjectMapper mapper = new ObjectMapper();
            ObjectNode webcmd = mapper.createObjectNode();
            webcmd.put("jsonrpc", "2.0");
            webcmd.put("method", "UploadAllTimeProfiles");

            ArrayNode params = webcmd.putArray("params");
            ObjectNode param = mapper.createObjectNode();
            param.put("ControllerSN", controllerSN);

            ArrayNode arrSegs = param.putArray("TimeProfile");
            //创建10个权限
            for (int i = 2; i < timesegnum+2; i++) {
                ObjectNode seg = mapper.createObjectNode();
                seg.put("TimeProfileID", i);
                seg.put("BeginDate", startTime);
                seg.put("EndDate", endTime);
                seg.put("Mon", 1);
                seg.put("Tue", 1);
                seg.put("Wed", 1);
                seg.put("Thu", 1);
                seg.put("Fri", 1);
                seg.put("Sat", 1);
                seg.put("Sun", 1);
                seg.put("TimeZone1BeginTime", "08:30");
                seg.put("TimeZone1EndTime", "12:00");
                seg.put("TimeZone2BeginTime", "14:00");
                seg.put("TimeZone2EndTime", "17:30");
                seg.put("TimeZone3BeginTime", "00:00");
                seg.put("TimeZone3EndTime", "00:00");
                seg.put("NextLinkedTimeProfileID", 0);
                arrSegs.add(seg);
            }
            params.add(param);
            webcmd.put("id", 5001);

            String body = webcmd.toString();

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