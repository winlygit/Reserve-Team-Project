import subprocess
import sys
from pathlib import Path

def get_base_dir() -> Path:
    if getattr(sys, "frozen", False):
        # 打包后exe所在目录
        return Path(sys.executable).parent
    # 开发时：当前 py 文件所在目录
    return Path(__file__).parent

BASE_DIR = get_base_dir()
QSS_FILE = BASE_DIR /"theme"/ "style.qss"


UI_FILE = BASE_DIR / "mainwindow.ui"
PY_FILE = BASE_DIR / "ui_mainwindow.py"

def compile_ui():
    if not UI_FILE.exists():
        print(f"找不到 {UI_FILE}")
        return

    if PY_FILE.exists() and PY_FILE.stat().st_mtime >= UI_FILE.stat().st_mtime:
        return

    print("检测到ui更新")
    result = subprocess.run(
        ["pyside6-uic", str(UI_FILE), "-o", str(PY_FILE)],
        capture_output=True,
        text=True
    )
    if result.returncode != 0:
        print("转译失败：", result.stderr)
        sys.exit(1)
    print("转译完成")

# compile_ui()
import qt_modern_style
import json,resources_rc,shutil,re,copy,math,struct
from utils.config import load_config,save_config,DEFAULT_CONFIG
from utils.paths import resolve_path,get_bg_dir
from PySide6.QtWidgets import QApplication, QMainWindow,QMessageBox,QWidget,QPlainTextEdit,QFileDialog,QVBoxLayout
from PySide6.QtSerialPort import QSerialPort, QSerialPortInfo
from PySide6.QtGui import QPainter, QPixmap,QPen,QColor
from PySide6.QtCore import Qt,QTimer,QPointF
from ui_mainwindow import Ui_MainWindow
from functools import partial
#加载qss文件
def load_qss():
    if QSS_FILE.exists():
        with open(QSS_FILE, "r", encoding="utf-8") as f:
            return f.read()
    return ""

DEFAULT_BG = ":/images/111.png"#程序内置背景图片的路径
#加载背景
def load_background(cfg: dict) -> QPixmap:
    bg_path = cfg.get("background", {}).get("path", "")
    if bg_path:
        path = resolve_path(bg_path)
        if path.exists():
            pix = QPixmap(str(path))
            if not pix.isNull():
                return pix
    return QPixmap(DEFAULT_BG)


