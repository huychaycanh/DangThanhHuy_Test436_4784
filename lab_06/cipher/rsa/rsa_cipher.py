import os
import sys
import rsa
import requests

from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox

# =========================
# cấu hình import ui
# =========================
BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../")
)

sys.path.append(BASE_DIR)

from ui.rsa import Ui_MainWindow

# =========================
# tạo thư mục keys nếu chưa có
# =========================
KEY_DIR = os.path.join(BASE_DIR, "cipher", "rsa", "keys")

if not os.path.exists(KEY_DIR):
    os.makedirs(KEY_DIR)


class RSACipher:
    def __init__(self):
        pass

    def generate_keys(self):
        (public_key, private_key) = rsa.newkeys(1024)

        with open(os.path.join(KEY_DIR, "publicKey.pem"), "wb") as p:
            p.write(public_key.save_pkcs1("PEM"))

        with open(os.path.join(KEY_DIR, "privateKey.pem"), "wb") as p:
            p.write(private_key.save_pkcs1("PEM"))

    def load_keys(self):
        with open(os.path.join(KEY_DIR, "publicKey.pem"), "rb") as p:
            public_key = rsa.PublicKey.load_pkcs1(p.read())

        with open(os.path.join(KEY_DIR, "privateKey.pem"), "rb") as p:
            private_key = rsa.PrivateKey.load_pkcs1(p.read())

        return private_key, public_key
    
    def encrypt(self, message, key):
        return rsa.encrypt(
            message.encode("utf-8"),
            key
        )

    def decrypt(self, ciphertext, key):
        try:
            return rsa.decrypt(
                ciphertext,
                key
            ).decode("utf-8")
        except:
            return False

    def sign(self, message, key):
        return rsa.sign(
            message.encode("utf-8"),
            key,
            "SHA-1"
        )

    def verify(
        self,
        message,
        signature,
        key
    ):
        try:
            return (
                rsa.verify(
                    message.encode("utf-8"),
                    signature,
                    key
                )
                == "SHA-1"
            )
        except:
            return False


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # ===== connect button theo tên trong ui/rsa.py =====
        self.ui.pushButton_6.clicked.connect(
            self.call_api_gen_keys
        )  # Generate key

        self.ui.pushButton_2.clicked.connect(
            self.call_api_encrypt
        )  # Encrypt

        self.ui.pushButton_3.clicked.connect(
            self.call_api_decrypt
        )  # Decrypt

        self.ui.pushButton_5.clicked.connect(
            self.call_api_sign
        )  # Sign

        self.ui.pushButton_4.clicked.connect(
            self.call_api_verify
        )  # Verify

    # =========================
    # Generate Keys
    # =========================
    def call_api_gen_keys(self):
        url = "http://127.0.0.1:5000/api/rsa/generate_keys"

        try:
            response = requests.get(url)

            if response.status_code == 200:
                data = response.json()

                QMessageBox.information(
                    self,
                    "RSA",
                    data["message"]
                )
            else:
                print("Error while calling API")

        except requests.exceptions.RequestException as e:
            print("Error:", e)

    # =========================
    # Encrypt
    # =========================
    def call_api_encrypt(self):
        url = "http://127.0.0.1:5000/api/rsa/encrypt"

        payload = {
            "message": self.ui.textEdit.toPlainText(),
            "key_type": "public"
        }

        try:
            response = requests.post(
                url,
                json=payload
            )

            if response.status_code == 200:
                data = response.json()

                self.ui.textEdit_2.setText(
                    data["encrypted_message"]
                )

                QMessageBox.information(
                    self,
                    "RSA",
                    "Encrypted Successfully"
                )

            else:
                print("Error while calling API")

        except requests.exceptions.RequestException as e:
            print("Error:", e)

    # =========================
    # Decrypt
    # =========================
    def call_api_decrypt(self):
        url = "http://127.0.0.1:5000/api/rsa/decrypt"

        payload = {
            "ciphertext": self.ui.textEdit_2.toPlainText(),
            "key_type": "private"
        }

        try:
            response = requests.post(
                url,
                json=payload
            )

            if response.status_code == 200:
                data = response.json()

                self.ui.textEdit.setText(
                    data["decrypted_message"]
                )

                QMessageBox.information(
                    self,
                    "RSA",
                    "Decrypted Successfully"
                )

            else:
                print("Error while calling API")

        except requests.exceptions.RequestException as e:
            print("Error:", e)

    # =========================
    # Sign
    # =========================
    def call_api_sign(self):
        url = "http://127.0.0.1:5000/api/rsa/sign"

        payload = {
            "message": self.ui.textEdit_3.toPlainText()
        }

        try:
            response = requests.post(
                url,
                json=payload
            )

            if response.status_code == 200:
                data = response.json()

                self.ui.textEdit_4.setText(
                    data["signature"]
                )

                QMessageBox.information(
                    self,
                    "RSA",
                    "Signed Successfully"
                )

            else:
                print("Error while calling API")

        except requests.exceptions.RequestException as e:
            print("Error:", e)

    # =========================
    # Verify
    # =========================
    def call_api_verify(self):
        url = "http://127.0.0.1:5000/api/rsa/verify"

        payload = {
            "message": self.ui.textEdit_3.toPlainText(),
            "signature": self.ui.textEdit_4.toPlainText()
        }

        try:
            response = requests.post(
                url,
                json=payload
            )

            if response.status_code == 200:
                data = response.json()

                if data["is_verified"]:
                    QMessageBox.information(
                        self,
                        "RSA",
                        "Verified Successfully"
                    )
                else:
                    QMessageBox.warning(
                        self,
                        "RSA",
                        "Verified Fail"
                    )

            else:
                print("Error while calling API")

        except requests.exceptions.RequestException as e:
            print("Error:", e)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = MyApp()
    window.show()

    sys.exit(app.exec_())