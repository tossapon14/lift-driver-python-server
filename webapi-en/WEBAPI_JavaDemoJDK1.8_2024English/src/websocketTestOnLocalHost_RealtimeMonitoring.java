import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ArrayNode;
import com.fasterxml.jackson.databind.node.ObjectNode;

import java.net.URI;
import java.text.ParseException;
import java.text.SimpleDateFormat;
import java.util.LinkedList;
import java.util.Queue;

public class websocketTestOnLocalHost_RealtimeMonitoring
{
    /**
     * The echo server on websocket.org.
     */
    private static final String SERVER = "ws://192.168.1.100:61081"; //1001 websocket service ip/port
//    private static final String SERVER = "ws://webapi.wiegand.com.cn:61081";  //---

    /**
     * The timeout value in milliseconds for socket connection.
     */
    private static final int TIMEOUT = 5000;

    private static Queue<String> queue=new LinkedList<String>();  //1001 data buffer

    static int wsRunning = 0;  //The timeout for reconnecting and establishing a connection after a connection failure is 2 seconds
    /**
     * The entry point of this command line application.
     */
    public static void main(String[] args) throws Exception
    {
        WgWebapi.logInfo("During testing, the default: * * Illegal card remote open door; ** Transparent QR code remote open door------****");
        WgWebapi.logInfo("Add corresponding business logic to control during online!!!");
        while(true)  //---
        {
            if (wsRunning==0) {
                WgWebapi.logInfo("try connect to ws server " + SERVER);
                WebSocket webSocket = new WebSocket(new URI(SERVER));
                webSocket.queue = queue;
                webSocket.connect();
                Thread.sleep(2000);
                if (webSocket.isOpen())
                {
                    wsRunning = 1;
                    int chkcount = 0;
                    long heartcycle = 120 * 1000;  //Communicate with 1001CloudServer within 2 minutes Otherwise, shut down and restart
                    long endTicks = System.currentTimeMillis() + heartcycle;
                    while (endTicks > System.currentTimeMillis())  //(text = in.readLine()) != null)
                    {
                        if (!queue.isEmpty()) {
                            dealDataFrom1001Server(webSocket);  //Processing data from 1001CloudServer
                            endTicks = System.currentTimeMillis() + heartcycle;  //Refresh timeout point
                        } else {
                            try {
                                Thread.sleep(10);
                                chkcount++;
                                if (chkcount>1000)
                                {
                                    chkcount = 0;
                                    if (!webSocket.isOpen())
                                    {
                                        break;
                                    }
                                }
                            } catch (InterruptedException e) {
                                e.printStackTrace();
                            }
                        }
                    }
                    webSocket.close();
                    WgWebapi.logInfo("The channel with the server has been closed");
                }
                if (!webSocket.isClosed())
                {
                    webSocket.close();
                }
                wsRunning = 0;
            }
            //loop
            try {
                Thread.sleep(5000);
            } catch (InterruptedException e) {
                e.printStackTrace();
            }
        }

    }