#窗口
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        #初始化
        self.serial = QSerialPort(self)
        self.init_comboboxes()
        self.cfg = load_config()
        self.bg = load_background(self.cfg)
        self.apply_config(self.cfg)

        self.ui.text_log.setReadOnly(True)
        self.ui.text_log.setMaximumBlockCount(10000)
        self.ui.text_log.setLineWrapMode(QPlainTextEdit.LineWrapMode.NoWrap)

        self.refresh()
        self.config_dirty = False

        # 风帆控件
        self.pendulum = PendulumWidget(self.ui.frame_show)
        layout = QVBoxLayout(self.ui.frame_show)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.pendulum)

        # 串口缓冲区
        self.rx_buffer = ""
        self.display_buffer = ""
        #寻帧正则表达式
        self._FRAME_RE = re.compile(r"A:(-?\d+(?:\.\d+)?)V:(-?\d+(?:\.\d+)?)")


        #信号与槽函数的连接
        self._connect_dirty_tracking()

        self.ui.btn_refresh.clicked.connect(self.refresh)
        self.ui.btn_refresh.setIcon(qt_modern_style.get_icon("refresh"))

        self.ui.btn_connect.clicked.connect(self.toggle_connection)
        self.ui.btn_connect.setIcon(qt_modern_style.get_icon("vm-connect"))

        self.ui.btn_1.clicked.connect(self.click_cmd1)
        self.ui.btn_1.setIcon(qt_modern_style.get_icon("arrow-up"))
        self.ui.input_1_target.returnPressed.connect(self.click_cmd1)

        self.ui.btn_2.clicked.connect(self.click_cmd2)

        self.ui.btn_3.clicked.connect(self.click_cmd3)
        self.ui.btn_3.setIcon(qt_modern_style.get_icon("arrow-up"))
        self.ui.input_3_a.returnPressed.connect(self.click_cmd3)
        self.ui.input_3_b.returnPressed.connect(self.click_cmd3)
        self.ui.input_3_n.returnPressed.connect(self.click_cmd3)

        self.ui.btn_4.clicked.connect(self.click_cmd4)
        self.ui.btn_4.setIcon(qt_modern_style.get_icon("arrow-up"))
        self.ui.input_4_a.returnPressed.connect(self.click_cmd4)
        self.ui.input_4_b.returnPressed.connect(self.click_cmd4)

        self.serial.readyRead.connect(self.on_serial_ready)
        self.btn_connect()
        self.ui.btn_clear.clicked.connect(self.on_clear_clicked)

        self.ui.export_cfg.triggered.connect(self.on_export_config)
        self.ui.import_cfg.triggered.connect(self.on_import_config)
        self.ui.save_cfg.triggered.connect(self.do_save)
        self.ui.recov_cfg.triggered.connect(self.on_reset_config)
        self.ui.set_bg.triggered.connect(self.on_pick_background)
        self.ui.groupBox.setVisible(False)
        self.ui.set_frame.triggered.connect(self.open_groupbox)

        self.ui.btn_groupbox.clicked.connect(self.close_groupbox)
        self.ui.about.triggered.connect(self.on_about)

        self.ui.tabWidget.setTabIcon(0,qt_modern_style.get_icon("settings"))
        self.ui.tabWidget.setTabIcon(1, qt_modern_style.get_icon("heart"))
    #顶部菜单关于，点击后显示内容
    def on_about(self):
        QMessageBox.about(
            self,
            "关于",
            "<h3>串口助手 v1.2</h3>"
                "<p>作者：Winly（不忘内心澄澈）</p>"
                "<p>用途：风帆控制指令下发，内置串口助手</p>"
                "<p>注意事项：1.端口需要自己刷新，程序不会自动刷新，若找不到串口可尝试刷新</p>"
                "<p>2.数据帧切分采用qt内置的事件，实测帧间隔最好大于4ms，否则可能出现粘包的问题</p>"
                "<p>3.软件支持自定义背景和主题，主题主要在软件根目录/theme/style.qss文件中修改，程序重启自动加载</p>"
                "<p>4.串口助手本身不会对收到的数据进行算法上的校验，会直接显示最原始的数据</p>"
                "<p>5.有关帧设置：软件提供了自动组帧的功能，需在设置->帧设置中自定义，提供了帧头帧尾长度字段和三种校验方式</p>"
                "<p>    帧设置全局有效，包括指令下发模式，有关校验方式：</p>"
                "<p>    （1）XOR，异或校验，将长度字段和数据字段逐字节异或</p>"
                "<p>    （2）SUM，加和校验，将长度字段和数据字段逐字节加和，取最后一个字节</p>"
                "<p>    （3）CRC8校验，对象：长度字段和数据字段|多项式：0x07|初始值：0x00|输入反射：false|输出反射：false|结果异或：0x00</p>"
        )
    #默认隐藏帧设置界面，当点击帧设置时再显示
    def close_groupbox(self):
        self.ui.groupBox.setVisible(False)

    def open_groupbox(self):
        self.ui.groupBox.setVisible(True)
    #用于确认用户是否改变了一些数据
    def _connect_dirty_tracking(self):
        def mark_dirty():
            self.config_dirty = True

        #串口参数下拉框
        self.ui.set_baud.currentIndexChanged.connect(mark_dirty)
        self.ui.set_data.currentIndexChanged.connect(mark_dirty)
        self.ui.set_stop.currentIndexChanged.connect(mark_dirty)
        self.ui.set_verify.currentIndexChanged.connect(mark_dirty)
        self.ui.comboBox_byte.currentIndexChanged.connect(mark_dirty)
        self.ui.comboBox_verify.currentIndexChanged.connect(mark_dirty)

        #复选框
        self.ui.checkBox_ifuse.toggled.connect(mark_dirty)
        self.ui.checkBox_useheader.toggled.connect(mark_dirty)
        self.ui.checkBox_uselen.toggled.connect(mark_dirty)
        self.ui.checkBox_usetailer.toggled.connect(mark_dirty)
        self.ui.checkBox_useverify.toggled.connect(mark_dirty)

        #收发模式
        self.ui.set_tx.currentIndexChanged.connect(mark_dirty)
        self.ui.set_rx.currentIndexChanged.connect(mark_dirty)

        #命令输入框
        for btn_name, text in self.COMMANDS.items():
            line_edit = getattr(self.ui, text)
            if line_edit is not None:
                line_edit.textChanged.connect(mark_dirty)
    #用户点击关闭时的处理
    def closeEvent(self, event):
        if not self.config_dirty:
            event.accept()
            return

        reply = QMessageBox.question(
            self, "保存配置", "配置已修改，是否保存？",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No |
            QMessageBox.StandardButton.Cancel
        )

        if reply == QMessageBox.StandardButton.Yes:
            self.do_save()
            event.accept()
        elif reply == QMessageBox.StandardButton.No:
            event.accept()
        else:
            event.ignore()
    #CRC8数据校验算法
    @staticmethod
    def _crc8(data: bytes) -> int:
        crc = 0x00
        for b in data:
            crc ^= b
            for _ in range(8):
                if crc & 0x80:
                    crc = ((crc << 1) ^ 0x07) & 0xFF
                else:
                    crc = (crc << 1) & 0xFF
        return crc

    def build_frame(self, data: bytes) -> bytes:
        """
        按配置包装数据帧：
            [帧头] + [LEN] + [数据] + [校验] + [帧尾]
        校验对象：LEN + 数据
        """
        fb = self.collect_config().get("frame_build", {})

        if fb.get("ifuse") != "true":
            return data

        result = b""

        #帧头
        if fb.get("if_header") == "true":
            head_str = fb.get("header", "").replace(" ", "").replace(",", "")
            try:
                result += bytes.fromhex(head_str)
            except ValueError:
                pass

        #LEN字段
        len_bytes = b""
        if fb.get("if_LEN") == "true":
            try:
                n = int(fb.get("length_LEN", "1"))
            except (ValueError, TypeError):
                n = 1
            endian = fb.get("LEN_byte", "little")
            try:
                len_bytes = len(data).to_bytes(n, endian)
            except OverflowError:
                len_bytes = (len(data) & ((1 << (8 * n)) - 1)).to_bytes(n, endian)
            result += len_bytes

        #数据字段
        result += data

        #添加校验，对 LEN + 数据字段
        if fb.get("if_verify") == "true":
            verify_input = len_bytes + data  # ← 关键：校验对象
            fmt = fb.get("format_verify", "XOR")
            if fmt == "xor":
                c = 0
                for b in verify_input:
                    c ^= b
                result += bytes([c & 0xFF])
            elif fmt == "sum":
                result += bytes([sum(verify_input) & 0xFF])
            elif fmt == "crc8":
                result += bytes([self._crc8(verify_input) & 0xFF])

        #帧尾
        if fb.get("if_tailer") == "true":
            tail_str = fb.get("tailer", "").replace(" ", "").replace(",", "")
            try:
                result += bytes.fromhex(tail_str)
            except ValueError:
                pass

        return result

    #保存函数，用于用户手动保存或者关闭窗口触发的保存
    def do_save(self):
        save_config(self.collect_config())
        self.config_dirty = False
    #恢复默认配置
    def on_reset_config(self):
        reply = QMessageBox.question(
            self, "恢复默认配置",
            "确定要恢复默认配置吗？当前配置将被覆盖。",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply != QMessageBox.StandardButton.Yes:
            return

        #将默认设置复制过来
        self.cfg = copy.deepcopy(DEFAULT_CONFIG)
        #应用配置到界面
        self.apply_config(self.cfg)
        #重新加载背景
        self.bg = load_background(self.cfg)
        self.update()
        #默认配置写入json文件
        self.do_save()

        QMessageBox.information(self, "提示", "已恢复默认配置")
    #收集当前设置，即读取控件当前的设置，用于保存
    def collect_config(self) -> dict:
        cfg = {
            "serial": {
                "port": self.ui.set_port.currentData() or "",
                "baud": self.ui.set_baud.currentText(),
                "data": self.ui.set_data.currentText(),
                "stop": self.ui.set_stop.currentText(),
                "parity": self.ui.set_verify.currentText(),
            },
            "mode": {
                "tx": self.ui.set_tx.currentData(),
                "rx": self.ui.set_rx.currentData(),
            },
            "frame_build": {
                "ifuse": "true" if self.ui.checkBox_ifuse.isChecked() else "false",
                "if_header": "true" if self.ui.checkBox_useheader.isChecked() else "false",
                "header": self.ui.text_header.text(),
                "if_tailer": "true" if self.ui.checkBox_usetailer.isChecked() else "false",
                "tailer": self.ui.text_tailer.text(),
                "if_verify": "true" if self.ui.checkBox_useverify.isChecked() else "false",
                "format_verify": self.ui.comboBox_verify.currentData(),
                "if_LEN": "true" if self.ui.checkBox_uselen.isChecked() else "false",
                "length_LEN": str(self.ui.spinbox_numberoflen.value()),
                "LEN_byte": self.ui.comboBox_byte.currentData(),
            },
            "commands": {},
            "background": self.cfg.get("background", {"path": ""}),
        }
        for btn_name, text in self.COMMANDS.items():
            line_edit = getattr(self.ui, text)
            cfg["commands"][btn_name] = line_edit.text()
        return cfg
    #应用配置，将cfg加载
    def apply_config(self, cfg: dict):
        s = cfg.get("serial", {})
        m = cfg.get("mode", {})
        f = cfg.get("frame_build", {})

        if s.get("baud"): self.ui.set_baud.setCurrentText(s["baud"])
        if s.get("data"): self.ui.set_data.setCurrentText(s["data"])
        if s.get("stop"): self.ui.set_stop.setCurrentText(s["stop"])
        if s.get("parity"): self.ui.set_verify.setCurrentText(s["parity"])

        self.refresh()
        if s.get("port"):
            for i in range(self.ui.set_port.count()):
                if self.ui.set_port.itemData(i) == s["port"]:
                    self.ui.set_port.setCurrentIndex(i)
                    break

        if m.get("tx"):
            idx = self.ui.set_tx.findData(m["tx"])
            if idx >= 0: self.ui.set_tx.setCurrentIndex(idx)
        if m.get("rx"):
            idx = self.ui.set_rx.findData(m["rx"])
            if idx >= 0: self.ui.set_rx.setCurrentIndex(idx)
        if f.get("format_verify"):
            idx = self.ui.comboBox_verify.findData(f["format_verify"])
            if idx >= 0: self.ui.comboBox_verify.setCurrentIndex(idx)
        if f.get("LEN_byte"):
            idx = self.ui.comboBox_byte.findData(f["LEN_byte"])
            if idx >= 0: self.ui.comboBox_byte.setCurrentIndex(idx)

        self.ui.text_header.setText(f.get("header", ""))
        self.ui.text_tailer.setText(f.get("tailer", ""))
        try:
            self.ui.spinbox_numberoflen.setValue(int(f.get("length_LEN", "1")))
        except (ValueError, TypeError):
            self.ui.spinbox_numberoflen.setValue(1)
        self.ui.checkBox_ifuse.setChecked(f.get("ifuse", "false") == "true")
        self.ui.checkBox_useheader.setChecked(f.get("if_header", "false") == "true")
        self.ui.checkBox_usetailer.setChecked(f.get("if_tailer", "false") == "true")
        self.ui.checkBox_useverify.setChecked(f.get("if_verify", "false") == "true")
        self.ui.checkBox_uselen.setChecked(f.get("if_LEN", "false") == "true")

        for btn_name, text in cfg.get("commands", {}).items():
            if btn_name in self.COMMANDS:
                widget_name = self.COMMANDS[btn_name]
                getattr(self.ui, widget_name).setText(text)
    #用于导出当前配置到用户设置路径
    def on_export_config(self):
        path, _ = QFileDialog.getSaveFileName(
            self, "导出配置", "config.json", "JSON (*.json)"
        )
        if not path:
            return
        try:
            with open(path, "w", encoding="utf-8") as f:
                json.dump(self.collect_config(), f, ensure_ascii=False, indent=2)
            QMessageBox.information(self, "提示", "导出成功")
        except OSError as e:
            QMessageBox.critical(self, "错误", f"导出失败：{e}")
    #用于导入配置文件
    def on_import_config(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "导入配置", "", "JSON (*.json)"
        )
        if not path:
            return
        try:
            with open(path, "r", encoding="utf-8") as f:
                cfg = json.load(f)
            self.apply_config(cfg)
            self.cfg.update(cfg)
            QMessageBox.information(self, "提示", "导入成功")
        except (OSError, json.JSONDecodeError) as e:
            QMessageBox.critical(self, "错误", f"导入失败：{e}")
    #点击清楚按键，清楚接收框控件内的文本
    def on_clear_clicked(self):
        self.ui.text_log.clear()
        self.display_buffer = ""
        self.rx_buffer = ""
    #用于连接21个按键对应的槽函数
    def btn_connect(self):
        for btn_name,text in self.COMMANDS.items():
            button = getattr(self.ui, btn_name)
            line_edit = getattr(self.ui, text)
            button.clicked.connect(partial(self.send_command,line_edit))
            line_edit.returnPressed.connect(partial(self.send_command, line_edit))
    #选择背景图片
    def on_pick_background(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "选择背景图片", "",
            "Images (*.png *.jpg *.jpeg *.bmp)"
        )
        if not path:
            return

        bg_dir = get_bg_dir()
        bg_dir.mkdir(exist_ok=True)

        src = Path(path)
        dst = bg_dir / src.name
        try:
            shutil.copy2(src, dst)
        except OSError as e:
            QMessageBox.critical(self, "错误", f"复制失败：{e}")
            return

        rel = f"backgrounds/{src.name}"
        self.cfg["background"]["path"] = rel
        save_config(self.cfg)

        self.bg = QPixmap(str(dst))
        self.update()
        QMessageBox.information(self, "提示", "背景已更新")

    #串口数据处理函数
    def on_serial_ready(self):
        data = bytes(self.serial.readAll().data())

        #串口助手显示
        if self.ui.set_rx.currentData() == "hex":
            display = data.hex(" ").upper()
            if display:
                self.ui.text_log.appendPlainText(f"RX: {display}")
        else:
            #接收采用ASCII
            self.display_buffer = data.decode("utf-8", errors="ignore")
            line=self.display_buffer
            # while "\n" in self.display_buffer:
            #     line, self.display_buffer = self.display_buffer.split("\n", 1)
            #     line = line.rstrip("\r")
            if line:
                self.ui.text_log.appendPlainText(f"RX: {line}")

            if len(self.display_buffer) > 8192:
                self.ui.text_log.appendPlainText(f"RX: {self.display_buffer}")
                self.display_buffer = ""

        #通过正则表达式寻帧
        text = self.rx_buffer + data.decode("utf-8", errors="ignore")

        last_end = 0
        for m in self._FRAME_RE.finditer(text):
            angle = float(m.group(1))
            speed = float(m.group(2))
            self.update_pendulum(angle, speed)
            last_end = m.end()

        self.rx_buffer = text[last_end:]

        #缓冲区保护：只保留最后一个 "A:" 之后的内容
        idx = self.rx_buffer.rfind("A:")
        if idx >= 0:
            self.rx_buffer = self.rx_buffer[idx:]
        else:
            self.rx_buffer = ""
        if len(self.rx_buffer) > 4096:
            self.rx_buffer = self.rx_buffer[-4096:]
    #根据角度更新风帆控件，更新显示的角度和角速度
    def update_pendulum(self, angle, speed):
        self.pendulum.set_angle(angle)
        self.ui.label_angle.setText(f"角度: {angle:g}")
        self.ui.label_speed.setText(f"速度: {speed:g}")

#串口设置部分
    #初始化combobox控件的内容
    def init_comboboxes(self):
        baud_rates = [
            ("Baud:1200", QSerialPort.BaudRate.Baud1200),
            ("Baud:2400", QSerialPort.BaudRate.Baud2400),
            ("Baud:4800", QSerialPort.BaudRate.Baud4800),
            ("Baud:9600", QSerialPort.BaudRate.Baud9600),
            ("Baud:19200", QSerialPort.BaudRate.Baud19200),
            ("Baud:38400", QSerialPort.BaudRate.Baud38400),
            ("Baud:57600", QSerialPort.BaudRate.Baud57600),
            ("Baud:115200", QSerialPort.BaudRate.Baud115200),
        ]
        for text, value in baud_rates:
            self.ui.set_baud.addItem(text, value)
        self.ui.set_baud.setCurrentText("Baud:115200")

        data_bits = [
            ("数据位：5", QSerialPort.DataBits.Data5),
            ("数据位：6", QSerialPort.DataBits.Data6),
            ("数据位：7", QSerialPort.DataBits.Data7),
            ("数据位：8", QSerialPort.DataBits.Data8),
        ]
        for text, value in data_bits:
            self.ui.set_data.addItem(text, value)
        self.ui.set_data.setCurrentText("数据位：8")

        stop_bits = [
            ("停止位：1", QSerialPort.StopBits.OneStop),
            ("停止位：1.5", QSerialPort.StopBits.OneAndHalfStop),
            ("停止位：2", QSerialPort.StopBits.TwoStop),
        ]
        for text, value in stop_bits:
            self.ui.set_stop.addItem(text, value)
        self.ui.set_stop.setCurrentText("停止位：1")

        parities = [
            ("校验：None", QSerialPort.Parity.NoParity),
            ("校验：Even", QSerialPort.Parity.EvenParity),
            ("校验：Odd", QSerialPort.Parity.OddParity),
            ("校验：Mark", QSerialPort.Parity.MarkParity),
            ("校验：Space", QSerialPort.Parity.SpaceParity),
        ]
        for text, value in parities:
            self.ui.set_verify.addItem(text, value)
        self.ui.set_verify.setCurrentText("校验：None")

        verify_select = [
            ("XOR校验", "xor"),
            ("SUM校验", "sum"),
            ("CRC8校验", "crc8"),
        ]
        for text, value in verify_select:
            self.ui.comboBox_verify.addItem(text, value)
        self.ui.comboBox_verify.setCurrentText("XOR校验")

        lenbyte_select = [
            ("小端序：低字节在前", "little"),
            ("大端序：高字节在前", "big"),
        ]
        for text, value in lenbyte_select:
            self.ui.comboBox_byte.addItem(text, value)
        self.ui.comboBox_byte.setCurrentText("小端序：低字节在前")


        self.ui.set_tx.addItem("ASCII","ascii")
        self.ui.set_tx.addItem("HEX","hex")
        self.ui.set_rx.addItem("ASCII","ascii")
        self.ui.set_rx.addItem("HEX","hex")
    #刷新串口
    def refresh(self):
        current = self.ui.set_port.currentData()
        self.ui.set_port.clear()

        ports = QSerialPortInfo.availablePorts()
        for p in ports:
            display = f"{p.portName()} - {p.description()}"
            self.ui.set_port.addItem(display, p.portName())

        #恢复刷新前已选则的串口（如果有的话））
        if current:
            for i in range(self.ui.set_port.count()):
                if self.ui.set_port.itemData(i) == current:
                    self.ui.set_port.setCurrentIndex(i)
                    break
    #翻转串口状态
    def toggle_connection(self):
        if self.serial.isOpen():
            self.close_serial()
        else:
            self.open_serial()
    #打开串口的函数
    def open_serial(self):
        port_name = self.ui.set_port.currentData()
        if not port_name:
            QMessageBox.warning(self, "提示", "请先选择串口")
            return

        if self.serial.isOpen():
            self.serial.close()

        self.serial.setPortName(port_name)
        self.serial.setBaudRate(self.ui.set_baud.currentData())
        self.serial.setDataBits(self.ui.set_data.currentData())
        self.serial.setStopBits(self.ui.set_stop.currentData())
        self.serial.setParity(self.ui.set_verify.currentData())

        if self.serial.open(QSerialPort.OpenModeFlag.ReadWrite):
            self.ui.btn_connect.setText("断开")
            #打开串口后禁止设置所有的选项
            self.set_comboboxes_enabled(False)
        else:
            QMessageBox.critical(
                self, "错误",
                f"打开失败：{self.serial.errorString()}"
            )
    #关闭串口的函数
    def close_serial(self):
        if self.serial.isOpen():
            self.serial.close()
        self.ui.btn_connect.setText("连接")
        self.set_comboboxes_enabled(True)
    #用于打开串口时，锁定下拉框的配置
    def set_comboboxes_enabled(self, enabled):
        self.ui.set_port.setEnabled(enabled)
        self.ui.set_baud.setEnabled(enabled)
        self.ui.set_data.setEnabled(enabled)
        self.ui.set_stop.setEnabled(enabled)
        self.ui.set_verify.setEnabled(enabled)
        self.ui.btn_refresh.setEnabled(enabled)
    #用于按键反馈，用户按下按键后反馈状态
    def show_button_feedback(self, button, text, msec=800):
        old_text = button.text()
        button.setText(text)
        button.setEnabled(False)

        timer = QTimer(self)
        timer.setSingleShot(True)
        timer.timeout.connect(lambda: (
            button.setText(old_text),
            button.setEnabled(True)
        ))
        timer.start(msec)
    #用于确认串口的状态，防呆
    def _ensure_serial_open(self):
        if not self.serial.isOpen():
            QMessageBox.warning(self, "提示", "串口未打开")
            return False
        return True
    #用于限制用户在输入框中输入的内容
    def _validate_fields(self, fields):
        for name, text, min_val, max_val in fields:
            if not text:
                QMessageBox.warning(self, "提示", f"未输入 {name}")
                return False
            try:
                value = int(text)
            except ValueError:
                QMessageBox.warning(self, "提示", f"{name} 请输入有效数字")
                return False
            if not (min_val <= value <= max_val):
                QMessageBox.warning(self, "提示", f"{name} 范围 {min_val}~{max_val}")
                return False
        return True
    #指令下发模式发送数据
    def _send_and_toast(self, button, msg):
        written = self.serial.write(msg)
        if written == -1:
            QMessageBox.critical(self, "错误", f"发送失败：{self.serial.errorString()}")
            return
        self.show_button_feedback(button, "发送成功")

    # 命令模式部分
    def click_cmd1(self):
        if not self._ensure_serial_open():
            return

        text = self.ui.input_1_target.text().strip()
        if not self._validate_fields([("Target", text, 45, 135)]):
            return
        trans = f"M1T{text:0>3}".encode("utf-8")
        result = self.build_frame(trans)
        self._send_and_toast(self.ui.btn_1, result)

    def click_cmd2(self):
        if not self._ensure_serial_open():
            return
        trans = "M2AC".encode("utf-8")
        result = self.build_frame(trans)
        self._send_and_toast(self.ui.btn_2, result)

    def click_cmd3(self):
        if not self._ensure_serial_open():
            return

        texta = self.ui.input_3_a.text().strip()
        textb = self.ui.input_3_b.text().strip()
        textn = self.ui.input_3_n.text().strip()

        if not self._validate_fields([
            ("A", texta, 45, 135),
            ("B", textb, 45, 135),
            ("N", textn, 1, 9),
        ]):
            return
        trans = f"M3T{texta:0>3},{textb:0>3},{textn}".encode("utf-8")
        result = self.build_frame(trans)
        self._send_and_toast(self.ui.btn_3, result)

    def click_cmd4(self):
        if not self._ensure_serial_open():
            return

        texta = self.ui.input_4_a.text().strip()
        textb = self.ui.input_4_b.text().strip()

        if not self._validate_fields([
            ("A", texta, 45, 135),
            ("B", textb, 45, 135),
        ]):
            return
        trans = f"M4T{texta:0>3},{textb:0>3}".encode("utf-8")
        result = self.build_frame(trans)
        self._send_and_toast(self.ui.btn_4, result)

    #串口助手部分
    COMMANDS = {
        "btn_tx": "text_tx",
        "tx_btn1": "tx_data1",
        "tx_btn1_2":"tx_data1_2",
        "tx_btn1_3":"tx_data1_3",
        "tx_btn1_4":"tx_data1_4",
        "tx_btn1_5":"tx_data1_5",
        "tx_btn1_6":"tx_data1_6",
        "tx_btn1_7":"tx_data1_7",
        "tx_btn1_8":"tx_data1_8",
        "tx_btn1_9":"tx_data1_9",
        "tx_btn1_10":"tx_data1_10",
        "tx_btn1_11":"tx_data1_11",
        "tx_btn1_12":"tx_data1_12",
        "tx_btn1_13":"tx_data1_13",
        "tx_btn1_14":"tx_data1_14",
        "tx_btn1_15":"tx_data1_15",
        "tx_btn1_16":"tx_data1_16",
        "tx_btn1_17":"tx_data1_17",
        "tx_btn1_18":"tx_data1_18",
        "tx_btn1_19":"tx_data1_19",
        "tx_btn1_20":"tx_data1_20"
    }

    #发送数据
    def send_command(self, msg):
        if not self._ensure_serial_open():
            return

        text = msg.text().strip()
        if not text:
            QMessageBox.warning(self, "提示", "未输入")
            return

        mode = self.ui.set_tx.currentData()

        if mode == "hex":
            hex_str = text.replace(" ", "").replace(",", "")
            try:
                data = bytes.fromhex(hex_str)
            except ValueError:
                QMessageBox.warning(self, "提示",
                                    "HEX 模式下请输入十六进制，如 41 42 43")
                return
            frame = self.build_frame(data)
            display = data.hex(" ").upper()

        else:  # ascii
            payload = text.encode("utf-8")
            frame = self.build_frame(payload)
            #ASCII模式下，日志显示完整帧的 hex，便于对照协议
            display = frame.hex(" ").upper()

        written = self.serial.write(frame)
        if written == -1:
            QMessageBox.critical(
                self, "错误",
                f"发送失败：{self.serial.errorString()}"
            )
            return

        #让用户看到组帧之后的结果
        if mode == "ascii":
            self.ui.text_log.appendPlainText(f"TX: {text}\n    ({display})")
        else:
            self.ui.text_log.appendPlainText(f"TX: {display}")
    # def send_command(self, msg):
    #     if not self._ensure_serial_open():
    #         return
    #
    #     text = msg.text().strip()
    #     if not text:
    #         QMessageBox.warning(self, "提示", "未输入")
    #         return
    #
    #     if self.ui.set_tx.currentData() == "hex":
    #         hex_str = text.replace(" ", "").replace(",", "")
    #         try:
    #             data = bytes.fromhex(hex_str)
    #         except ValueError:
    #             QMessageBox.warning(self, "提示", "HEX 模式下请输入十六进制，如 41 42 43")
    #             return
    #     else:  # ascii
    #         data = text.encode("utf-8")
    #
    #     written = self.serial.write(data)
    #     if written == -1:
    #         QMessageBox.critical(self, "错误", f"发送失败：{self.serial.errorString()}")
    #         return
    #
    #     if self.ui.set_tx.currentData() == "hex":
    #         display = data.hex(" ").upper()  # "41 42 43"
    #     else:
    #         display = text
    #
    #     self.ui.text_log.appendPlainText(f"TX: {display}")

    #画窗口背景图
    def paintEvent(self, event):
        painter = QPainter(self)
        scaled = self.bg.scaled(
            self.size(),
            Qt.AspectRatioMode.KeepAspectRatioByExpanding,
            Qt.TransformationMode.SmoothTransformation
        )
        x = (self.width() - scaled.width()) // 2
        y = (self.height() - scaled.height()) // 2
        painter.drawPixmap(x, y, scaled)

#风帆控件类
class PendulumWidget(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.angle = 0.0#初始角度
        self.setMinimumSize(100, 100)

    def set_angle(self, angle):
        self.angle = angle
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        w = self.width()
        h = self.height()
        if w <= 0 or h <= 0:
            return

        pivot_x = w / 2.0
        pivot_y = 20.0

        pen = QPen(QColor(60, 60, 60))
        pen.setWidth(2)
        painter.setPen(pen)
        painter.drawLine(QPointF(0, pivot_y), QPointF(w, pivot_y))

        #风帆长度：适应窗口
        margin = 15
        arm_len = min(w * 0.4, h - pivot_y - margin)

        rad = math.radians(self.angle)
        end_x = pivot_x - arm_len * math.cos(rad)
        end_y = pivot_y + arm_len * math.sin(rad)

        pen = QPen(QColor(30, 100, 200))
        pen.setWidth(3)
        painter.setPen(pen)
        painter.drawLine(QPointF(pivot_x, pivot_y), QPointF(end_x, end_y))

        painter.setBrush(QColor(60, 60, 60))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawEllipse(QPointF(pivot_x, pivot_y), 4, 4)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    qt_modern_style.apply(app)
    app.setStyleSheet(load_qss())

    window = MainWindow()
    window.show()
    sys.exit(app.exec())