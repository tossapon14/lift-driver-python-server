using Newtonsoft.Json;
using Newtonsoft.Json.Linq;
using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Data;
using System.Drawing;
using System.IO;
using System.Linq;
using System.Net;
using System.Text;
using System.Windows.Forms;
using ZXing.Common;
using ZXing;
using ZXing.QrCode;

namespace WindowsFormsApp1webapi
{
    public partial class Form1webapi : Form
    {
        public Form1webapi()
        {
            InitializeComponent();
        }
        public void logInfo(string info)
        {
            txtLogInfo.AppendText(info + "\r\n");
        }
        public Boolean successIsTrue(String strResult)
        {
            Boolean bRet = false;
            try
            {
                JObject jObj = JObject.Parse(strResult);
                bRet = (bool)(jObj["result"]["success"]);
            }
            catch
            {
                //throw new RuntimeException(e);
            }
            return bRet;
        }

        public void showResult(string strResult)
        {
            txtReply.Text = JObject.Parse(strResult).ToString();
            lblReply.Text = DateTime.Now.ToString("yyyy-MM-dd HH:mm:ss");
        }
        
        public void showSend(string strSend)
        {
           this.txtSend.Text = JObject.Parse(strSend).ToString();
           lblSend.Text = DateTime.Now.ToString("yyyy-MM-dd HH:mm:ss");
        }

        public string PushToWebWithjson(string data, int TimeoutMs = 3000)  
        {
            string retInfo = "";
            try
            {
                showSend(data); 
                string weburl = string.Format("http://{0}:{1}", txtHostIP.Text, txtPortWeb.Text); 
                if (txtHostIP.Text.IndexOf("/") > 0)
                {
                    weburl = string.Format("http://{0}", txtHostIP.Text);
                }
                byte[] byteArray = Encoding.UTF8.GetBytes(data);
                HttpWebRequest webRequest = (HttpWebRequest)WebRequest.Create(new Uri(weburl));
                webRequest.SendChunked = false;
                webRequest.KeepAlive = false;
                webRequest.Timeout = TimeoutMs; 

                webRequest.Method = "POST";
                webRequest.ContentType = "application/json";
                webRequest.ContentLength = byteArray.Length;
                Stream newStream = webRequest.GetRequestStream();
                newStream.Write(byteArray, 0, byteArray.Length);
                newStream.Close();

                HttpWebResponse response = (HttpWebResponse)webRequest.GetResponse();
                StreamReader aspx = new StreamReader(response.GetResponseStream(), Encoding.UTF8);

                retInfo = aspx.ReadToEnd();
            }
            catch (Exception ex)
            {
                Console.WriteLine(ex.ToString());
            }
            return retInfo;
        }

        public Form2RealMonitor_websocket frm实时监控 = null; 
        private void Form1_Load(object sender, EventArgs e)
        {
            this.btnStartRealMonitor.Visible = false;
            this.dtpQueryRecordEndDate.Value = DateTime.Now; 
        }

        private void btnOpenDoor_Click(object sender, EventArgs e)
        {
            if (string.IsNullOrEmpty(this.txtControllerSN.Text))
            {
                if (frm实时监控 != null)
                    this.txtControllerSN.Text = frm实时监控.txtControllerSN.Text;  
            }
            if (string.IsNullOrEmpty(this.txtControllerSN.Text))
            {
                MessageBox.Show("Please Input Controller SN...");
                return;
            }
            string op = "RemoteOpenDoor";
            txtReply.Text = "";
            int controllerSN = int.Parse(this.txtControllerSN.Text);
            int doorno = int.Parse(txtDoorNO.Text);
            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "RemoteOpenDoor"));
            webcmd.Add(new JProperty("params", new JArray(new JObject(new JProperty("ControllerSN", controllerSN), new JProperty("DoorNO", doorno)))));
            webcmd.Add(new JProperty("id", 1001));

