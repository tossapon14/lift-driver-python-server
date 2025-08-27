namespace WindowsFormsApp1webapi
{
    partial class Form2RealMonitor_websocket
    {
        /// <summary>
        /// Required designer variable.
        /// </summary>
        private System.ComponentModel.IContainer components = null;

        /// <summary>
        /// Clean up any resources being used.
        /// </summary>
        /// <param name="disposing">true if managed resources should be disposed; otherwise, false.</param>
        protected override void Dispose(bool disposing)
        {
            if (disposing && (components != null))
            {
                components.Dispose();
            }
            base.Dispose(disposing);
        }

        #region Windows Form Designer generated code

        /// <summary>
        /// Required method for Designer support - do not modify
        /// the contents of this method with the code editor.
        /// </summary>
        private void InitializeComponent()
        {
            this.components = new System.ComponentModel.Container();
            System.ComponentModel.ComponentResourceManager resources = new System.ComponentModel.ComponentResourceManager(typeof(Form2RealMonitor_websocket));
            this.btnSelectTestCloudServer = new System.Windows.Forms.Button();
            this.label12 = new System.Windows.Forms.Label();
            this.txtControllerSN = new System.Windows.Forms.TextBox();
            this.groupBox1 = new System.Windows.Forms.GroupBox();
            this.label8 = new System.Windows.Forms.Label();
            this.txtWSPort = new System.Windows.Forms.TextBox();
            this.txtHostIP = new System.Windows.Forms.TextBox();
            this.label197 = new System.Windows.Forms.Label();
            this.label7 = new System.Windows.Forms.Label();
            this.txtNewRecords = new System.Windows.Forms.TextBox();
            this.btnStartRealMonitor = new System.Windows.Forms.Button();
            this.backgroundWorker1 = new System.ComponentModel.BackgroundWorker();
            this.txtRegularlyPushInformation = new System.Windows.Forms.TextBox();
            this.label1 = new System.Windows.Forms.Label();
            this.label2 = new System.Windows.Forms.Label();
            this.txtRefreshTime = new System.Windows.Forms.TextBox();
            this.label4 = new System.Windows.Forms.Label();
            this.txtVirtualCardNO = new System.Windows.Forms.TextBox();
            this.label3 = new System.Windows.Forms.Label();
            this.label5 = new System.Windows.Forms.Label();
            this.txtInExit = new System.Windows.Forms.TextBox();
            this.btnRemoteOpenVirtualCard = new System.Windows.Forms.Button();
            this.label6 = new System.Windows.Forms.Label();
            this.txtDoorNO = new System.Windows.Forms.TextBox();
            this.btnStop = new System.Windows.Forms.Button();
            this.lblMonitorStatus = new System.Windows.Forms.Label();
            this.btnRefresh = new System.Windows.Forms.Button();
            this.txtlogInfo = new System.Windows.Forms.TextBox();
            this.chkInvalidCardRemoteOpen = new System.Windows.Forms.CheckBox();
            this.chkAutoClearData = new System.Windows.Forms.CheckBox();
            this.chkQRCodeRemoteOpen = new System.Windows.Forms.CheckBox();
            this.btnHTTP = new System.Windows.Forms.Button();
            this.timer1 = new System.Windows.Forms.Timer(this.components);
            this.btnClear = new System.Windows.Forms.Button();
            this.lstDoors = new System.Windows.Forms.ListView();
            this.imageList1 = new System.Windows.Forms.ImageList(this.components);
            this.btnRemoteOpenSelectedDoor = new System.Windows.Forms.Button();
            this.dgvSwipe = new System.Windows.Forms.DataGridView();
            this.Column8 = new System.Windows.Forms.DataGridViewTextBoxColumn();
            this.Column1 = new System.Windows.Forms.DataGridViewTextBoxColumn();
            this.Column2 = new System.Windows.Forms.DataGridViewTextBoxColumn();
            this.Column3 = new System.Windows.Forms.DataGridViewTextBoxColumn();
            this.Column4 = new System.Windows.Forms.DataGridViewTextBoxColumn();
            this.Column5 = new System.Windows.Forms.DataGridViewTextBoxColumn();
            this.Column6 = new System.Windows.Forms.DataGridViewTextBoxColumn();
            this.Column7 = new System.Windows.Forms.DataGridViewTextBoxColumn();
            this.label9 = new System.Windows.Forms.Label();
            this.groupBox1.SuspendLayout();
            ((System.ComponentModel.ISupportInitialize)(this.dgvSwipe)).BeginInit();
            this.SuspendLayout();
            // 
            // btnSelectTestCloudServer
            // 
            this.btnSelectTestCloudServer.Location = new System.Drawing.Point(506, 16);
            this.btnSelectTestCloudServer.Name = "btnSelectTestCloudServer";
            this.btnSelectTestCloudServer.Size = new System.Drawing.Size(206, 23);
            this.btnSelectTestCloudServer.TabIndex = 139;
            this.btnSelectTestCloudServer.Visible = false; //= "Switch To 139 CloudServer";
            this.btnSelectTestCloudServer.UseVisualStyleBackColor = true;
            this.btnSelectTestCloudServer.Click += new System.EventHandler(this.btnSelectTestCloudServer_Click);
            // 
            // label12
            // 
            this.label12.AutoSize = true;
            this.label12.ForeColor = System.Drawing.Color.Black;
            this.label12.ImeMode = System.Windows.Forms.ImeMode.NoControl;
            this.label12.Location = new System.Drawing.Point(727, 42);
            this.label12.Name = "label12";
            this.label12.Size = new System.Drawing.Size(59, 12);
            this.label12.TabIndex = 137;
            this.label12.Text = "ControllerSN";
            this.label12.TextAlign = System.Drawing.ContentAlignment.MiddleLeft;
            // 
            // txtControllerSN
            // 
            this.txtControllerSN.Location = new System.Drawing.Point(824, 39);
            this.txtControllerSN.Name = "txtControllerSN";
            this.txtControllerSN.Size = new System.Drawing.Size(115, 21);
            this.txtControllerSN.TabIndex = 138;
            this.txtControllerSN.TabStop = false;
            // 
            // groupBox1
            // 
            this.groupBox1.Controls.Add(this.label8);
            this.groupBox1.Controls.Add(this.txtWSPort);
            this.groupBox1.Controls.Add(this.txtHostIP);
            this.groupBox1.Controls.Add(this.label197);
            this.groupBox1.Controls.Add(this.label7);
            this.groupBox1.Location = new System.Drawing.Point(22, 12);
            this.groupBox1.Name = "groupBox1";
            this.groupBox1.Size = new System.Drawing.Size(456, 62);
            this.groupBox1.TabIndex = 136;
            this.groupBox1.TabStop = false;
            this.groupBox1.Text = "1001CloudServer Configuration";
            // 
            // label8
            // 
            this.label8.AutoSize = true;
            this.label8.ForeColor = System.Drawing.Color.Black;
            this.label8.ImeMode = System.Windows.Forms.ImeMode.NoControl;
            this.label8.Location = new System.Drawing.Point(319, 32);
            this.label8.Name = "label8";
            this.label8.Size = new System.Drawing.Size(53, 12);
            this.label8.TabIndex = 115;
            this.label8.Text = "ws Port:";
            // 
            // txtWSPort
            // 
            this.txtWSPort.ForeColor = System.Drawing.Color.Black;
            this.txtWSPort.Location = new System.Drawing.Point(378, 29);
            this.txtWSPort.Name = "txtWSPort";
            this.txtWSPort.Size = new System.Drawing.Size(66, 21);
            this.txtWSPort.TabIndex = 114;
            this.txtWSPort.Text = "61081";
            // 
            // txtHostIP
            // 
            this.txtHostIP.ForeColor = System.Drawing.Color.Black;
            this.txtHostIP.Location = new System.Drawing.Point(143, 29);
            this.txtHostIP.Name = "txtHostIP";
            this.txtHostIP.Size = new System.Drawing.Size(170, 21);
            this.txtHostIP.TabIndex = 110;
            this.txtHostIP.Text = "localhost";
            // 
            // label197
            // 
            this.label197.AutoSize = true;
            this.label197.ForeColor = System.Drawing.Color.Black;
            this.label197.ImeMode = System.Windows.Forms.ImeMode.NoControl;
            this.label197.Location = new System.Drawing.Point(7, 32);
            this.label197.Name = "label197";
            this.label197.Size = new System.Drawing.Size(95, 12);
            this.label197.TabIndex = 111;
            this.label197.Text = "Server IP/Domain:";
            // 
            // label7
            // 
            this.label7.AutoSize = true;
            this.label7.Location = new System.Drawing.Point(263, 3);
            this.label7.Name = "label7";
            this.label7.Size = new System.Drawing.Size(89, 12);
            this.label7.TabIndex = 153;
            this.label7.Text = "ws connected";
            // 
            // txtNewRecords
            // 
            this.txtNewRecords.Location = new System.Drawing.Point(322, 292);
            this.txtNewRecords.MaxLength = 192;
            this.txtNewRecords.Multiline = true;
            this.txtNewRecords.Name = "txtNewRecords";
            this.txtNewRecords.ScrollBars = System.Windows.Forms.ScrollBars.Both;
            this.txtNewRecords.Size = new System.Drawing.Size(388, 141);
            this.txtNewRecords.TabIndex = 140;
            // 
            // btnStartRealMonitor
            // 
            this.btnStartRealMonitor.ImeMode = System.Windows.Forms.ImeMode.NoControl;
            this.btnStartRealMonitor.Location = new System.Drawing.Point(487, 222);
            this.btnStartRealMonitor.Name = "btnStartRealMonitor";
            this.btnStartRealMonitor.Size = new System.Drawing.Size(116, 47);
            this.btnStartRealMonitor.TabIndex = 141;
            this.btnStartRealMonitor.Text = "Start Monitor";
            this.btnStartRealMonitor.UseVisualStyleBackColor = true;
            this.btnStartRealMonitor.Click += new System.EventHandler(this.btnStartRealMonitor_Click);
            // 
            // backgroundWorker1
            // 
            this.backgroundWorker1.DoWork += new System.ComponentModel.DoWorkEventHandler(this.backgroundWorker1_DoWork);
            // 
            // txtRegularlyPushInformation
            // 
            this.txtRegularlyPushInformation.Location = new System.Drawing.Point(18, 283);
            this.txtRegularlyPushInformation.MaxLength = 192;
            this.txtRegularlyPushInformation.Multiline = true;
            this.txtRegularlyPushInformation.Name = "txtRegularlyPushInformation";
            this.txtRegularlyPushInformation.ScrollBars = System.Windows.Forms.ScrollBars.Both;
            this.txtRegularlyPushInformation.Size = new System.Drawing.Size(285, 150);
            this.txtRegularlyPushInformation.TabIndex = 142;
            // 
            // label1
            // 
            this.label1.AutoSize = true;
            this.label1.Location = new System.Drawing.Point(16, 241);
            this.label1.Name = "label1";
            this.label1.Size = new System.Drawing.Size(179, 12);
            this.label1.TabIndex = 143;
            this.label1.Text = "Info";
            // 
            // label2
            // 
            this.label2.AutoSize = true;
            this.label2.Location = new System.Drawing.Point(526, 272);
            this.label2.Name = "label2";
            this.label2.Size = new System.Drawing.Size(161, 12);
            this.label2.TabIndex = 143;
            this.label2.Text = "Records";
            // 
            // txtRefreshTime
            // 
            this.txtRefreshTime.ForeColor = System.Drawing.Color.Black;
            this.txtRefreshTime.Location = new System.Drawing.Point(102, 256);
            this.txtRefreshTime.Name = "txtRefreshTime";
            this.txtRefreshTime.Size = new System.Drawing.Size(159, 21);
            this.txtRefreshTime.TabIndex = 144;
            // 
            // label4
            // 
            this.label4.AutoSize = true;
            this.label4.ForeColor = System.Drawing.Color.Black;
            this.label4.ImeMode = System.Windows.Forms.ImeMode.NoControl;
            this.label4.Location = new System.Drawing.Point(737, 123);
            this.label4.Name = "label4";
            this.label4.Size = new System.Drawing.Size(53, 12);
            this.label4.TabIndex = 151;
            this.label4.Text = "VirtualCardNO";
            this.label4.TextAlign = System.Drawing.ContentAlignment.MiddleLeft;
            // 
            // txtVirtualCardNO
            // 
            this.txtVirtualCardNO.Location = new System.Drawing.Point(824, 117);
            this.txtVirtualCardNO.Name = "txtVirtualCardNO";
            this.txtVirtualCardNO.Size = new System.Drawing.Size(115, 21);
            this.txtVirtualCardNO.TabIndex = 152;
            this.txtVirtualCardNO.TabStop = false;
            this.txtVirtualCardNO.Text = "9991";
            // 
            // label3
            // 
            this.label3.AutoSize = true;
            this.label3.ForeColor = System.Drawing.Color.Black;
            this.label3.ImeMode = System.Windows.Forms.ImeMode.NoControl;
            this.label3.Location = new System.Drawing.Point(856, 96);
            this.label3.Name = "label3";
            this.label3.Size = new System.Drawing.Size(71, 12);
            this.label3.TabIndex = 150;
            this.label3.Text = "(1-In,2-Exit)";
            this.label3.TextAlign = System.Drawing.ContentAlignment.MiddleLeft;
            // 
            // label5
            // 
            this.label5.AutoSize = true;
            this.label5.ForeColor = System.Drawing.Color.Black;
            this.label5.ImeMode = System.Windows.Forms.ImeMode.NoControl;
            this.label5.Location = new System.Drawing.Point(737, 96);
            this.label5.Name = "label5";
            this.label5.Size = new System.Drawing.Size(53, 12);
            this.label5.TabIndex = 148;
            this.label5.Text = "InExit";
            this.label5.TextAlign = System.Drawing.ContentAlignment.MiddleLeft;
            // 
            // txtInExit
            // 
            this.txtInExit.Location = new System.Drawing.Point(823, 93);
            this.txtInExit.Name = "txtInExit";
            this.txtInExit.Size = new System.Drawing.Size(27, 21);
            this.txtInExit.TabIndex = 149;
            this.txtInExit.TabStop = false;
            this.txtInExit.Text = "1";
            // 
            // btnRemoteOpenVirtualCard
            // 
            this.btnRemoteOpenVirtualCard.ImeMode = System.Windows.Forms.ImeMode.NoControl;
            this.btnRemoteOpenVirtualCard.Location = new System.Drawing.Point(824, 201);
            this.btnRemoteOpenVirtualCard.Name = "btnRemoteOpenVirtualCard";
            this.btnRemoteOpenVirtualCard.Size = new System.Drawing.Size(172, 26);
            this.btnRemoteOpenVirtualCard.TabIndex = 147;
            this.btnRemoteOpenVirtualCard.Text = "RemoteOpen(VirtualNO)";
            this.btnRemoteOpenVirtualCard.UseVisualStyleBackColor = true;
            this.btnRemoteOpenVirtualCard.Click += new System.EventHandler(this.btnRemoteOpenVirtualCard_Click);
            // 
            // label6
            // 
            this.label6.AutoSize = true;
            this.label6.ForeColor = System.Drawing.Color.Black;
            this.label6.ImeMode = System.Windows.Forms.ImeMode.NoControl;
            this.label6.Location = new System.Drawing.Point(757, 70);
            this.label6.Name = "label6";
            this.label6.Size = new System.Drawing.Size(29, 12);
            this.label6.TabIndex = 145;
            this.label6.Text = "DoorNO";
            this.label6.TextAlign = System.Drawing.ContentAlignment.MiddleLeft;
            // 
            // txtDoorNO
            // 
            this.txtDoorNO.Location = new System.Drawing.Point(824, 66);
            this.txtDoorNO.Name = "txtDoorNO";
            this.txtDoorNO.Size = new System.Drawing.Size(115, 21);
            this.txtDoorNO.TabIndex = 146;
            this.txtDoorNO.TabStop = false;
            this.txtDoorNO.Text = "1";
            // 
            // btnStop
            // 
            this.btnStop.ImeMode = System.Windows.Forms.ImeMode.NoControl;
            this.btnStop.Location = new System.Drawing.Point(609, 221);
            this.btnStop.Name = "btnStop";
            this.btnStop.Size = new System.Drawing.Size(101, 48);
            this.btnStop.TabIndex = 141;
            this.btnStop.Text = "Stop";
            this.btnStop.UseVisualStyleBackColor = true;
            this.btnStop.Click += new System.EventHandler(this.btnStop_Click);
            // 
            // lblMonitorStatus
            // 
            this.lblMonitorStatus.AutoSize = true;
            this.lblMonitorStatus.Location = new System.Drawing.Point(504, 50);
            this.lblMonitorStatus.Name = "lblMonitorStatus";
            this.lblMonitorStatus.Size = new System.Drawing.Size(65, 12);
            this.lblMonitorStatus.TabIndex = 153;
            this.lblMonitorStatus.Text = "Status: ";
            // 
            // btnRefresh
            // 
            this.btnRefresh.ImeMode = System.Windows.Forms.ImeMode.NoControl;
            this.btnRefresh.Location = new System.Drawing.Point(19, 254);
            this.btnRefresh.Name = "btnRefresh";
            this.btnRefresh.Size = new System.Drawing.Size(77, 23);
            this.btnRefresh.TabIndex = 154;
            this.btnRefresh.Text = "Refresh";
            this.btnRefresh.UseVisualStyleBackColor = true;
            this.btnRefresh.Click += new System.EventHandler(this.btnRefresh_Click);
            // 
            // txtlogInfo
            // 
            this.txtlogInfo.Anchor = ((System.Windows.Forms.AnchorStyles)((((System.Windows.Forms.AnchorStyles.Top | System.Windows.Forms.AnchorStyles.Bottom) 
            | System.Windows.Forms.AnchorStyles.Left) 
            | System.Windows.Forms.AnchorStyles.Right)));
            this.txtlogInfo.Location = new System.Drawing.Point(729, 241);
            this.txtlogInfo.MaxLength = 192;
            this.txtlogInfo.Multiline = true;
            this.txtlogInfo.Name = "txtlogInfo";
            this.txtlogInfo.ScrollBars = System.Windows.Forms.ScrollBars.Both;
            this.txtlogInfo.Size = new System.Drawing.Size(267, 484);
            this.txtlogInfo.TabIndex = 155;
            // 
            // chkInvalidCardRemoteOpen
            // 
            this.chkInvalidCardRemoteOpen.AutoSize = true;
            this.chkInvalidCardRemoteOpen.BackColor = System.Drawing.Color.Yellow;
            this.chkInvalidCardRemoteOpen.Location = new System.Drawing.Point(729, 164);
            this.chkInvalidCardRemoteOpen.Name = "chkInvalidCardRemoteOpen";
            this.chkInvalidCardRemoteOpen.Size = new System.Drawing.Size(108, 16);
            this.chkInvalidCardRemoteOpen.TabIndex = 156;
            this.chkInvalidCardRemoteOpen.Text = "Invalid Card Remote Open";
            this.chkInvalidCardRemoteOpen.UseVisualStyleBackColor = false;
            // 
            // chkAutoClearData
            // 
            this.chkAutoClearData.AutoSize = true;
            this.chkAutoClearData.BackColor = System.Drawing.Color.Yellow;
            this.chkAutoClearData.Location = new System.Drawing.Point(629, 0);
            this.chkAutoClearData.Name = "chkAutoClearData";
            this.chkAutoClearData.Size = new System.Drawing.Size(120, 16);
            this.chkAutoClearData.TabIndex = 156;
            this.chkAutoClearData.Text = "Display 1000 recs";
            this.chkAutoClearData.UseVisualStyleBackColor = false;
            // 
            // chkQRCodeRemoteOpen
            // 
            this.chkQRCodeRemoteOpen.AutoSize = true;
            this.chkQRCodeRemoteOpen.BackColor = System.Drawing.Color.Yellow;
            this.chkQRCodeRemoteOpen.Location = new System.Drawing.Point(729, 179);
            this.chkQRCodeRemoteOpen.Name = "chkQRCodeRemoteOpen";
            this.chkQRCodeRemoteOpen.Size = new System.Drawing.Size(132, 16);
            this.chkQRCodeRemoteOpen.TabIndex = 156;
            this.chkQRCodeRemoteOpen.Text = "QR Code RemoteOpen";
            this.chkQRCodeRemoteOpen.UseVisualStyleBackColor = false;
            // 
            // btnHTTP
            // 
            this.btnHTTP.ImeMode = System.Windows.Forms.ImeMode.NoControl;
            this.btnHTTP.Location = new System.Drawing.Point(786, 7);
            this.btnHTTP.Name = "btnHTTP";
            this.btnHTTP.Size = new System.Drawing.Size(131, 26);
            this.btnHTTP.TabIndex = 157;
            this.btnHTTP.Text = "HTTP Op";
            this.btnHTTP.UseVisualStyleBackColor = true;
            this.btnHTTP.Click += new System.EventHandler(this.btnHTTP_Click);
            // 
            // timer1
            // 
            this.timer1.Enabled = true;
            this.timer1.Interval = 500;
            this.timer1.Tick += new System.EventHandler(this.timer1_Tick);
            // 
            // btnClear
            // 
            this.btnClear.ImeMode = System.Windows.Forms.ImeMode.NoControl;
            this.btnClear.Location = new System.Drawing.Point(729, 204);
            this.btnClear.Name = "btnClear";
            this.btnClear.Size = new System.Drawing.Size(66, 23);
            this.btnClear.TabIndex = 158;
            this.btnClear.Text = "Clear";
            this.btnClear.UseVisualStyleBackColor = true;
            this.btnClear.Click += new System.EventHandler(this.btnClear_Click);
            // 
            // lstDoors
            // 
            this.lstDoors.BackColor = System.Drawing.SystemColors.Window;
            this.lstDoors.BackgroundImageTiled = true;
            this.lstDoors.ForeColor = System.Drawing.SystemColors.WindowText;
            this.lstDoors.HideSelection = false;
            this.lstDoors.LargeImageList = this.imageList1;
            this.lstDoors.Location = new System.Drawing.Point(24, 77);
            this.lstDoors.Name = "lstDoors";
            this.lstDoors.Size = new System.Drawing.Size(688, 139);
            this.lstDoors.SmallImageList = this.imageList1;
            this.lstDoors.TabIndex = 159;
            this.lstDoors.UseCompatibleStateImageBehavior = false;
            // 
            // imageList1
            // 
            this.imageList1.ImageStream = ((System.Windows.Forms.ImageListStreamer)(resources.GetObject("imageList1.ImageStream")));
            this.imageList1.TransparentColor = System.Drawing.Color.Transparent;
            this.imageList1.Images.SetKeyName(0, "Door_NormalOpen.png");
            this.imageList1.Images.SetKeyName(1, "Door_NormalClose.png");
            this.imageList1.Images.SetKeyName(2, "Door_NotConnected.png");
            // 
            // btnRemoteOpenSelectedDoor
            // 
            this.btnRemoteOpenSelectedDoor.ImeMode = System.Windows.Forms.ImeMode.NoControl;
            this.btnRemoteOpenSelectedDoor.Location = new System.Drawing.Point(271, 222);
            this.btnRemoteOpenSelectedDoor.Name = "btnRemoteOpenSelectedDoor";
            this.btnRemoteOpenSelectedDoor.Size = new System.Drawing.Size(182, 55);
            this.btnRemoteOpenSelectedDoor.TabIndex = 160;
            this.btnRemoteOpenSelectedDoor.Text = "RemoteOpenDoor";
            this.btnRemoteOpenSelectedDoor.UseVisualStyleBackColor = true;
            this.btnRemoteOpenSelectedDoor.Click += new System.EventHandler(this.btnRemoteOpenSelectedDoor_Click);
            // 
            // dgvSwipe
            // 
            this.dgvSwipe.AllowUserToAddRows = false;
            this.dgvSwipe.AllowUserToDeleteRows = false;
            this.dgvSwipe.Anchor = ((System.Windows.Forms.AnchorStyles)(((System.Windows.Forms.AnchorStyles.Top | System.Windows.Forms.AnchorStyles.Bottom) 
            | System.Windows.Forms.AnchorStyles.Left)));
            this.dgvSwipe.ColumnHeadersHeightSizeMode = System.Windows.Forms.DataGridViewColumnHeadersHeightSizeMode.AutoSize;
            this.dgvSwipe.Columns.AddRange(new System.Windows.Forms.DataGridViewColumn[] {
            this.Column8,
            this.Column1,
            this.Column2,
            this.Column3,
            this.Column4,
            this.Column5,
            this.Column6,
            this.Column7});
            this.dgvSwipe.Location = new System.Drawing.Point(11, 439);
            this.dgvSwipe.Name = "dgvSwipe";
            this.dgvSwipe.ReadOnly = true;
            this.dgvSwipe.RowTemplate.Height = 23;
            this.dgvSwipe.Size = new System.Drawing.Size(709, 286);
            this.dgvSwipe.TabIndex = 161;
            // 
            // Column8
            // 
            this.Column8.HeaderText = "SN";
            this.Column8.Name = "Column8";
            this.Column8.ReadOnly = true;
            this.Column8.Width = 80;
            // 
            // Column1
            // 
            this.Column1.HeaderText = "Index";
            this.Column1.Name = "Column1";
            this.Column1.ReadOnly = true;
            this.Column1.Width = 60;
            // 
            // Column2
            // 
            this.Column2.HeaderText = "CardNO";
            this.Column2.Name = "Column2";
            this.Column2.ReadOnly = true;
            // 
            // Column3
            // 
            this.Column3.HeaderText = "Time";
            this.Column3.Name = "Column3";
            this.Column3.ReadOnly = true;
            this.Column3.Width = 150;
            // 
            // Column4
            // 
            this.Column4.HeaderText = "DoorNO";
            this.Column4.Name = "Column4";
            this.Column4.ReadOnly = true;
            this.Column4.Width = 40;
            // 
            // Column5
            // 
            this.Column5.HeaderText = "InExit";
            this.Column5.Name = "Column5";
            this.Column5.ReadOnly = true;
            this.Column5.Width = 40;
            // 
            // Column6
            // 
            this.Column6.HeaderText = "Status";
            this.Column6.Name = "Column6";
            this.Column6.ReadOnly = true;
            this.Column6.Width = 40;
            // 
            // Column7
            // 
            this.Column7.AutoSizeMode = System.Windows.Forms.DataGridViewAutoSizeColumnMode.Fill;
            this.Column7.HeaderText = "Description";
            this.Column7.Name = "Column7";
            this.Column7.ReadOnly = true;
            // 
            // label9
            // 
            this.label9.AutoSize = true;
            this.label9.BackColor = System.Drawing.Color.Yellow;
            this.label9.Font = new System.Drawing.Font("Arial", 12F, System.Drawing.FontStyle.Regular, System.Drawing.GraphicsUnit.Point, ((byte)(134)));
            this.label9.Location = new System.Drawing.Point(713, 140);
            this.label9.Margin = new System.Windows.Forms.Padding(2, 0, 2, 0);
            this.label9.Name = "label9";
            this.label9.Size = new System.Drawing.Size(264, 16);
            this.label9.TabIndex = 162;
            this.label9.Text = "Options";
            // 
            // Form2RealMonitor_websocket
            // 
            this.AutoScaleDimensions = new System.Drawing.SizeF(6F, 12F);
            this.AutoScaleMode = System.Windows.Forms.AutoScaleMode.Font;
            this.ClientSize = new System.Drawing.Size(1008, 729);
            this.Controls.Add(this.label9);
            this.Controls.Add(this.dgvSwipe);
            this.Controls.Add(this.btnRemoteOpenSelectedDoor);
            this.Controls.Add(this.lstDoors);
            this.Controls.Add(this.btnClear);
            this.Controls.Add(this.btnHTTP);
            this.Controls.Add(this.chkQRCodeRemoteOpen);
            this.Controls.Add(this.chkInvalidCardRemoteOpen);
            this.Controls.Add(this.chkAutoClearData);
            this.Controls.Add(this.txtlogInfo);
            this.Controls.Add(this.btnRefresh);
            this.Controls.Add(this.lblMonitorStatus);
            this.Controls.Add(this.label4);
            this.Controls.Add(this.txtVirtualCardNO);
            this.Controls.Add(this.label3);
            this.Controls.Add(this.label5);
            this.Controls.Add(this.txtInExit);
            this.Controls.Add(this.btnRemoteOpenVirtualCard);
            this.Controls.Add(this.label6);
            this.Controls.Add(this.txtDoorNO);
            this.Controls.Add(this.txtRefreshTime);
            this.Controls.Add(this.label2);
            this.Controls.Add(this.label1);
            this.Controls.Add(this.txtRegularlyPushInformation);
            this.Controls.Add(this.btnStop);
            this.Controls.Add(this.btnStartRealMonitor);
            this.Controls.Add(this.txtNewRecords);
            this.Controls.Add(this.btnSelectTestCloudServer);
            this.Controls.Add(this.label12);
            this.Controls.Add(this.txtControllerSN);
            this.Controls.Add(this.groupBox1);
            this.Name = "Form2RealMonitor_websocket";
            this.Text = "Form2 Real Monitor_websocket";
            this.Load += new System.EventHandler(this.Form2RealMonitor_websocket_Load);
            this.groupBox1.ResumeLayout(false);
            this.groupBox1.PerformLayout();
            ((System.ComponentModel.ISupportInitialize)(this.dgvSwipe)).EndInit();
            this.ResumeLayout(false);
            this.PerformLayout();

        }

        #endregion

        private System.Windows.Forms.Button btnSelectTestCloudServer;
        private System.Windows.Forms.Label label12;
        private System.Windows.Forms.GroupBox groupBox1;
        private System.Windows.Forms.Label label8;
        private System.Windows.Forms.TextBox txtWSPort;
        private System.Windows.Forms.TextBox txtHostIP;
        private System.Windows.Forms.Label label197;
        private System.Windows.Forms.TextBox txtNewRecords;
        private System.Windows.Forms.Button btnStartRealMonitor;
        private System.ComponentModel.BackgroundWorker backgroundWorker1;
        private System.Windows.Forms.TextBox txtRegularlyPushInformation;
        private System.Windows.Forms.Label label1;
        private System.Windows.Forms.Label label2;
        private System.Windows.Forms.TextBox txtRefreshTime;
        private System.Windows.Forms.Label label4;
        private System.Windows.Forms.TextBox txtVirtualCardNO;
        private System.Windows.Forms.Label label3;
        private System.Windows.Forms.Label label5;
        private System.Windows.Forms.TextBox txtInExit;
        private System.Windows.Forms.Button btnRemoteOpenVirtualCard;
        private System.Windows.Forms.Label label6;
        private System.Windows.Forms.TextBox txtDoorNO;
        private System.Windows.Forms.Button btnStop;
        private System.Windows.Forms.Label lblMonitorStatus;
        private System.Windows.Forms.Button btnRefresh;
        private System.Windows.Forms.TextBox txtlogInfo;
        private System.Windows.Forms.CheckBox chkInvalidCardRemoteOpen;
        private System.Windows.Forms.CheckBox chkAutoClearData;
        private System.Windows.Forms.CheckBox chkQRCodeRemoteOpen;
        private System.Windows.Forms.Button btnHTTP;
        private System.Windows.Forms.Timer timer1;
        private System.Windows.Forms.Label label7;
        private System.Windows.Forms.Button btnClear;
        public System.Windows.Forms.ListView lstDoors;
        private System.Windows.Forms.ImageList imageList1;
        private System.Windows.Forms.Button btnRemoteOpenSelectedDoor;
        private System.Windows.Forms.DataGridView dgvSwipe;
        private System.Windows.Forms.DataGridViewTextBoxColumn Column8;
        private System.Windows.Forms.DataGridViewTextBoxColumn Column1;
        private System.Windows.Forms.DataGridViewTextBoxColumn Column2;
        private System.Windows.Forms.DataGridViewTextBoxColumn Column3;
        private System.Windows.Forms.DataGridViewTextBoxColumn Column4;
        private System.Windows.Forms.DataGridViewTextBoxColumn Column5;
        private System.Windows.Forms.DataGridViewTextBoxColumn Column6;
        private System.Windows.Forms.DataGridViewTextBoxColumn Column7;
        public System.Windows.Forms.TextBox txtControllerSN;
        private System.Windows.Forms.Label label9;
    }
}