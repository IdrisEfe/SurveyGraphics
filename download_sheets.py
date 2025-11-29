import io
import os
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload
from googleapiclient.errors import HttpError

# --- Yapilandirma ---
# Kullanicinin verdigi ID: 1zYsLBeARbDNSIuGpJfE6vpRlf_y8LltvxdL8CY9odK0
FILE_ID = "1zYsLBeARbDNSIuGpJfE6vpRlf_y8LltvxdL8CY9odK0"

# Google Sheets oldugu icin, indirme formatini belirtmeliyiz.
# CSV, Excel (application/vnd.openxmlformats-officedocument.spreadsheetml.sheet)
# veya PDF (application/pdf) kullanabilirsiniz.
MIME_TYPE = "text/csv" 
DESTINATION_PATH = "database.csv" # Uzantisiyi CSV olarak degistiriyoruz.

SERVICE_ACCOUNT_FILE = "service_account.json"
SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]


def download_google_sheet_as_csv(file_id, mime_type, destination_path, service_account_file):
    """
    Google E-Tablosunu belirtilen formatta (MIME_TYPE) indirir.
    """
    try:
        # 1. Kimlik Bilgilerini ve Hizmeti Olustur
        creds = service_account.Credentials.from_service_account_file(
            service_account_file,
            scopes=SCOPES,
        )
        service = build("drive", "v3", credentials=creds)
        print(f"-> Google Drive hizmeti baslatildi. Hedef ID: {file_id}")
        
        # 2. Dosyayi Disa Aktar (Export) Istegi Olustur
        # E-Tablolar icin .get_media yerine .export_media kullanilir.
        request = service.files().export_media(fileId=file_id, mimeType=mime_type)

        # 3. Indirme Islemini Gerceklestir
        with open(destination_path, "wb") as f:
            downloader = MediaIoBaseDownload(f, request)
            done = False
            
            print(f"-> Dosya indirme islemi basliyor (Format: {mime_type})...")

            while not done:
                status, done = downloader.next_chunk()
                # Indirme durumunu yuzde olarak yazdir.
                if status:
                    print(f"-> Indirme Ilerlemesi: {int(status.progress() * 100)}%")

        print(f"\nDosya basariyla indirildi ve '{destination_path}' olarak kaydedildi.")

    except HttpError as error:
        # Hata 403 (Erisim Reddedildi) veya Hata 404 (Dosya Bulunamadi)
        print(f"\nAPI Hatasi Olustu: {error}")
        print("Lutfen sunlari kontrol edin:")
        print("1. Hizmet hesabi e-postasinin Drive dosyanizla PAYLASILDIGINDAN emin olun.")
        print("2. FILE_ID'nin dogru oldugundan emin olun.")
    except FileNotFoundError:
        print(f"\nHata: Hizmet hesabi dosyasi '{service_account_file}' bulunamadi.")
    except Exception as e:
        print(f"\nBeklenmeyen bir hata olustu: {e}")


# Programin ana giris noktasi
if __name__ == "__main__":
    download_google_sheet_as_csv(
        FILE_ID, 
        MIME_TYPE, 
        DESTINATION_PATH, 
        SERVICE_ACCOUNT_FILE
    )