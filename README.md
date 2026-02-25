# YOLOv8 Custom Object Detection (Rock–Paper–Scissors)

Проект для обучения и запуска собственной модели детекции объектов на базе **YOLOv8** с использованием датасета из Roboflow.

## 📦 Стек

- Python 3.10+
- Ultralytics YOLOv8
- OpenCV
- Roboflow
- python-dotenv

---

## 📁 Структура проекта

```
.
├── download.py        # Скачивание датасета из Roboflow
├── train.py           # Обучение модели YOLOv8
├── test.py            # Запуск инференса (изображение / видео / веб-камера)
├── models/
│   └── best.pt        # Обученные веса (копируются после тренировки)
├── .env               # Файл с API-ключом Roboflow
```

---

## 🚀 Установка зависимостей

Создайте виртуальное окружение и установите зависимости:

```bash
python -m venv venv
source venv/bin/activate  # Linux / macOS
# или
venv\Scripts\activate     # Windows

pip install ultralytics opencv-python roboflow python-dotenv
```

Проверьте установку YOLO:

```bash
yolo version
```

---

## 🔑 Настройка Roboflow

Создайте файл `.env` в корне проекта:

```
ROBOFLOW_API_KEY=ваш_ключ_roboflow
```

Проверьте в `download.py`, что указаны:
- workspace
- project
- версия датасета

---

## 📥 Скачивание датасета

```bash
python download.py
```

После выполнения появится сообщение:

```
Dataset downloaded to directory: rock-paper-scissors-1
```

Файл конфигурации датасета:

```
rock-paper-scissors-1/data.yaml
```

---

## 🏋️ Обучение модели

```bash
python train.py
```

Параметры обучения:

- `epochs=1000` — максимальное число эпох
- `imgsz=640` — размер входного изображения
- `batch=-1` — автоматический подбор batch size
- `device=0` — использование GPU (или `cpu`)
- `patience=25` — ранняя остановка

Результаты сохраняются в:

```
runs/detect/human-detect/
```

Лучшие веса:

```
runs/detect/human-detect/weights/best.pt
```

Скопируйте их в:

```
models/best.pt
```

---

## 🎯 Запуск детекции

Файл: `test.py`

### ▶️ Веб-камера

```python
source = 0
```

Запуск:

```bash
python test.py
```

Выход — клавиша `q` или `Esc`.

---

### 🖼 Изображение

```python
source = 'image.jpg'
```

---

### 🎥 Видео

```python
source = 'video.mp4'
```

---

## 🧠 Как это работает

Загрузка модели:

```python
model = YOLO('models/best.pt')
```

Предсказание:

```python
results = model(frame)
```

Отрисовка результатов:

```python
annotated_frame = results[0].plot()
```

---

## ⚙️ Рекомендации по обучению

- Если мало видеопамяти — уменьшите `batch`
- Если наблюдается переобучение — уменьшите `epochs`
- Для более высокой точности используйте:
  - `yolov8s.pt`
  - `yolov8m.pt`

Пример:

```python
model = YOLO('yolov8s.pt')
```

---

## 📈 Метрики

После обучения доступны:

- mAP50
- mAP50-95
- precision
- recall
- loss-графики

Все графики сохраняются в папке:

```
runs/detect/...
```

---

## 🧪 Требования к GPU

Рекомендуется:

- NVIDIA GPU
- CUDA 11+
- 4GB+ VRAM (для yolov8n)

Проверка:

```bash
nvidia-smi
```

---

## 🛠 Возможные проблемы

### 1. CUDA не используется

Проверьте параметр:

```python
device=0
```

И корректность установки CUDA.

### 2. Ошибка чтения изображения

Проверьте путь к файлу.

### 3. Веб-камера не открывается

Попробуйте изменить индекс:

```python
source = 1
```

---

## 📚 Полезные команды YOLO CLI

Обучение:

```bash
yolo detect train data=rock-paper-scissors-1/data.yaml model=yolov8n.pt epochs=100 imgsz=640
```

Инференс:

```bash
yolo detect predict model=best.pt source=0
```

---

## 📌 Итог

Проект реализует полный pipeline:

1. Загрузка датасета  
2. Обучение YOLOv8  
3. Запуск инференса в реальном времени  

Может использоваться как шаблон для любой задачи детекции объектов.