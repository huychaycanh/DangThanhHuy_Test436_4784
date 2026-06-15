import os
import sys
import requests

from PyQt5.QtWidgets import (
    QApplication,
    QMainWindow,
    QMessageBox
)

# =========================
# cấu hình import ui
# =========================
BASE_DIR = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../"
    )
)

sys.path.append(BASE_DIR)

from ui.playfair import Ui_MainWindow


# =========================
# PLAYFAIR CIPHER
# =========================
class PlayFairCipher:
    def __init__(self):
        pass


# =========================
# GUI
# =========================
class MyApp(QMainWindow):

    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # ===== connect button theo tên trong ui/playfair.py =====

        self.ui.pushButton.clicked.connect(
            self.call_api_encrypt
        )  # ENCRYPT

        self.ui.pushButton_2.clicked.connect(
            self.call_api_decrypt
        )  # DECRYPT

        self.ui.pushButton_3.clicked.connect(
            self.call_api_get_matrix
        )  # GET MATRIX

    # =========================
    # GET MATRIX
    # =========================
    def call_api_get_matrix(self):

        url = (
            "http://127.0.0.1:5000"
            "/api/playfair/creatematrix"
        )

        payload = {
            "key":
            self.ui.textEdit_2.toPlainText()
        }

        try:

            response = requests.post(
                url,
                json=payload
            )

            if response.status_code == 200:

                data = response.json()

                matrix = data[
                    "playfair_matrix"
                ]

                matrix_text = ""

                for row in matrix:

                    matrix_text += (
                        " ".join(row)
                        + "\n"
                    )

                self.ui.textEdit_3.setText(
                    matrix_text
                )

                QMessageBox.information(
                    self,
                    "PlayFair",
                    "Create Matrix Successfully"
                )

            else:

                QMessageBox.warning(
                    self,
                    "PlayFair",
                    "Create Matrix Failed"
                )

        except requests.exceptions.RequestException as e:

            QMessageBox.critical(
                self,
                "Error",
                str(e)
            )

    # =========================
    # ENCRYPT
    # =========================
    def call_api_encrypt(self):

        url = (
            "http://127.0.0.1:5000"
            "/api/playfair/encrypt"
        )

        payload = {
            "plain_text":
            self.ui.textEdit.toPlainText(),

            "key":
            self.ui.textEdit_2.toPlainText()
        }

        try:

            response = requests.post(
                url,
                json=payload
            )

            if response.status_code == 200:

                data = response.json()

                self.ui.textEdit_3.setText(
                    data["encrypted_text"]
                )

                QMessageBox.information(
                    self,
                    "PlayFair",
                    "Encrypt Successfully"
                )

            else:

                QMessageBox.warning(
                    self,
                    "PlayFair",
                    "Encrypt Failed"
                )

        except requests.exceptions.RequestException as e:

            QMessageBox.critical(
                self,
                "Error",
                str(e)
            )

    # =========================
    # DECRYPT
    # =========================
    def call_api_decrypt(self):

        url = (
            "http://127.0.0.1:5000"
            "/api/playfair/decrypt"
        )

        payload = {
            "cipher_text":
            self.ui.textEdit.toPlainText(),

            "key":
            self.ui.textEdit_2.toPlainText()
        }

        try:

            response = requests.post(
                url,
                json=payload
            )

            if response.status_code == 200:

                data = response.json()

                self.ui.textEdit_3.setText(
                    data["decrypted_text"]
                )

                QMessageBox.information(
                    self,
                    "PlayFair",
                    "Decrypt Successfully"
                )

            else:

                QMessageBox.warning(
                    self,
                    "PlayFair",
                    "Decrypt Failed"
                )

        except requests.exceptions.RequestException as e:

            QMessageBox.critical(
                self,
                "Error",
                str(e)
            )


if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = MyApp()
    window.show()

    sys.exit(app.exec_())