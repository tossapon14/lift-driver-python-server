using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Data;
using System.Drawing;
using System.Linq;
using System.Text;
using System.Windows.Forms;
using WebSocketSharp;
using System.Threading;
using Newtonsoft.Json.Linq;
using System.Collections;
using System.Diagnostics;

namespace WindowsFormsApp1webapi
{
    public partial class Form2RealMonitor_websocket : Form
    {
        public Form2RealMonitor_websocket()
        {
            InitializeComponent();
        }
        Boolean bStop = true;  
        Boolean bWSServerConnected = false; 
        private void btnStartRealMonitor_Click(object senderA, EventArgs eA)
        {
            if (!(backgroundWorker1.IsBusy))
            {
                lstDoors.Clear();
                arrSN.Clear();

                lblMonitorStatus.Text = "Monitoring...";
                lblMonitorStatus.BackColor = Color.Yellow;
                bStop = false;
                bWSServerConnected = false;
                //backgroundWorker1.RunWorkerAsync();
                this.backgroundWorker1.RunWorkerAsync(new object[] { txtHostIP.Text, int.Parse(txtWSPort.Text) });
            }

        }

        int seqid = 0;
        void logInfo(string info)
        {
            seqid++;
            txtlogInfo.AppendText(seqid.ToString() + ") ");
            txtlogInfo.AppendText(info);
            txtlogInfo.AppendText("\r\n");
        }

        private void Form2RealMonitor_websocket_Load(object sender, EventArgs e)
        {
            btnStartRealMonitor.PerformClick();
            this.WindowState = FormWindowState.Maximized;
            this.btnHTTP.Visible = false;

        }