    static  void dealDataFrom1001Server(WebSocket ws)  //deal data information
    {
        String msg;
        try {
            synchronized (queue) {
                msg = queue.poll();
            }
            ObjectMapper infojsn = new ObjectMapper();
            JsonNode node = infojsn.readTree(msg);
            if (!node.findPath("RefreshTime").isMissingNode()) { //----
                //Door synchronization information: Door status
                WgWebapi.logInfo("Timed push information (default 30 second cycle) door status");
                WgWebapi.logInfoInJson(msg);
                for(int i=0; i<node.size(); i++)
                {
                    //Return Information
                    //    [{
                    //        "SN": 225043096,
                    //            "Door1#": "Open",
                    //            "Door2#": "Open",
                    //            "RefreshTime": "2021-12-03 10:10:38"
                    //    }]
                    JsonNode doorinfo = node.get(i);
                    SimpleDateFormat sdf = new SimpleDateFormat("yyyy-MM-dd hh:mm:ss");
                    java.util.Date refreshtime = sdf.parse(doorinfo.get("RefreshTime").asText());
                    java.util.Date curtime =new  java.util.Date();
                    int controllerSN = doorinfo.get("SN").asInt();
                    if (Math.abs(refreshtime.getTime()-curtime.getTime())> 60*1000)  //communication failed 
                    {
                        WgWebapi.logInfo(String.format("ControllerSN = %d communication failed???", controllerSN));
                    }
                    //doorinfo.get("Door1#"); //Get Door Status
                }
            }
            else {
                WgWebapi.logInfoInJson(msg); //----
                //Record information
                //            [
                //            {
                //                "SN": 225043096,
                //                    "RecordIndex": 194787,
                //                    "RecordType": 1,
                //                    "Description": "Swipe",
                //                    "CardNO": 12800026,
                //                    "DoorNO": 1,
                //                    "InExit": "In",
                //                    "Valid": "Pass",
                //                    "Time": "2021-12-03 10:12:26"
                //            }
                //            ]
                for (int i = 0; i < node.size(); i++) {
                    JsonNode recinfo = node.get(i);
                    if (!recinfo.findPath("RecordType").isMissingNode()) {
                        if (recinfo.get("RecordType").asInt() == 1) {  //Only focus on swipe records
                            //new record information
                            if (recinfo.get("Valid").asText().equals("Forbidden"))  //no pass
                            {
                                //???????????????? Issue VirtualCardNO door opening command according to customer rules ???????????????????????????????
                                int controllerSN = recinfo.get("SN").asInt();
                                long vcard = recinfo.get("CardNO").asLong();
                                int doorNO = recinfo.get("DoorNO").asInt();
                                String inout = recinfo.get("InExit").asText();


                                ObjectMapper mapper = new ObjectMapper();
                                ObjectNode webcmd = mapper.createObjectNode();
                                webcmd.put("jsonrpc", "2.0");
                                webcmd.put("method", "RemoteOpenDoor");
                                ArrayNode params = webcmd.putArray("params");
                                ObjectNode param = mapper.createObjectNode();
                                param.put("ControllerSN", controllerSN);
                                param.put("DoorNO", doorNO);
                                param.put("InExit", inout.equals("In") ? 1 : 2);
                                param.put("VirtualCardNO", vcard);
                                params.add(param);
                                webcmd.put("id", 1001);
                                ws.send(webcmd.toString());  //remote open door with virtual cardNO
                                WgWebapi.logInfo(String.format("Issue remote door opening command for invalid card - SN=%d, swipe card number=%d", controllerSN, vcard));
                            }
                        } else if (recinfo.get("RecordType").asInt() == 2) {  //remote open door
                            if (recinfo.get("Description").asText().indexOf("RemoteOpenDoor") > 0) {
                                int controllerSN = recinfo.get("SN").asInt();
                                long vcard = recinfo.get("CardNO").asLong();
                                int doorNO = recinfo.get("DoorNO").asInt();
                                WgWebapi.logInfo(String.format("Remote door opening successful - card number=%d, SN=%d, door number=%d", vcard,controllerSN, doorNO));
                            }
                        }
                    }
                    else if (!recinfo.findPath("PrimitHexData").isMissingNode())  //Transparent data transmission
                    {
                        //QRCode
                        String qrinfoHex = recinfo.get("PrimitHexData").asText();
                        String qrinfo = recinfo.get("ConvertedToString").asText();

                        //?????????????????Perform the door opening operation after analyzing the QR code
                        int controllerSN = recinfo.get("SN").asInt();
                        int doorNO = recinfo.get("DoorNO").asInt();
                        long vcard = 9001002001l; //Virtual CardNO  recinfo.get("CardNO").asLong();
                        String inout = recinfo.get("InExit").asText();

                        ObjectMapper mapper = new ObjectMapper();
                        ObjectNode webcmd = mapper.createObjectNode();
                        webcmd.put("jsonrpc", "2.0");
                        webcmd.put("method", "RemoteOpenDoor");
                        ArrayNode params = webcmd.putArray("params");
                        ObjectNode param = mapper.createObjectNode();
                        param.put("ControllerSN", controllerSN);
                        param.put("DoorNO", doorNO);
                        param.put("InExit", inout.equals("In") ? 1 : 2);
                        param.put("VirtualCardNO", vcard);
                        params.add(param);
                        webcmd.put("id", 1001);
                        ws.send(webcmd.toString());  //remote open door with virtual cardNO
                        WgWebapi.logInfo(String.format("Issue remote door opening command for QR code - QR code information=%s, VirtualCardNO=%d, SN=%d, doorNO=%d",qrinfo, vcard, controllerSN, doorNO));
                    }
                }
            }
            //logInfo((new ObjectMapper()).readTree(info).toPrettyString());
        } catch (JsonProcessingException e) {
            //throw new RuntimeException(e);
        } catch (ParseException e) {
            //throw new RuntimeException(e);
        }
    }

}