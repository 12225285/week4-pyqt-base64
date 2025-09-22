import sys
from pathlib import Path
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QTextEdit, QLabel, QFileDialog, QMessageBox
)
from base64_tool import file_to_base64, base64_to_file


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Base64 转换工具 (PyQt6)")
        self.resize(800, 600)

        self.info = QLabel("选择文件→Base64 或 粘贴Base64→导出文件")
        self.text = QTextEdit()
        self.text.setPlaceholderText("这里显示或粘贴 Base64 文本...")

        # 按钮区
        self.btn_encode = QPushButton("① 选择文件并转为 Base64")
        self.btn_save_b64 = QPushButton("② 保存 Base64 为 .txt")
        self.btn_decode = QPushButton("③ 从 Base64 生成文件")

        self.btn_encode.clicked.connect(self.handle_encode)
        self.btn_save_b64.clicked.connect(self.handle_save_b64)
        self.btn_decode.clicked.connect(self.handle_decode)

        # 布局
        btn_row = QHBoxLayout()
        btn_row.addWidget(self.btn_encode)
        btn_row.addWidget(self.btn_save_b64)
        btn_row.addWidget(self.btn_decode)

        layout = QVBoxLayout()
        layout.addWidget(self.info)
        layout.addLayout(btn_row)
        layout.addWidget(self.text)
        self.setLayout(layout)

    # --- 槽函数 ---
    def handle_encode(self):
        path, _ = QFileDialog.getOpenFileName(self, "选择文件")
        if not path:
            return
        try:
            b64 = file_to_base64(path)
            self.text.setPlainText(b64)
            QMessageBox.information(self, "成功", "已生成 Base64，显示在文本框中。")
        except Exception as e:
            QMessageBox.critical(self, "错误", f"转码失败：\n{e}")

    def handle_save_b64(self):
        b64 = self.text.toPlainText().strip()
        if not b64:
            QMessageBox.warning(self, "提示", "没有 Base64 内容可保存。")
            return
        out, _ = QFileDialog.getSaveFileName(self, "保存 Base64 文本", filter="Text (*.txt);;All (*.*)")
        if not out:
            return
        try:
            Path(out).write_text(b64, encoding="utf-8")
            QMessageBox.information(self, "成功", f"已保存：{out}")
        except Exception as e:
            QMessageBox.critical(self, "错误", f"保存失败：\n{e}")

    def handle_decode(self):
        choice = QMessageBox.question(self, "来源选择", "使用文本框的 Base64 吗？\n选择“否”可从文件读取。")
        if choice.name == "Yes":
            b64 = self.text.toPlainText().strip()
        else:
            path, _ = QFileDialog.getOpenFileName(self, "选择 Base64 文本文件", filter="Text (*.txt);;All (*.*)")
            if not path:
                return
            b64 = Path(path).read_text(encoding="utf-8").strip()

        if not b64:
            QMessageBox.warning(self, "提示", "未获取到 Base64 内容。")
            return

        out, _ = QFileDialog.getSaveFileName(self, "导出文件")
        if not out:
            return
        try:
            base64_to_file(b64, out)
            QMessageBox.information(self, "成功", f"已生成文件：{out}")
        except Exception as e:
            QMessageBox.critical(self, "错误", f"解码失败：\n{e}")


def main():
    app = QApplication(sys.argv)
    w = MainWindow()
    w.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()