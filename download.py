import os

from roboflow import Roboflow
from dotenv import load_dotenv

load_dotenv()

# 1. Инициализация (замените на свой ключ)
rf = Roboflow(api_key=os.getenv("ROBOFLOW_API_KEY"))

# 2. Указание рабочего пространства и проекта
project = rf.workspace("roboflow-58fyf").project("rock-paper-scissors-sxsw")

# 3. Выбор версии датасета
version = project.version(1)

# 4. Скачивание датасета в нужном формате
dataset = version.download("yolov8")

print(f"Dataset downloaded to directory: {dataset.location}")
