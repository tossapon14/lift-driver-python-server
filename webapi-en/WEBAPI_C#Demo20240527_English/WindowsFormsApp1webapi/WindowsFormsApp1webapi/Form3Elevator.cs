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
    public partial class Form3Elevator : Form
    {
        public Form3Elevator()
        {
            InitializeComponent();
        }
        public Form2RealMonitor_websocket frm实时监控 = null; 
        private void Form1_Load(object sender, EventArgs e)
        {
            this.btnStartRealMonitor.Visible = false;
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
            int doorno = int.Parse(txtFloorNO.Text);
            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "RemoteOpenDoor"));
            webcmd.Add(new JProperty("params", new JArray(new JObject(new JProperty("ControllerSN", controllerSN), new JProperty("DirectToFloorNO", doorno)))));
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

      
         private void btnSelectTestCloudServer_Click(object sender, EventArgs e)
        {
            this.txtHostIP.Text = "webapi.wiegand.com.cn";
            this.txtPortWeb.Text = "61080";
            this.txtControllerSN.Text = "253118302";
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
            int doorno = int.Parse(txtFloorNO.Text);
            Int64 cardno = Int64.Parse(txtCardNO.Text);
            string startTime = dtpActivate.Value.ToString("yyyy-MM-dd ")+dateBeginHMS1.Value.ToString("HH:mm:ss");
            string endTime = dtpDeactivate.Value.ToString("yyyy-MM-dd ")+dateEndHMS1.Value.ToString("HH:mm:ss");
            JArray jfloor = new JArray();
            string[] arrfloor = this.txtAllowFloors.Text.Split(',');
            foreach (string itm in arrfloor)
            {
                jfloor.Add(int.Parse(itm));
            }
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
                    new JProperty("AllowFloorsNO", jfloor),
                    new JProperty("UserPassword", int.Parse(this.txtUserPassword.Text))
                    ))
                )))));
            webcmd.Add(new JProperty("id", 4001));
            
            logInfo(webcmd.ToString()); 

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
            if (string.IsNullOrEmpty(this.txtControllerSN.Text))
            {
                MessageBox.Show("Please Input Controller SN...");
                return;
            }
            if (MessageBox.Show(((Button)sender).Text + "?", "Confirm", MessageBoxButtons.YesNo) == System.Windows.Forms.DialogResult.No)
            {
                return;
            }
            string op = "DeletePrivilege";
            txtReply.Text = "";
            int controllerSN = int.Parse(this.txtControllerSN.Text);
            int doorno = int.Parse(txtFloorNO.Text);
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
            int doorno = int.Parse(txtFloorNO.Text);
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
            int doorno = int.Parse(txtFloorNO.Text);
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
            int doorno = int.Parse(txtFloorNO.Text);
            Int64 cardnoStart = Int64.Parse(txtCardNO.Text);
            int total = int.Parse(txtTotalCardNumber.Text);
            string startTime = dtpActivate.Value.ToString("yyyy-MM-dd ") + dateBeginHMS1.Value.ToString("HH:mm:ss");
            string endTime = dtpDeactivate.Value.ToString("yyyy-MM-dd ") + dateEndHMS1.Value.ToString("HH:mm:ss");
            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "UploadAllPrivileges"));
            JArray jfloor = new JArray();
            string[] arrfloor = this.txtAllowFloors.Text.Split(',');
            foreach (string itm in arrfloor)
            {
                jfloor.Add(int.Parse(itm));
            }
            JArray arrpriv = new JArray();
            for (int i = 0; i < total; i++)
            {
                JObject userpriv = new JObject(
                   new JProperty("CardNO", new JArray(cardnoStart)),
                   new JProperty("BeginDateTime", startTime),
                   new JProperty("EndDateTime", endTime),
                   new JProperty("Door1TimeProfileID", int.Parse(this.txtDoor1TimeProfileID.Text)),
                   new JProperty("AllowFloorsNO", jfloor),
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
            int doorno = int.Parse(txtFloorNO.Text);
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
                        logInfo("GotPrivilegeNumber" + ((int)(jObj["result"]["GotPrivilegeNumber"])).ToString());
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
                                     (string)JsonConvert.SerializeObject(jrec["AllowFloorsNO"])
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

   

             private void btn直达楼层_Click(object sender, EventArgs e)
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
            int floorno = int.Parse(txtFloorNO.Text);
            JObject webcmd = new JObject();
            webcmd.Add(new JProperty("jsonrpc", "2.0"));
            webcmd.Add(new JProperty("method", "RemoteOpenDoor"));
            webcmd.Add(new JProperty("params", new JArray(new JObject(new JProperty("ControllerSN", controllerSN), new JProperty("DirectToFloorNO", floorno)))));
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
            }
            return bRet;
        }

        public void showResult(string strResult)
        {
            txtReply.Text = JObject.Parse(strResult).ToString();
        }
        public void showSend(string strSend)
        {
            this.txtSend.Text = JObject.Parse(strSend).ToString();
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

        private void btnEnableAllowNormalOpenFloor_Click(object sender, EventArgs e)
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
            JArray jfloor = new JArray();
            string[] arrfloor = this.txtAllowNormalOpenFloor.Text.Split(',');
            foreach (string itm in arrfloor)
            {
                jfloor.Add(int.Parse(itm));
            }
            webcmd.Add(new JProperty("params", new JArray(new JObject(
                new JProperty("ControllerSN", controllerSN),
                new JProperty("AllowNormalOpenFloors", jfloor)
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

        private void btnDisableAllowNormalOpenFloor_Click(object sender, EventArgs e)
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
            JArray jfloor = new JArray();
            string[] arrfloor = { "0" };
            foreach (string itm in arrfloor)
            {
                jfloor.Add(int.Parse(itm));
            }
            webcmd.Add(new JProperty("params", new JArray(new JObject(
                new JProperty("ControllerSN", controllerSN),
                new JProperty("AllowNormalOpenFloors", jfloor)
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
    }
}