            string strResult = PushToWebWithjson(webcmd.ToString());
            if (strResult.Length == 0)
            {
                MessageBox.Show("Communication Failed!");
            }
            else
            {
                this.showResult(strResult);
                logInfo(string.Format("{0} {1}  {2} {3}", DateTime.Now.ToString("HH:mm:ss"), controllerSN, op, this.successIsTrue(strResult)?"Success.":"Failed..."));

            }
        }

        private void btnRemoteOpenVirtualCard_Click(object sender, EventArgs e)
        {
            if (string.IsNullOrEmpty(this.txtControllerSN.Text))
            {
                MessageBox.Show("Please Input Controller SN...");
                return;
            }
            string op = "RemoteOpenDoor(VirtualCardNO)";
            txtReply.Text = "";
            int controllerSN = int.Parse(this.txtControllerSN.Text);
            int doorno = int.Parse(txtDoorNO.Text);
            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "RemoteOpenDoor"));
            webcmd.Add(new JProperty("params", new JArray(
                new JObject(
                    new JProperty("ControllerSN", controllerSN),
                    new JProperty("DoorNO", doorno),
                    new JProperty("InExit", int.Parse(txtInExit.Text)),
                    new JProperty("VirtualCardNO", int.Parse(txtVirtualCardNO.Text))
                    ))));
            webcmd.Add(new JProperty("id", 1001));
            string strResult = PushToWebWithjson(webcmd.ToString());
            if (strResult.Length == 0)
            {
                MessageBox.Show("Communication Failed!");
            }
            else
            {
                this.showResult(strResult);
                logInfo(string.Format("{0} {1}  {2} {3}", DateTime.Now.ToString("HH:mm:ss"), controllerSN, op, this.successIsTrue(strResult) ? "Success." : "Failed..."));

            }
        }

        private void btnQueryControllerStatus_Click(object sender, EventArgs e)
        {
            if (string.IsNullOrEmpty(this.txtControllerSN.Text))
            {
                MessageBox.Show("Please Input Controller SN...");
                return;
            }
            string op = "QueryControllerStatus";
            txtReply.Text = "";
            int controllerSN = int.Parse(this.txtControllerSN.Text);
            int doorno = int.Parse(txtDoorNO.Text);
            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "QueryControllerStatus"));
            webcmd.Add(new JProperty("params", new JArray(new JObject(new JProperty("ControllerSN", controllerSN)))));
            webcmd.Add(new JProperty("id", 1002));
            string strResult = PushToWebWithjson(webcmd.ToString());
            if (strResult.Length == 0)
            {
                MessageBox.Show("Communication Failed!");
            }
            else
            {
                this.showResult(strResult);
                ;
                logInfo(string.Format("{0} {1}  {2} {3}", DateTime.Now.ToString("HH:mm:ss"), controllerSN, op, this.successIsTrue(strResult) ? "Success." : "Failed..."));
                if (this.successIsTrue(strResult))
                {
                    JObject jObj = JObject.Parse(strResult);
                    JObject jcontrollerInfo = (JObject)jObj["result"]["ControllerInformation"];
                    this.txtControllerTime.Text = (string)(jcontrollerInfo["Time"]);
                    JArray arrDoor = new JArray();
                    arrDoor.Add(new JObject(new JProperty("Door1#", (string)(jcontrollerInfo["Door1#"]))));
                    if (controllerSN > 200000000)
                        arrDoor.Add(new JObject(new JProperty("Door2#", (string)(jcontrollerInfo["Door2#"]))));
                    if (controllerSN > 400000000)
                    {
                        arrDoor.Add(new JObject(new JProperty("Door3#", (string)(jcontrollerInfo["Door3#"]))));
                        arrDoor.Add(new JObject(new JProperty("Door4#", (string)(jcontrollerInfo["Door4#"]))));
                    }
                    string doorstatus = (string)(jcontrollerInfo["Door1#"]);
                    if (controllerSN > 200000000)
                        doorstatus += ", " + (string)(jcontrollerInfo["Door2#"]);
                    if (controllerSN > 400000000)
                    {
                        doorstatus += ", " + (string)(jcontrollerInfo["Door3#"]);
                        doorstatus += ", " + (string)(jcontrollerInfo["Door4#"]);
                    }
                    this.txtDoorStatus.Text = doorstatus;  
                }
            }
        }

        private void btnDownloadSwipe_Click(object sender, EventArgs e)
        {
            if (string.IsNullOrEmpty(this.txtControllerSN.Text))
            {
                MessageBox.Show("Please Input Controller SN...");
                return;
            }
            txtReply.Text = "";
 
            this.dgvSwipe.Rows.Clear();
            Application.DoEvents();
            int controllerSN = int.Parse(this.txtControllerSN.Text);
            int doorno = int.Parse(txtDoorNO.Text);
           logInfo(string.Format("{0} {1}  {2} {3}", DateTime.Now.ToString("HH:mm:ss"), controllerSN, "Prepare Downloading...",""));

           int getNumOneTime = 1000; 
           int maxtime = 300000 / getNumOneTime; 
            int runtimes = 1;
            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "DownloadSwipe"));
            webcmd.Add(new JProperty("params", new JArray(new JObject(new JProperty("ControllerSN", controllerSN),
                new JProperty("RecordNumberAtEveryTime", getNumOneTime), 
                new JProperty("GotRecordLastIndex", -1)
                ))));
            webcmd.Add(new JProperty("id", 3001));

            int totalrecords = 0;
            Boolean bFinished = false;
            int newestIndex = 0; 
            int checkFinish = 0;  
            int firstrecordIndex = -1;
            int lastIndex = -1;
            while (runtimes++ < maxtime)
            {
                string strResult = PushToWebWithjson(webcmd.ToString(), 6000);  
                if (strResult.Length == 0)
                {
                    MessageBox.Show("Communication Failed!");
                    break;
                }
                else
                {
                    if (this.successIsTrue(strResult))
                    {
                        JObject jObj = JObject.Parse(strResult);
                        int gotnum = (int)jObj["result"]["GetSwipeNumber"];
                        Int64 lastcard = 0; 
                        if (gotnum > 0)
                        {
                            newestIndex = (int)jObj["result"]["LastSwipeIndex"]; 
                            if (firstrecordIndex >= newestIndex)
                            {
                                newestIndex = lastIndex;
                                logInfo(string.Format("{0} {1}  {2} record total = {3}, LastSwipeIndex = {4}",
                                    DateTime.Now.ToString("HH:mm:ss"), controllerSN, "Downloading Swipe Finished", totalrecords, newestIndex));
                                bFinished = true;
                                break;
                            }
                            totalrecords += gotnum;

                            JArray arrRecords = (JArray)jObj["result"]["RecordInformation"];
                            for (int i = 0; i < arrRecords.Count; i++)
                            {
                                JObject jrec = (JObject)arrRecords[i];
                                object[] subItems = new object[] {
                                     (int)jrec["RecordIndex"],
                                     (Int64)jrec["CardNO"],
                                     (string)jrec["Time"],
                                     (int)jrec["DoorNO"],
                                     (string)jrec["InExit"],
                                     (string)jrec["Valid"],
                                     (string)jrec["Description"]
                                };
                                lastcard = (Int64)jrec["CardNO"];
                                lastIndex = (int)jrec["RecordIndex"];
                                this.dgvSwipe.Rows.Add(subItems);
                            }
                        }
                        if (gotnum < getNumOneTime) 
                        {
                            if (gotnum > 0)
                            {
                                webcmd["params"][0]["GotRecordLastIndex"] = newestIndex+2;  
                                Console.WriteLine("newestIndex = " + newestIndex.ToString() + ", lastcard= " + lastcard.ToString()); 
                                if (firstrecordIndex == -1)  
                                {
                                    firstrecordIndex = newestIndex;
                                }
                            }
                            else
                            {
                                logInfo(string.Format("{0} {1}  {2} record total = {3}, LastSwipeIndex = {4}",
                                    DateTime.Now.ToString("HH:mm:ss"), controllerSN, "Downloading Swipe Finished", totalrecords, newestIndex));
                                bFinished = true;
                                break;
                            }
                        }
                        else
                        {
                            webcmd["params"][0]["GotRecordLastIndex"] = newestIndex;  
                            if (firstrecordIndex == -1)
                            {
                                firstrecordIndex = newestIndex;
                            }
                        }
                        Application.DoEvents(); 
                    }
                    else
                    {
                        logInfo(string.Format("{0} {1}  {2}", DateTime.Now.ToString("HH:mm:ss"), controllerSN, "Downloading Swipe Failed..."));
                        break;
                    }
                }
            }
            if (bFinished)
            {
                if (newestIndex > 0)
                {
                    webcmd = new JObject();
                    webcmd.Add(new JProperty("jsonrpc", "2.0"));
                    webcmd.Add(new JProperty("method", "ConfirmGotSwipe"));
                    webcmd.Add(new JProperty("params", new JArray(new JObject(new JProperty("ControllerSN", controllerSN),
                        new JProperty("LastSwipeIndex", newestIndex)
                        ))));
                    webcmd.Add(new JProperty("id", 3002));
                    string strResult = PushToWebWithjson(webcmd.ToString());
                    if (strResult.Length == 0)
                    {
                        MessageBox.Show("Communication Failed!");
                    }
                    else
                    {
                        this.showResult(strResult);
                        string op = "Download Swipe and Confirm Got Records";
                        logInfo(string.Format("{0} {1}  {2} {3}", DateTime.Now.ToString("HH:mm:ss"), controllerSN, op, this.successIsTrue(strResult) ? "Success." : "Failed..."));

                    }
                }
            }
        }

        private void btnRestoreAllGotRecord_Click(object sender, EventArgs e)
        {
            if (string.IsNullOrEmpty(this.txtControllerSN.Text))
            {
                MessageBox.Show("Please Input Controller SN...");
                return;
            }
            string op = "Restore Swipes";
            int controllerSN = int.Parse(this.txtControllerSN.Text);
            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "ConfirmGotSwipe"));
            webcmd.Add(new JProperty("params", new JArray(new JObject(new JProperty("ControllerSN", controllerSN),
                new JProperty("LastSwipeIndex", 0)
                ))));
            webcmd.Add(new JProperty("id", 3002));
            string strResult = PushToWebWithjson(webcmd.ToString());
            if (strResult.Length == 0)
            {
                MessageBox.Show("Communication Failed!");
            }
            else
            {
                this.showResult(strResult);
                logInfo(string.Format("{0} {1}  {2} {3}", DateTime.Now.ToString("HH:mm:ss"), controllerSN, op, this.successIsTrue(strResult)?"Success.":"Failed..."));
            }
        }

        private void btnSelectTestCloudServer_Click(object sender, EventArgs e)
        {
            this.txtHostIP.Text = "webapi.wiegand.com.cn";
            this.txtPortWeb.Text = "61080";
            this.txtControllerSN.Text = "253118302";
        }

        private void btnAdjustDateTime_Click(object sender, EventArgs e)
        {
            if (string.IsNullOrEmpty(this.txtControllerSN.Text))
            {
                MessageBox.Show("Please Input Controller SN...");
                return;
            }
            string op = "AdjustTime(synchronize with computer time)";
            txtReply.Text = "";
            int controllerSN = int.Parse(this.txtControllerSN.Text);
            int doorno = int.Parse(txtDoorNO.Text);
            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "AdjustTime"));
            webcmd.Add(new JProperty("params", new JArray(new JObject(new JProperty("ControllerSN", controllerSN)))));
            webcmd.Add(new JProperty("id", 1003));
            string strResult = PushToWebWithjson(webcmd.ToString());
            if (strResult.Length == 0)
            {
                MessageBox.Show("Communication Failed!");
            }
            else
            {
                this.showResult(strResult);
                logInfo(string.Format("{0} {1}  {2} {3}", DateTime.Now.ToString("HH:mm:ss"), controllerSN, op, this.successIsTrue(strResult) ? "Success." : "Failed..."));

            }
        }

        private void btnSetDoorControlParam_Click(object sender, EventArgs e)
        {
            if (string.IsNullOrEmpty(this.txtControllerSN.Text))
            {
                MessageBox.Show("Please Input Controller SN...");
                return;
            }
           string op = "SetDoorControlMode";
           txtReply.Text = "";
           int controllerSN = int.Parse(this.txtControllerSN.Text);
           int doorno = int.Parse(txtDoorNO2.Text);
           string doorMode = "OnLine";
           if (radioButtonDoorControlled.Checked)
           {
               doorMode = "OnLine";
           }
           if (radioButtonDoorOpen.Checked)
           {
               doorMode = "NormalOpen";
           }
           if (radioButtonDoorClosed.Checked)
           {
               doorMode = "NormalClosed";
           }
           int doordelay= ((int)numericUpDownDoorDelay.Value & 0xff);
           
           JObject webcmd = new JObject();
           webcmd.Add(new JProperty("jsonrpc", "2.0"));
           webcmd.Add(new JProperty("method", "SetDoorControlMode"));
           webcmd.Add(new JProperty("params", new JArray(new JObject(
               new JProperty("ControllerSN", controllerSN),
               new JProperty("DoorNO", doorno),
               new JProperty("DoorControlMode", doorMode),
               new JProperty("OpenDelay(seconds)", doordelay)
               ))));
           webcmd.Add(new JProperty("id", 1004));
           string strResult = PushToWebWithjson(webcmd.ToString());
           if (strResult.Length == 0)
           {
               MessageBox.Show("Communication Failed!");
           }
           else
           {
               this.showResult(strResult);
               logInfo(string.Format("{0} {1}  {2} {3}", DateTime.Now.ToString("HH:mm:ss"), controllerSN, op, this.successIsTrue(strResult) ? "Success." : "Failed..."));

           }
        }

        private void btnPrivilegeAddEdit_Click(object sender, EventArgs e)
        {
            if (string.IsNullOrEmpty(this.txtControllerSN.Text))
            {
                MessageBox.Show("Please Input Controller SN...");
                return;
            }
            string op = "AddEditPrivilege";
            txtReply.Text = "";
            int controllerSN = int.Parse(this.txtControllerSN.Text);
            int doorno = int.Parse(txtDoorNO.Text);
            Int64 cardno = Int64.Parse(txtCardNO.Text);
            string startTime = dtpActivate.Value.ToString("yyyy-MM-dd ")+dateBeginHMS1.Value.ToString("HH:mm:ss");
            string endTime = dtpDeactivate.Value.ToString("yyyy-MM-dd ")+dateEndHMS1.Value.ToString("HH:mm:ss");
            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "AddEditPrivilege"));
            webcmd.Add(new JProperty("params", new JArray(
                new JObject(new JProperty("ControllerSN", controllerSN),
                new JProperty("Privilege", new JArray(new JObject(
                    new JProperty("CardNO", new JArray(cardno)),
                    new JProperty("BeginDateTime", startTime),
                    new JProperty("EndDateTime", endTime),
                    new JProperty("Door1TimeProfileID", int.Parse(this.txtDoor1TimeProfileID.Text)),
                    new JProperty("Door2TimeProfileID", int.Parse(this.txtDoor2TimeProfileID.Text)),
                    new JProperty("Door3TimeProfileID", int.Parse(this.txtDoor3TimeProfileID.Text)),
                    new JProperty("Door4TimeProfileID", int.Parse(this.txtDoor4TimeProfileID.Text)),
                    new JProperty("UserPassword", int.Parse(this.txtUserPassword.Text))
                    ))
                )))));
            webcmd.Add(new JProperty("id", 4001));
            string strResult = PushToWebWithjson(webcmd.ToString());
            if (strResult.Length == 0)
            {
                MessageBox.Show("Communication Failed!");
            }
            else
            {
                this.showResult(strResult);
                logInfo(string.Format("{0} {1}  {2} {3}", DateTime.Now.ToString("HH:mm:ss"), controllerSN, op, this.successIsTrue(strResult) ? "Success." : "Failed..."));

            }
        }

        private void btnDeletePrivilege_Click(object sender, EventArgs e)
        {
            if (MessageBox.Show(((Button)sender).Text + "?", "Confirm", MessageBoxButtons.YesNo) == System.Windows.Forms.DialogResult.No)
            {
                return;
            }
            if (string.IsNullOrEmpty(this.txtControllerSN.Text))
            {
                MessageBox.Show("Please Input Controller SN...");
                return;
            }
            string op = "DeletePrivilege";
            txtReply.Text = "";
            int controllerSN = int.Parse(this.txtControllerSN.Text);
            int doorno = int.Parse(txtDoorNO.Text);
            Int64 lostcardno = Int64.Parse(this.txtCurrentCardNO.Text);


            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "DeletePrivilege"));
            webcmd.Add(new JProperty("params", new JArray(
                new JObject(new JProperty("ControllerSN", controllerSN),
                new JProperty("Privilege", new JArray(new JObject(
                    new JProperty("CardNO", new JArray(lostcardno))
                    ))
                )))));
            webcmd.Add(new JProperty("id", 4002));
            string strResult = PushToWebWithjson(webcmd.ToString());
            if (strResult.Length == 0)
            {
                MessageBox.Show("Communication Failed!");
            }
            else
            {
                this.showResult(strResult);
                logInfo(string.Format("{0} {1}  {2} {3}", DateTime.Now.ToString("HH:mm:ss"), controllerSN, op, this.successIsTrue(strResult) ? "Success." : "Failed..."));

            }
        }

        private void btn权限清空_Click(object sender, EventArgs e)
        {

        }

        private void btnGetPrivilegesTotal_Click(object sender, EventArgs e)
        {
            if (string.IsNullOrEmpty(this.txtControllerSN.Text))
            {
                MessageBox.Show("Please Input Controller SN...");
                return;
            }
            string op = "GetPrivilegeTotal";
            txtReply.Text = "";
            int controllerSN = int.Parse(this.txtControllerSN.Text);
            int doorno = int.Parse(txtDoorNO.Text);
            Int64 lostcardno = Int64.Parse(this.txtCurrentCardNO.Text);

            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "GetPrivilegeTotal"));
            webcmd.Add(new JProperty("params", new JArray(
                new JObject(new JProperty("ControllerSN", controllerSN)))));
            webcmd.Add(new JProperty("id", 4003));
            string strResult = PushToWebWithjson(webcmd.ToString());
            if (strResult.Length == 0)
            {
                MessageBox.Show("Communication Failed!");
            }
            else
            {
                this.showResult(strResult);
                logInfo(string.Format("{0} {1}  {2} {3}", DateTime.Now.ToString("HH:mm:ss"), controllerSN, op, this.successIsTrue(strResult) ? "Success." : "Failed..."));
                if (this.successIsTrue(strResult))
                {
                    JObject jObj = JObject.Parse(strResult);
                    if (jObj["result"]["PrivilegeTotal"] != null)
                        logInfo("Privilege Total:" + ((int)(jObj["result"]["PrivilegeTotal"])).ToString());
                }
            }
        }

        private void btnQueryPrivileges_Click(object sender, EventArgs e)
        {
            if (string.IsNullOrEmpty(this.txtControllerSN.Text))
            {
                MessageBox.Show("Please Input Controller SN...");
                return;
            }
            string op = "QueryPrivilege";
            txtReply.Text = "";
            int controllerSN = int.Parse(this.txtControllerSN.Text);
            int doorno = int.Parse(txtDoorNO.Text);
            Int64 lostcardno = Int64.Parse(this.txtCurrentCardNO.Text);

            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "QueryPrivilege"));
            webcmd.Add(new JProperty("params", new JArray(
                new JObject(new JProperty("ControllerSN", controllerSN),
                new JProperty("CardNO", new JArray(lostcardno))                    
                ))));
            webcmd.Add(new JProperty("id", 4003));
            string strResult = PushToWebWithjson(webcmd.ToString());
            if (strResult.Length == 0)
            {
                MessageBox.Show("Communication Failed!");
            }
            else
            {
                this.showResult(strResult);
                logInfo(string.Format("{0} {1}  {2} {3}", DateTime.Now.ToString("HH:mm:ss"), controllerSN, op, this.successIsTrue(strResult) ? "Success." : "Failed..."));
                JObject jObj = JObject.Parse(strResult);
                if ((jObj["result"]["Reason"]) != null)
                {
                   logInfo("Reason" + ((string)(jObj["result"]["Reason"]))); 
                }
            }
        }
 
        private void btnUploadAllPrivileges_Click(object sender, EventArgs e)
        {
            if (string.IsNullOrEmpty(this.txtControllerSN.Text))
            {
                MessageBox.Show("Please Input Controller SN...");
                return;
            }
            if (MessageBox.Show(((Button)sender).Text + "?", "Confirm", MessageBoxButtons.YesNo) == System.Windows.Forms.DialogResult.No)
            {
                return;
            }

            string op = "UploadAllPrivileges";
            this.logInfo(string.Format("{0} {1}  {2} ", DateTime.Now.ToString("HH:mm:ss"), "Prepare", op));
            txtReply.Text = "";
            int controllerSN = int.Parse(this.txtControllerSN.Text);
            int doorno = int.Parse(txtDoorNO.Text);
            Int64 cardnoStart = Int64.Parse(txtCardNO.Text);
            int total = int.Parse(txtTotalCardNumber.Text);
            string startTime = dtpActivate.Value.ToString("yyyy-MM-dd ") + dateBeginHMS1.Value.ToString("HH:mm:ss");
            string endTime = dtpDeactivate.Value.ToString("yyyy-MM-dd ") + dateEndHMS1.Value.ToString("HH:mm:ss");
            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "UploadAllPrivileges"));
            JArray arrpriv = new JArray();
            for (int i = 0; i < total; i++)
            {
                JObject userpriv = new JObject(
                   new JProperty("CardNO", new JArray(cardnoStart)),
                   new JProperty("BeginDateTime", startTime),
                   new JProperty("EndDateTime", endTime),
                   new JProperty("Door1TimeProfileID", int.Parse(this.txtDoor1TimeProfileID.Text)), 
                   new JProperty("Door2TimeProfileID", int.Parse(this.txtDoor2TimeProfileID.Text)),
                   new JProperty("Door3TimeProfileID", int.Parse(this.txtDoor3TimeProfileID.Text)),
                   new JProperty("Door4TimeProfileID", int.Parse(this.txtDoor4TimeProfileID.Text)),
                   new JProperty("UserPassword", int.Parse(this.txtUserPassword.Text)));
                arrpriv.Add(userpriv);
                cardnoStart++;
            }
            webcmd.Add(new JProperty("params", new JArray(
                new JObject(new JProperty("ControllerSN", controllerSN),
                new JProperty("Privilege", arrpriv
                )))));

            webcmd.Add(new JProperty("id", 4004));
            int timeout = 6000;  
            if (total >= 1000)
            {
                
                timeout = total*4 + timeout;  
                this.logInfo(string.Format("take about {0} seconds. If only cardNo are different, {1} seconds", total * 4 / 1000, total / 1000));
            }
            string strResult = PushToWebWithjson(webcmd.ToString(), timeout);
            if (strResult.Length == 0)
            {
                MessageBox.Show("Communication Failed!");
            }
            else
            {
                this.showResult(strResult);
                logInfo(string.Format("{0} {1}  {2} {3}", DateTime.Now.ToString("HH:mm:ss"), controllerSN, op, this.successIsTrue(strResult) ? "Success." : "Failed..."));

            }
        }

        int getPrivilegeNUM(int  controllerSN)
        {
            int ret = -1;
            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "GetPrivilegeTotal"));
            webcmd.Add(new JProperty("params", new JArray(
                new JObject(new JProperty("ControllerSN", controllerSN)))));
            webcmd.Add(new JProperty("id", 4003));
            string strResult = PushToWebWithjson(webcmd.ToString());
            if (strResult.Length == 0)
            {
                MessageBox.Show("Communication Failed!");
            }
            else
            {
                if (this.successIsTrue(strResult))
                {
                    JObject jObj = JObject.Parse(strResult);
                    if (jObj["result"]["PrivilegeTotal"] != null)
                        ret = (int)(jObj["result"]["PrivilegeTotal"]);
                }
            }
            return ret;
        }

        private void btnGetPrivileges_Click(object sender, EventArgs e)
        {
            if (string.IsNullOrEmpty(this.txtControllerSN.Text))
            {
                MessageBox.Show("Please Input Controller SN...");
                return;
            }
            string op = "GetPrivilege";
            this.dgvPrivileges.Rows.Clear();         
            this.dgvPrivileges.Refresh();            
            this.logInfo(string.Format("{0} {1}  {2} ", DateTime.Now.ToString("HH:mm:ss"), "Prepare", op));
            txtReply.Text = "";
            int controllerSN = int.Parse(this.txtControllerSN.Text);
            int privilegenum = getPrivilegeNUM(controllerSN);
            if (privilegenum < 0)
            {
                return;
            }
            if (privilegenum == 0)
            {
                logInfo("Privilege Total:" + "0");
                return;
            }
            logInfo("Privilege Total:" + privilegenum.ToString());
            int doorno = int.Parse(txtDoorNO.Text);
            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "GetPrivilege"));
            webcmd.Add(new JProperty("params", new JArray(
                new JObject(new JProperty("ControllerSN", controllerSN)))));
            webcmd.Add(new JProperty("id", 4005));
            
            int timeout = 6000;  
            if (privilegenum >= 600)
            {
                timeout = privilegenum * 5 + timeout;  
                this.logInfo(string.Format("take about {0} seconds", privilegenum * 5 / 1000));
            }
            string strResult = PushToWebWithjson(webcmd.ToString(),timeout);
            if (strResult.Length == 0)
            {
                MessageBox.Show("Communication Failed!");
            }
            else
            {
                this.showResult(strResult);
                logInfo(string.Format("{0} {1}  {2} {3}", DateTime.Now.ToString("HH:mm:ss"), controllerSN, op, this.successIsTrue(strResult) ? "Success." : "Failed..."));
                if (this.successIsTrue(strResult))
                {
                    JObject jObj = JObject.Parse(strResult);
                    if (jObj["result"]["GotPrivilegeNumber"] != null)
                        logInfo("GotPrivilegeNumber: " + ((int)(jObj["result"]["GotPrivilegeNumber"])).ToString());
                    if (((int)(jObj["result"]["GotPrivilegeNumber"])) > 0)
                    {
                        JArray arrRecords = (JArray)jObj["result"]["RecordInformation"];
                        JObject jrec;
                        for (int i = 0; i < arrRecords.Count; i++)
                        {
                            jrec = (JObject)arrRecords[i];
                            object[] subItems = new object[] {
                                     (int)jrec["ID"],
                                     (Int64)jrec["CardNO"],
                                     (string)jrec["BeginDateTime"],
                                     (string)jrec["EndDateTime"],
                                     (int)jrec["Door1TimeProfileID"],
                                     (int)jrec["Door2TimeProfileID"],
                                     (int)jrec["Door3TimeProfileID"],
                                     (int)jrec["Door4TimeProfileID"]
                                };
                            this.dgvPrivileges.Rows.Add(subItems);

                        }
                    }
                }
            }
        }

        private void btnStartRealMonitor_Click(object sender, EventArgs e)
        {
            Form2RealMonitor_websocket dfrm = new Form2RealMonitor_websocket();
            dfrm.Show();
        }

        private void btnUploadAllTimeProfiles_Click(object sender, EventArgs e)
        {
            if (string.IsNullOrEmpty(this.txtControllerSN.Text))
            {
                MessageBox.Show("Please Input Controller SN...");
                return;
            }
            string op = "UploadAllTimeProfiles";
            this.dgvPrivileges.Rows.Clear();
            this.dgvPrivileges.Refresh();
            this.logInfo(string.Format("{0} {1}  {2} ", DateTime.Now.ToString("HH:mm:ss"), "Prepare", op));
            txtReply.Text = "";
            int controllerSN = int.Parse(this.txtControllerSN.Text);
            int timesegnum = 10;  

            logInfo("test upload:" + timesegnum.ToString());
            logInfo("Total to 253 (2-254):");
            int doorno = int.Parse(txtDoorNO.Text);
            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "UploadAllTimeProfiles"));
            
            JArray arrSegs = new JArray();
            for (int i = 2; i < timesegnum+2; i++)
            {
                JObject userpriv = new JObject(
    new JProperty("TimeProfileID", i),
    new JProperty("BeginDate", this.dtpBegin.Value.ToString("yyyy-MM-dd")), 
    new JProperty("EndDate", this.dtpEnd.Value.ToString("yyyy-MM-dd")), 
    new JProperty("Mon", this.chkWeek1.Checked? 1:0),
    new JProperty("Tue", this.chkWeek2.Checked ? 1 : 0),
    new JProperty("Wed", this.chkWeek3.Checked ? 1 : 0),
    new JProperty("Thu",  this.chkWeek4.Checked? 1:0),
    new JProperty("Fri",  this.chkWeek5.Checked? 1:0),
    new JProperty("Sat", this.chkWeek6.Checked? 1:0),
    new JProperty("Sun",  this.chkWeek7.Checked? 1:0),
    new JProperty("TimeZone1BeginTime", this.dtptimezoneStart1.Value.ToString("HH:mm")), 
    new JProperty("TimeZone1EndTime", this.dtptimezoneEnd1.Value.ToString("HH:mm")), 
    new JProperty("TimeZone2BeginTime", this.dtptimezoneStart2.Value.ToString("HH:mm")), 
    new JProperty("TimeZone2EndTime", this.dtptimezoneEnd2.Value.ToString("HH:mm")), 
    new JProperty("TimeZone3BeginTime", this.dtptimezoneStart3.Value.ToString("HH:mm")), 
    new JProperty("TimeZone3EndTime", this.dtptimezoneEnd3.Value.ToString("HH:mm")), 
    new JProperty("NextLinkedTimeProfileID", int.Parse(txtControlSegIDLinked.Text)) 
    );   
                arrSegs.Add(userpriv);
            }

            webcmd.Add(new JProperty("params", new JArray(
                new JObject(new JProperty("ControllerSN", controllerSN),
                new JProperty("TimeProfile", arrSegs
                )))));

            webcmd.Add(new JProperty("id", 5001));

            string strResult = PushToWebWithjson(webcmd.ToString(), timesegnum * 200+3000); 
            if (strResult.Length == 0)
            {
                MessageBox.Show("Communication Failed!");
            }
            else
            {
                this.showResult(strResult);
                logInfo(string.Format("{0} {1}  {2} {3}", DateTime.Now.ToString("HH:mm:ss"), controllerSN, op, this.successIsTrue(strResult) ? "Success." : "Failed..."));

            }
        }

        private void btnClearTimeProfiles_Click(object sender, EventArgs e)
        {
            if (string.IsNullOrEmpty(this.txtControllerSN.Text))
            {
                MessageBox.Show("Please Input Controller SN...");
                return;
            }
            if (MessageBox.Show(((Button)sender).Text + "?", "Confirm", MessageBoxButtons.YesNo) == System.Windows.Forms.DialogResult.No)
            {
                return;
            }
            string op = "ClearTimeProfiles";
            txtReply.Text = "";
            int controllerSN = int.Parse(this.txtControllerSN.Text);
            int doorno = int.Parse(txtDoorNO.Text);
            Int64 lostcardno = Int64.Parse(this.txtCurrentCardNO.Text);

            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "ClearTimeProfiles"));
            webcmd.Add(new JProperty("params", new JArray(
                new JObject(new JProperty("ControllerSN", controllerSN)))));
            webcmd.Add(new JProperty("id", 4003));
            string strResult = PushToWebWithjson(webcmd.ToString());
            if (strResult.Length == 0)
            {
                MessageBox.Show("Communication Failed!");
            }
            else
            {
                this.showResult(strResult);              
                logInfo(string.Format("{0} {1}  {2} {3}", DateTime.Now.ToString("HH:mm:ss"), controllerSN, op, this.successIsTrue(strResult) ? "Success." : "Failed..."));

            }
        }

        private void btnGetTimeProfiles_Click(object sender, EventArgs e)
        {
            if (string.IsNullOrEmpty(this.txtControllerSN.Text))
            {
                MessageBox.Show("Please Input Controller SN...");
                return;
            }
            string op = "GetTimeProfiles";
            this.dgvPrivileges.Rows.Clear();
            this.dgvPrivileges.Refresh();
            this.logInfo(string.Format("{0} {1}  {2} ", DateTime.Now.ToString("HH:mm:ss"), "Prepare", op));
            txtReply.Text = "";
            int controllerSN = int.Parse(this.txtControllerSN.Text);
            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "GetTimeProfiles"));
            webcmd.Add(new JProperty("params", new JArray(
                new JObject(new JProperty("ControllerSN", controllerSN)))));
            webcmd.Add(new JProperty("id", 4005));


            string strResult = PushToWebWithjson(webcmd.ToString());
            if (strResult.Length == 0)
            {
                MessageBox.Show("Communication Failed!");
            }
            else
            {
                this.showResult(strResult);
                logInfo(string.Format("{0} {1}  {2} {3}", DateTime.Now.ToString("HH:mm:ss"), controllerSN, op, this.successIsTrue(strResult) ? "Success." : "Failed..."));
                if (this.successIsTrue(strResult))
                {
                    JObject jObj = JObject.Parse(strResult);
                    if (jObj["result"]["GotTimeProfileNumber"] != null)
                        logInfo("GotTimeProfileNumber:" + ((int)(jObj["result"]["GotTimeProfileNumber"])).ToString());
                }
            }
        }

        private void btnQuerySwipe_Click(object sender, EventArgs e)
        {
            if (string.IsNullOrEmpty(this.txtControllerSN.Text))
            {
                MessageBox.Show("Please Input Controller SN...");
                return;
            }
            txtReply.Text = "";
            this.logInfo("Prepare Download Swipe...");

            this.dgvSwipe.Rows.Clear();
            Application.DoEvents();
            int controllerSN = int.Parse(this.txtControllerSN.Text);
            int doorno = int.Parse(txtDoorNO.Text);
            string startTime = this.dtpQueryRecordStartDate.Value.ToString("yyyy-MM-dd ")+this.dtpQueryRecordStartTime.Value.ToString("HH:mm:ss");
            string endTime = this.dtpQueryRecordEndDate.Value.ToString("yyyy-MM-dd ")+this.dtpQueryRecordEndTime.Value.ToString("HH:mm:ss");

            int maxtime = 300000 / 1000;
            int runtimes = 1;
            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "DownloadSwipe"));
            webcmd.Add(new JProperty("params", new JArray(new JObject(new JProperty("ControllerSN", controllerSN),
                new JProperty("RecordNumberAtEveryTime", 1000),
                new JProperty("GotRecordLastIndex", -1),
                new JProperty("BeginDateTime", startTime),
                new JProperty("EndDateTime", endTime)
                ))));
            webcmd.Add(new JProperty("id", 3001));

            int totalrecords = 0;
            int newestIndex = 0; 
            while (runtimes++ < maxtime)
            {
                string strResult = PushToWebWithjson(webcmd.ToString(),6000);
                if (strResult.Length == 0)
                {
                    MessageBox.Show("Communication Failed!");
                    break;
                }
                else
                {
                    if (this.successIsTrue(strResult))
                    {
                        JObject jObj = JObject.Parse(strResult);
                        int gotnum = (int)jObj["result"]["GetSwipeNumber"];
                        if (gotnum > 0)
                        {
                            newestIndex = (int)jObj["result"]["LastSwipeIndex"]; 
                            totalrecords += gotnum;

                            JArray arrRecords = (JArray)jObj["result"]["RecordInformation"];
                            for (int i = 0; i < arrRecords.Count; i++)
                            {
                                JObject jrec = (JObject)arrRecords[i];
                                    object[] subItems = new object[] {
                                     (int)jrec["RecordIndex"],
                                     (Int64)jrec["CardNO"],
                                     (string)jrec["Time"],
                                     (int)jrec["DoorNO"],
                                     (string)jrec["InExit"],
                                     (string)jrec["Valid"],
                                     (string)jrec["Description"]
                                };
                                this.dgvSwipe.Rows.Add(subItems);                                                              
                            }
                        }
                        if (gotnum < 1000)
                        {
                            logInfo(string.Format("{0} {1}  {2} record total = {3}, LastSwipeIndex = {4}",
                                DateTime.Now.ToString("HH:mm:ss"), controllerSN, "Downloading Swipe Finished", totalrecords, newestIndex));
                            break;
                        }
                        else
                        {
                            webcmd["params"][0]["GotRecordLastIndex"] = newestIndex;  
                        }
                        Application.DoEvents(); 
                    }
                    else
                    {
                        logInfo(string.Format("{0} {1}  {2}", DateTime.Now.ToString("HH:mm:ss"), controllerSN, "Downloading Swipe Failed..."));
                        break;
                    }
                }
            }
        }

        private void btnSetNormalOpen_Click(object sender, EventArgs e)
        {
            if (string.IsNullOrEmpty(this.txtControllerSN.Text))
            {
                MessageBox.Show("Please Input Controller SN...");
                return;
            }
            if (MessageBox.Show(((Button)sender).Text + "?", "Confirm", MessageBoxButtons.YesNo) == System.Windows.Forms.DialogResult.No)
            {
                return;
            }
            string op = "SetDoorControlMode";
            txtReply.Text = "";
            int controllerSN = int.Parse(this.txtControllerSN.Text);
            int doorno = int.Parse(txtDoorNO.Text);
            int doordelay = 3;           
            string doorMode = "";
            doorMode = "NormalOpen";
            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "SetDoorControlMode"));
            webcmd.Add(new JProperty("params", new JArray(new JObject(
                new JProperty("ControllerSN", controllerSN),
                new JProperty("DoorNO", doorno),
                new JProperty("DoorControlMode", doorMode),
                new JProperty("OpenDelay(seconds)", doordelay)
                ))));
            webcmd.Add(new JProperty("id", 1004));
            string strResult = PushToWebWithjson(webcmd.ToString());
            if (strResult.Length == 0)
            {
                MessageBox.Show("Communication Failed!");
            }
            else
            {
                this.showResult(strResult);
                logInfo(string.Format("{0} {1}  {2} {3}", DateTime.Now.ToString("HH:mm:ss"), controllerSN, op, this.successIsTrue(strResult) ? "Success." : "Failed..."));

            }
        }

        private void btnSetNormalClosed_Click(object sender, EventArgs e)
        {
            if (string.IsNullOrEmpty(this.txtControllerSN.Text))
            {
                MessageBox.Show("Please Input Controller SN...");
                return;
            }
            if (MessageBox.Show(((Button)sender).Text + "?", "Confirm", MessageBoxButtons.YesNo) == System.Windows.Forms.DialogResult.No)
            {
                return;
            }
            string op = "SetDoorControlMode";
            txtReply.Text = "";
            int controllerSN = int.Parse(this.txtControllerSN.Text);
            int doorno = int.Parse(txtDoorNO2.Text);
            int doordelay = 3;
            string doorMode = "";
            doorMode = "NormalClosed";
            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "SetDoorControlMode"));
            webcmd.Add(new JProperty("params", new JArray(new JObject(
                new JProperty("ControllerSN", controllerSN),
                new JProperty("DoorNO", doorno),
                new JProperty("DoorControlMode", doorMode),
                new JProperty("OpenDelay(seconds)", doordelay)
                ))));
            webcmd.Add(new JProperty("id", 1004));
            string strResult = PushToWebWithjson(webcmd.ToString());
            if (strResult.Length == 0)
            {
                MessageBox.Show("Communication Failed!");
            }
            else
            {
                this.showResult(strResult);
                logInfo(string.Format("{0} {1}  {2} {3}", DateTime.Now.ToString("HH:mm:ss"), controllerSN, op, this.successIsTrue(strResult) ? "Success." : "Failed..."));

            }
        }

        private void btnRestoreDefaultOnline_Click(object sender, EventArgs e)
        {
            if (string.IsNullOrEmpty(this.txtControllerSN.Text))
            {
                MessageBox.Show("Please Input Controller SN...");
                return;
            }
            string op = "SetDoorControlMode";
            txtReply.Text = "";
            int controllerSN = int.Parse(this.txtControllerSN.Text);
            int doorno = int.Parse(txtDoorNO.Text);
            int doordelay = 3;
            string doorMode = "";
            doorMode = "OnLine";
            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "SetDoorControlMode"));
            webcmd.Add(new JProperty("params", new JArray(new JObject(
                new JProperty("ControllerSN", controllerSN),
                new JProperty("DoorNO", doorno),
                new JProperty("DoorControlMode", doorMode),
                new JProperty("OpenDelay(seconds)", doordelay)
                ))));
            webcmd.Add(new JProperty("id", 1004));
            string strResult = PushToWebWithjson(webcmd.ToString());
            if (strResult.Length == 0)
            {
                MessageBox.Show("Communication Failed!");
            }
            else
            {
                this.showResult(strResult);
                logInfo(string.Format("{0} {1}  {2} {3}", DateTime.Now.ToString("HH:mm:ss"), controllerSN, op, this.successIsTrue(strResult) ? "Success." : "Failed..."));

            }
        }

        private void btnCreateQRData_Click(object sender, EventArgs e)
        {
            string op = "CreateQRCode";
            txtReply.Text = "";

            Int64 cardno = Int64.Parse(this.textBox2.Text);
            string endTime = DateTime.Now.AddMinutes(int.Parse(this.textBox3.Text)).ToString("yyyy-MM-dd HH:mm:ss");

            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "CreateQRCode"));
            webcmd.Add(new JProperty("params", 
                                new JArray(
                                    new JObject(
                                        new JProperty("CardNO", cardno),
                                        new JProperty("EndDateTime", endTime)
                                    )
                                )
                           )
                        );
            webcmd.Add(new JProperty("id", 4006));
            string strResult = PushToWebWithjson(webcmd.ToString());
            if (strResult.Length == 0)
            {
                MessageBox.Show("Communication Failed!");
            }
            else
            {
                this.showResult(strResult);
                logInfo(string.Format("{0} {1}  {2}", DateTime.Now.ToString("HH:mm:ss"),  op, this.successIsTrue(strResult) ? "Success." : "Failed..."));
                JObject jObj = JObject.Parse(strResult);
                if ((jObj["result"]["Reason"]) != null)
                {
                    logInfo("Reason" + ((string)(jObj["result"]["Reason"]))); 
                }
                if ((jObj["result"]["QRCodeInformation"])!=null)
                {
                    string info =(string) jObj["result"]["QRCodeInformation"];
                    this.txtQRData.Text = info;
                    EncodingOptions options = null;
                    BarcodeWriter writer = null;
                    options = new QrCodeEncodingOptions
                    {
                        DisableECI = true,
                        CharacterSet = "UTF-8",
                        Margin = 1,
                        Width = pictureBoxQr.Width,
                        Height = pictureBoxQr.Height
                    };
                    writer = new BarcodeWriter();
                    writer.Format = BarcodeFormat.QR_CODE;
                    writer.Options = options;
                    Bitmap bitmap = writer.Write(info);
                    pictureBoxQr.Image = bitmap;
                    pictureBoxQr.Visible = true;
                }
            }
        }

        private void btnQRCodeTransparentTransmission_Enable_Click(object sender, EventArgs e)
        {
            if (string.IsNullOrEmpty(this.txtControllerSN.Text))
            {
                MessageBox.Show("Please Input Controller SN...");
                return;
            }
            string op = "FunctionConfig";
            txtReply.Text = "";
            int controllerSN = int.Parse(this.txtControllerSN.Text);
            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "FunctionConfig"));
            webcmd.Add(new JProperty("params", new JArray(new JObject(
                new JProperty("ControllerSN", controllerSN),
                new JProperty("QRCodeTransparentTransmission", "Enabled")
                ))));
            webcmd.Add(new JProperty("id", 1004));
            string strResult = PushToWebWithjson(webcmd.ToString());
            if (strResult.Length == 0)
            {
                MessageBox.Show("Communication Failed!");
            }
            else
            {
                this.showResult(strResult);
                logInfo(string.Format("{0} {1}  {2} {3}", DateTime.Now.ToString("HH:mm:ss"), controllerSN, op, this.successIsTrue(strResult) ? "Success." : "Failed..."));

            }
        }


        private void btnQRCodeTransparentTransmission_Disable_Click(object sender, EventArgs e)
        {
            if (string.IsNullOrEmpty(this.txtControllerSN.Text))
            {
                MessageBox.Show("Please Input Controller SN...");
                return;
            }
            string op = "FunctionConfig";
            txtReply.Text = "";
            int controllerSN = int.Parse(this.txtControllerSN.Text);
            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "FunctionConfig"));
            webcmd.Add(new JProperty("params", new JArray(new JObject(
                new JProperty("ControllerSN", controllerSN),
                new JProperty("QRCodeTransparentTransmission", "Forbidden")
                ))));
            webcmd.Add(new JProperty("id", 1004));
            string strResult = PushToWebWithjson(webcmd.ToString());
            if (strResult.Length == 0)
            {
                MessageBox.Show("Communication Failed!");
            }
            else
            {
                this.showResult(strResult);
                logInfo(string.Format("{0} {1}  {2} {3}", DateTime.Now.ToString("HH:mm:ss"), controllerSN, op, this.successIsTrue(strResult) ? "Success." : "Failed..."));

            }
        }

        private void txt6DigitsPasswordAsCardNO_Enable_Click(object sender, EventArgs e)
        {
            if (string.IsNullOrEmpty(this.txtControllerSN.Text))
            {
                MessageBox.Show("Please Input Controller SN...");
                return;
            }
            string op = "FunctionConfig";
            txtReply.Text = "";
            int controllerSN = int.Parse(this.txtControllerSN.Text);
            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "FunctionConfig"));
            webcmd.Add(new JProperty("params", new JArray(new JObject(
                new JProperty("ControllerSN", controllerSN),
                new JProperty("Input6DigitsPasswordAsCardNO", "Enabled")
                ))));
            webcmd.Add(new JProperty("id", 1004));
            string strResult = PushToWebWithjson(webcmd.ToString());
            if (strResult.Length == 0)
            {
                MessageBox.Show("Communication Failed!");
            }
            else
            {
                this.showResult(strResult);
                logInfo(string.Format("{0} {1}  {2} {3}", DateTime.Now.ToString("HH:mm:ss"), controllerSN, op, this.successIsTrue(strResult) ? "Success." : "Failed..."));

            }
        }

        private void txt6DigitsPasswordAsCardNO_Disable_Click(object sender, EventArgs e)
        {
            if (string.IsNullOrEmpty(this.txtControllerSN.Text))
            {
                MessageBox.Show("Please Input Controller SN...");
                return;
            }
            string op = "FunctionConfig";
            txtReply.Text = "";
            int controllerSN = int.Parse(this.txtControllerSN.Text);
            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "FunctionConfig"));
            webcmd.Add(new JProperty("params", new JArray(new JObject(
                new JProperty("ControllerSN", controllerSN),
                new JProperty("Input6DigitsPasswordAsCardNO", "Forbidden")
                ))));
            webcmd.Add(new JProperty("id", 1004));
            string strResult = PushToWebWithjson(webcmd.ToString());
            if (strResult.Length == 0)
            {
                MessageBox.Show("Communication Failed!");
            }
            else
            {
                this.showResult(strResult);
                logInfo(string.Format("{0} {1}  {2} {3}", DateTime.Now.ToString("HH:mm:ss"), controllerSN, op, this.successIsTrue(strResult) ? "Success." : "Failed..."));

            }
        }

        private void btn6DigitsPasswordAuthorization_Click(object sender, EventArgs e)
        {
            if (string.IsNullOrEmpty(this.txtControllerSN.Text))
            {
                MessageBox.Show("Please Input Controller SN...");
                return;
            }

            string op = "AddEditPrivilege";
            txtReply.Text = "";
            int controllerSN = int.Parse(this.txtControllerSN.Text);
            Int64 cardno = 0;
            if (!Int64.TryParse(this.txt6DigitsPassword.Text,out cardno))
            {
                MessageBox.Show("Please input 6 digits password..");
                return;
            }
            if (cardno.ToString().Length != 6)
            {
                MessageBox.Show("Please input 6 digits password..");
                return;
            }
            string startTime = "2022-01-01 00:00;00";  
            string endTime = "2099-12-31 23:59;59";  
            if (chkOnlyforTheSameDay.Checked)
            {
                startTime = DateTime.Now.ToString("yyyy-MM-dd 00:00;00");
                endTime = DateTime.Now.ToString("yyyy-MM-dd 23:59;59");
            }
            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "AddEditPrivilege"));
            int controlseg = 1;
            if (chkOnlyOnce.Checked)
            {
                webcmd.Add(new JProperty("params", new JArray(
                    new JObject(new JProperty("ControllerSN", controllerSN),
                    new JProperty("Privilege", new JArray(new JObject(
                        new JProperty("CardNO", new JArray(cardno)),
                        new JProperty("BeginDateTime", startTime),
                        new JProperty("EndDateTime", endTime),
                        new JProperty("Door1TimeProfileID", controlseg),
                        new JProperty("Door2TimeProfileID", controlseg),
                        new JProperty("Door3TimeProfileID", controlseg),
                        new JProperty("Door4TimeProfileID", controlseg),
                        new JProperty("OnlyOnce", "Enabled")
                        ))
                    )))));
            }
            else
            {
                webcmd.Add(new JProperty("params", new JArray(
                        new JObject(new JProperty("ControllerSN", controllerSN),
                        new JProperty("Privilege", new JArray(new JObject(
                            new JProperty("CardNO", new JArray(cardno)),
                            new JProperty("BeginDateTime", startTime),
                            new JProperty("EndDateTime", endTime),
                            new JProperty("Door1TimeProfileID", controlseg),
                            new JProperty("Door2TimeProfileID", controlseg),
                            new JProperty("Door3TimeProfileID", controlseg),
                            new JProperty("Door4TimeProfileID", controlseg)
                            ))
                        )))));
            }
            webcmd.Add(new JProperty("id", 4001));
            string strResult = PushToWebWithjson(webcmd.ToString());
            if (strResult.Length == 0)
            {
                MessageBox.Show("Communication Failed!");
            }
            else
            {
                this.showResult(strResult);
                logInfo(string.Format("{0} {1}  {2} {3}", DateTime.Now.ToString("HH:mm:ss"), controllerSN, op, this.successIsTrue(strResult) ? "Success." : "Failed..."));

            }
        }

        private void btnGetDoorControlParam_Click(object sender, EventArgs e)
        {
            string op = "GetDoorControlParameter";
            txtReply.Text = "";
            int controllerSN = int.Parse(this.txtControllerSN.Text);
            int doorno = int.Parse(txtDoorNO2.Text);
            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "GetDoorControlParameter"));
            webcmd.Add(new JProperty("params", new JArray(new JObject(new JProperty("ControllerSN", controllerSN)))));
            webcmd.Add(new JProperty("id", 1002));
            string strResult = PushToWebWithjson(webcmd.ToString());
            if (strResult.Length == 0)
            {
                MessageBox.Show("Communication Failed!");
            }
            else
            {
                this.showResult(strResult);
                logInfo(string.Format("{0} {1}  {2} {3}", DateTime.Now.ToString("HH:mm:ss"), controllerSN, op, this.successIsTrue(strResult) ? "Success." : "Failed..."));
            }
        }

        public string PushToWebWithjson2023(string data, int TimeoutMs = 5000)  
        {
            string retInfo = "";
            try
            {
                string weburl = string.Format("http://{0}:{1}", txtHostIP.Text, txtPortWeb.Text); 
                if (txtHostIP.Text.IndexOf("/") > 0)
                {
                    weburl = string.Format("http://{0}", txtHostIP.Text);
                }
                byte[] byteArray = Encoding.UTF8.GetBytes(data);
                HttpWebRequest webRequest = (HttpWebRequest)WebRequest.Create(new Uri(weburl));
                webRequest.SendChunked = false;
                webRequest.KeepAlive = false;
                webRequest.Timeout = TimeoutMs; 

                webRequest.Method = "POST";
                webRequest.ContentType = "application/json";
                webRequest.ContentLength = byteArray.Length;
                Stream newStream = webRequest.GetRequestStream();
                newStream.Write(byteArray, 0, byteArray.Length);
                newStream.Close();

                HttpWebResponse response = (HttpWebResponse)webRequest.GetResponse();
                StreamReader aspx = new StreamReader(response.GetResponseStream(), Encoding.UTF8);

                retInfo = aspx.ReadToEnd();
            }
            catch (Exception ex)
            {
                Console.WriteLine(ex.ToString());
            }
            return retInfo;
        }

        private void btnSend_Click(object sender, EventArgs e)
        {
            string infocmd = this.txtSend.Text;
            if (string.IsNullOrEmpty(infocmd))
            {
                return;
            }
            txtReply.Text = ""; 
            lblReply.Text = ""; 
            string strResult = PushToWebWithjson2023(infocmd); 
            if (strResult.Length == 0)
            {
                MessageBox.Show("Communication Failed!");
            }
            else
            {
                this.showResult(strResult);
                logInfo(string.Format("{0} {1}  {2} {3}", DateTime.Now.ToString("HH:mm:ss"), "", "Direct Send", this.successIsTrue(strResult) ? "Success." : "Failed..."));
            }
        }       
    }
}
