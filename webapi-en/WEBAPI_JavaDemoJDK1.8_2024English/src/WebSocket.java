import org.java_websocket.client.WebSocketClient;
import org.java_websocket.handshake.ServerHandshake;

import java.net.URI;
import java.util.Queue;

/**
 * socket(client)
 */
public class WebSocket extends WebSocketClient {

    public Queue<String> queue;
    public WebSocket(URI serverUri) {
        super(serverUri);
    }
    //    /**
//     *  demo
//     * @param args
//     * @throws URISyntaxException
//     * @throws InterruptedException
//     */
//    public static void main(String[] args) throws URISyntaxException, InterruptedException {
//        String url = "ws://127.0.0.1:8080/socket/websocket/1233435";
//        SocketClient client = new SocketClient(new URI(url));
//        client.connect();
//        Thread.sleep(5000);
//        System.out.println(client.isOpen());
//        client.send("---");
//        client.close();
//    }
    @Override
    public void onOpen(ServerHandshake serverHandshake) {
//        WgWebapi.logInfo("SocketClient:------open socket--------");
    }
    @Override
    public void onMessage(String s) {
//        WgWebapi.logInfo("SocketClient:-----receive-----"+s);
        synchronized (queue) {
            queue.offer(s);  //1001 Data Buffer
        }
    }
    @Override
    public void onClose(int i, String s, boolean b) {
//        WgWebapi.logInfo("SocketClient:----close socket");
    }
    @Override
    public void onError(Exception e) {
//        WgWebapi.logInfo("SocketClient|onError[error]:e={}" + e.getMessage());
    }
}