        ArrayList arrSN = new ArrayList();
        delegate void dlgtdisplayNewestLog(string strResult);
        int recordcount = 0; 
        void dlgtdisplayNewestLogEntry(string strResult)
        {
            if (strResult.StartsWith("["))
            {
                JArray jinfo = JArray.Parse(strResult);
                if (jinfo.Count > 0)
                {
                    if (jinfo[0]["RefreshTime"] != null)
                    {
                        txtRegularlyPushInformation.Text = jinfo.ToString();
                        txtRefreshTime.Text = DateTime.Now.ToString("HH:mm:ss");
                        for (int i = 0; i < jinfo.Count; i++)
                        {

                            DateTime refreshtime = DateTime.Parse((string)jinfo[i]["RefreshTime"]);
                            DateTime curtime = DateTime.Now;
                            int controllerSN = (int)jinfo[i]["SN"];
                            if (Math.Abs(curtime.Subtract(refreshtime).TotalMilliseconds) > 60 * 1000)  
                            {
                                this.logInfo(DateTime.Now.ToString("HH:mm:ss ") + String.Format("Controller SN ={0} communication failed????", controllerSN));
                                txtlogInfo.ScrollToCaret();
                            }
                            else
                            {
                                if (txtControllerSN.Text.IsNullOrEmpty())
                                {
                                    this.txtControllerSN.Text = controllerSN.ToString(); 
                                }
                            }
                            if (controllerSN == 0)  
                            {
                                continue;
                            }
                            this.lstDoors.View = View.Tile;
                            if (arrSN.IndexOf(controllerSN) < 0)
                            {
                                arrSN.Add(controllerSN);
                                for (int j = 1; j <= (int)Math.Floor((decimal)controllerSN / 100000000); j++)
                                {
                                    ListViewItem itm = new ListViewItem();
                                    itm.Text = String.Format("{0}-{1}#", controllerSN, j);
                                    if (Math.Abs(curtime.Subtract(refreshtime).TotalMilliseconds) > 60 * 1000)  
                                    {
                                        itm.ImageIndex = 2; 
                                    }
                                    else
                                        if (((String)jinfo[i][String.Format("Door{0}#", j)]).Equals("Open"))
                                    {
                                        itm.ImageIndex = 0; 
                                    }
                                    else
                                    {
                                        itm.ImageIndex = 1; 
                                    }
                                    lstDoors.Items.Add(itm);
                                }
                            }
                            else
                            {
                                for (int j = 1; j <= (int)Math.Floor((decimal)controllerSN / 100000000); j++)
                                {
                                    string doorname = String.Format("{0}-{1}#", controllerSN, j);
                                    foreach (ListViewItem itm in lstDoors.Items)
                                    {
                                        if (doorname == itm.Text)
                                        {
                                            if (Math.Abs(curtime.Subtract(refreshtime).TotalMilliseconds) > 60 * 1000)  
                                            {
                                                itm.ImageIndex = 2;
                                            }
                                            else
                                                if (((String)jinfo[i][String.Format("Door{0}#", j)]).Equals("Open"))
                                            {
                                                itm.ImageIndex = 0; 
                                            }
                                            else
                                            {
                                                itm.ImageIndex = 1; 
                                            }
                                            break;
                                        }
                                    }
                                }
                            }

                        }
                    }
                    else
                    {
                        if ((this.dgvSwipe.RowCount > 1000)  
     && (this.chkAutoClearData.Checked))
                        {
                        }
                        else
                        {
                            txtNewRecords.AppendText(jinfo.ToString());
                            txtNewRecords.ScrollToCaret();
                        }
                        for (int i = 0; i < jinfo.Count; i++)
                        {
                            JObject recinfo = (JObject)jinfo[i];
                            if (recinfo["RecordType"] != null)
                            {
                                if ((int)recinfo["RecordType"] == 1)
                                {  
                                    if (((string)recinfo["Valid"]).Equals("Forbidden"))  
                                    {
                                        if (chkInvalidCardRemoteOpen.Checked)
                                        {
                                            int controllerSN = (int)recinfo["SN"];
                                            long vcard = (long)recinfo["CardNO"];
                                            int doorNO = (int)recinfo["DoorNO"];
                                            string inout = (string)recinfo["InExit"];

                                            JObject webcmd = new JObject();
                                            webcmd.Add(new JProperty("jsonrpc", "2.0"));
                                            webcmd.Add(new JProperty("method", "RemoteOpenDoor"));
                                            webcmd.Add(new JProperty("params", new JArray(
                                                new JObject(
                                                    new JProperty("ControllerSN", controllerSN),
                                                    new JProperty("DoorNO", doorNO),
                                                    new JProperty("InExit", inout.Equals("In") ? 1 : 2),
                                                    new JProperty("VirtualCardNO", vcard)
                                                    ))));
                                            webcmd.Add(new JProperty("id", 1001));

                                            lock (CmdQueue.SyncRoot)         
                                            {
                                                CmdQueue.Enqueue(webcmd.ToString());
                                            }
                                            this.logInfo(DateTime.Now.ToString("HH:mm:ss ") + String.Format("=>sends RemoteOpenDoor (InvalidCard) command -- SN={0}, CardNO ={1}", controllerSN, vcard));
                                            txtlogInfo.ScrollToCaret();
                                        }
                                    }
                                }
                                else if ((int)recinfo["RecordType"] == 2)
                                {  
                                    if (((string)recinfo["Description"]).IndexOf("RemoteOpenDoor") > 0)
                                    {
                                        int controllerSN = (int)recinfo["SN"];
                                        long vcard = (long)recinfo["CardNO"];
                                        int doorNO = (int)recinfo["DoorNO"];
                                        this.logInfo(String.Format("<== RemoteOpenDoor OK --CardNO={0}, SN={1}, DoorNO={2}", vcard, controllerSN, doorNO));
                                        txtlogInfo.ScrollToCaret();
                                    }
                                }

                                if ((this.dgvSwipe.RowCount > 1000)  
                                     && (this.chkAutoClearData.Checked))
                                {
                                }
                                else
                                {
                                    JObject jrec = recinfo;
                                    object[] subItems = new object[] {
                                         (int)jrec["SN"],
                                     (int)jrec["RecordIndex"],
                                     (Int64)jrec["CardNO"],
                                     (string)jrec["Time"],
                                     (int)jrec["DoorNO"],
                                     (string)jrec["InExit"],
                                     (string)jrec["Valid"],
                                     (string)jrec["Description"]
                                    };
                                    this.dgvSwipe.Rows.Insert(0, subItems);
                                }
                                recordcount++;  

                            }
                            else if (recinfo["PrimitHexData"] != null) 
                            {
                                string qrinfoHex = (string)recinfo["PrimitHexData"];
                                string qrinfo = (string)recinfo["ConvertedToString"];
                                if (chkQRCodeRemoteOpen.Checked)
                                {
                                    int controllerSN = (int)recinfo["SN"];
                                    int doorNO = (int)recinfo["DoorNO"];
                                    long vcard = 9001002001; 
                                    string inout = (string)recinfo["InExit"];
                                    JObject webcmd = new JObject();
                                    webcmd.Add(new JProperty("jsonrpc", "2.0"));
                                    webcmd.Add(new JProperty("method", "RemoteOpenDoor"));
                                    webcmd.Add(new JProperty("params", new JArray(
                                        new JObject(
                                            new JProperty("ControllerSN", controllerSN),
                                            new JProperty("DoorNO", doorNO),
                                            new JProperty("InExit", inout.Equals("In") ? 1 : 2),
                                            new JProperty("VirtualCardNO", vcard)
                                            ))));
                                    webcmd.Add(new JProperty("id", 1001));
                                    lock (CmdQueue.SyncRoot)         
                                    {
                                        CmdQueue.Enqueue(webcmd.ToString());
                                    }

                                    this.logInfo(DateTime.Now.ToString("HH:mm:ss ") + String.Format("==>sends RemoteOpenDoor (QRCode) command= {0}, SN={1} VirtualCardNO={2}, DoorNO={3}==> Send: {3}", qrinfo, controllerSN, vcard, doorNO, webcmd.ToString()));
                                    txtlogInfo.ScrollToCaret();
                                }
                            }
                        }
                    }
                }
            }
        }
        public void showResult(string strResult)  
        {
            try
            {
                this.Invoke(new dlgtdisplayNewestLog(dlgtdisplayNewestLogEntry), new object[] { strResult }); 
            }
            catch (Exception)
            {
                //throw;
            }

        }
        Queue RecQueue = new Queue();           
        private void backgroundWorker1_DoWork(object senderA, DoWorkEventArgs eA)
        {
            string IP = (string)((object[])(eA.Argument))[0]; 
            int wsport = (int)((object[])(eA.Argument))[1];
            while (!bStop)
            {
                bWSServerConnected = false;
                try
                {
                    using (var ws = new WebSocket(string.Format("ws://{0}:{1}", IP, wsport)))
                    {
                        // Set the WebSocket events.

                        ws.OnOpen += (sender, e) =>
                        {
                            JObject webcmd = new JObject();
                            webcmd.Add(new JProperty("jsonrpc", "2.0"));
                            webcmd.Add(new JProperty("method", "Refresh"));
                            webcmd.Add(new JProperty("id", 1001));
                            ws.Send(webcmd.ToString());
                        };

                        ws.OnMessage += (sender, e) =>
                        {
                            var fmt = "[WebSocket Message] {0}";
                            var body = !e.IsPing ? e.Data : "A ping was received.";
                            if (!e.IsPing)
                            {
                                string strResult = e.Data;

                                lock (RecQueue.SyncRoot)        
                                {
                                    RecQueue.Enqueue(strResult);                
                                }
                            }
                            bWSServerConnected = true;
                        };

                        ws.OnError += (sender, e) =>
                        {
                            var fmt = "[WebSocket Error] {0}";

                        };

                        ws.OnClose += (sender, e) =>
                        {
                            var fmt = "[WebSocket Close ({0})] {1}";

                        };

                        // Connect to the server.
                        ws.Connect();
                        int checkAlive = 0;
                        DateTime dtcheck = DateTime.Now;
                        while (!bStop)
                        {
                            if (CmdQueue.Count > 0)
                            {
                                string cmd = "";
                                lock (CmdQueue.SyncRoot)         
                                {
                                    cmd = (string)CmdQueue.Dequeue();
                                }
                                ws.Send(cmd);
                                continue;
                            }
                            Thread.Sleep(10);
                            checkAlive++;
                            if (DateTime.Now > dtcheck)
                            {
                                dtcheck = DateTime.Now.AddSeconds(15);
                                checkAlive = 0;
                                if (!ws.IsAlive)  
                                {
                                    break;
                                }
                            }
                        }
                    }
                }
                catch (Exception ex)
                {
                    Console.WriteLine(ex.ToString());
                    Thread.Sleep(100);
                }
                Thread.Sleep(5000); 

            }
        }
        Queue CmdQueue = new Queue();          
        private void btnRemoteOpenVirtualCard_Click(object sender, EventArgs e)
        {
            if (bStop)
            {
                MessageBox.Show("Start Monitor");
                return;
            }

            this.txtControllerSN.Text = this.txtControllerSN.Text.Replace(",", ""); 
            if (string.IsNullOrEmpty(this.txtControllerSN.Text))
            {
                MessageBox.Show("Please Input Controller SN...");
                return;
            }
            int controllerSN = int.Parse(this.txtControllerSN.Text);
            int doorno = int.Parse(txtDoorNO.Text);
            int vcard = int.Parse(txtVirtualCardNO.Text);
            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "RemoteOpenDoor"));
            webcmd.Add(new JProperty("params", new JArray(
                new JObject(
                    new JProperty("ControllerSN", controllerSN),
                    new JProperty("DoorNO", doorno),
                    new JProperty("InExit", int.Parse(txtInExit.Text)),
                    new JProperty("VirtualCardNO", vcard)
                    ))));
            webcmd.Add(new JProperty("id", 1001));
            lock (CmdQueue.SyncRoot)         
            {
                CmdQueue.Enqueue(webcmd.ToString());
            }
            this.logInfo(DateTime.Now.ToString("HH:mm:ss ") + String.Format("=>Button sends RemoteOpenDoor command -- SN={0}, virtual CardNO ={1}", controllerSN, vcard));
        }

        private void btnSelectTestCloudServer_Click(object sender, EventArgs e)
        {
            if (backgroundWorker1.IsBusy)
            {
                MessageBox.Show("Please Stop Monitor in advace...");
                return;
            }
            this.txtHostIP.Text = "webapi.wiegand.com.cn";
            this.txtWSPort.Text = "61081";
            this.txtControllerSN.Text = "253118302";

            this.arrSN.Clear();
            this.lstDoors.Items.Clear();
            this.btnStartRealMonitor.PerformClick();
        }

        private void btnStop_Click(object sender, EventArgs e)
        {
            bStop = true;
            lblMonitorStatus.Text = "Monitor Stop...";
            lblMonitorStatus.BackColor = this.BackColor;
        }

        private void btnRefresh_Click(object sender, EventArgs e)
        {
            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "Refresh"));
            webcmd.Add(new JProperty("id", 1001));
            lock (CmdQueue.SyncRoot)         
            {
                CmdQueue.Enqueue(webcmd.ToString());
            }
        }

        private void btnHTTP_Click(object sender, EventArgs e)
        {
            Form1webapi dfrm = new Form1webapi();
            dfrm.Show();
        }

        private void timer1_Tick(object sender, EventArgs e)
        {
            if (bWSServerConnected)
            {
                this.label7.Text = "ws connected";
                this.label7.ForeColor = Color.White;
                this.label7.BackColor = this.BackColor;
                this.label7.BackColor = Color.Green;
            }
            else
            {
                this.label7.Text = "ws unconnected???";
                this.label7.ForeColor = Color.White;
                this.label7.BackColor = Color.Red;
            }
            int cnt = 0;
            while (RecQueue.Count > 0)
            {
                string strResult = "";
                lock (RecQueue.SyncRoot)         
                {
                    strResult = (string)RecQueue.Dequeue();                                     
                }
                this.showResult(strResult);
                cnt++;
                if (cnt > 1000) 
                {
                    lock (RecQueue.SyncRoot)         
                    {
                        cnt = RecQueue.Count;
                        RecQueue.Clear();
                    }
                    this.logInfo(DateTime.Now.ToString("HH:mm:ss ") + "Too many records, skip" + cnt + "records");
                    break;
                }
            }
            this.label2.Text = "Records-" + recordcount.ToString();
        }
        private void dealtextBox(TextBox myTextBox, int maxLines)
        {
            if (maxLines < 0)
            {
                return;
            }
            int mylength = myTextBox.GetLineFromCharIndex(myTextBox.TextLength) - maxLines;
            if (mylength > 0)
            {
                if (this.chkAutoClearData.Checked)
                {
                    myTextBox.Clear();
                    return;
                }

                myTextBox.Select(myTextBox.GetFirstCharIndexFromLine(0), myTextBox.GetFirstCharIndexFromLine(mylength));
                myTextBox.SelectedText = "";
                myTextBox.Select(myTextBox.Text.Length, 0);
                myTextBox.ScrollToCaret();
            }
        }

        private void btnClear_Click(object sender, EventArgs e)
        {
            this.txtlogInfo.Text = "";
            this.txtNewRecords.Text = "";
            this.txtRegularlyPushInformation.Text = "";
            this.seqid = 0;
            this.dgvSwipe.Rows.Clear(); 

        }

        private void btnRemoteOpenSelectedDoor_Click(object sender, EventArgs e)
        {
            if (lstDoors.SelectedItems.Count == 0)
            {
                foreach (ListViewItem itm in this.lstDoors.Items)
                {
                    if (itm.ImageIndex == 2)  
                        continue;
                    itm.Selected = true;
                }
            }
            if (lstDoors.SelectedItems.Count > 0)
            {
                foreach (ListViewItem itm in lstDoors.SelectedItems)
                {
                    string doorname = itm.Text;
                    int controllerSN = int.Parse(doorname.Substring(0, 9));
                    int doorno = int.Parse(doorname.Substring(10, 1));
                    if (itm.ImageIndex == 2)  
                        continue;
                    JObject webcmd = new JObject();
                    webcmd.Add(new JProperty("jsonrpc", "2.0"));
                    webcmd.Add(new JProperty("method", "RemoteOpenDoor"));
                    webcmd.Add(new JProperty("params", new JArray(
                        new JObject(
                            new JProperty("ControllerSN", controllerSN),
                            new JProperty("DoorNO", doorno)
                            ))));
                    webcmd.Add(new JProperty("id", 1001));
                    lock (CmdQueue.SyncRoot)         
                    {
                        CmdQueue.Enqueue(webcmd.ToString());
                    }
                    this.logInfo(DateTime.Now.ToString("HH:mm:ss ") + String.Format("==> RemoteOpenDoor--SN={0}, DoorNO={1}==> Send: {2}", controllerSN, doorno, webcmd.ToString()));
                }
            }
        }
    }
}
