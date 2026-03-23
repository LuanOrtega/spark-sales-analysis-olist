import kagglehub
import shutil
import os

path = kagglehub.dataset_download("olistbr/brazilian-ecommerce")

print("Download em:", path)

dest = "data"

os.makedirs(dest, exist_ok=True)

for file in os.listdir(path):
    shutil.copy(os.path.join(path, file), dest)

print("Arquivos movidos para /data")