import cv2
from ultralytics import YOLO

def run_detection():
    # 1. Загружаем ВАШУ обученную модель
    model = YOLO('models/best.pt')

    # 2. Указываем источник данных
    # source = 'video.mp4'
    source = 0

    # Проверяем расширение файла, чтобы понять, фото это или видео
    is_image = str(source).lower().endswith(('.png', '.jpg', '.jpeg', '.webp', '.bmp'))

    if is_image:
        # --- ЛОГИКА ДЛЯ ОДНОГО ФОТО ---
        frame = cv2.imread(source)
        if frame is None:
            print(f"Ошибка: Не удалось прочитать изображение {source}")
            return

        # Делаем предсказание
        results = model(frame)
        
        # Встроенный метод plot() сам рисует прямоугольники, вероятности и названия классов
        annotated_frame = results[0].plot()
        
        cv2.imshow("YOLO Custom Detection", annotated_frame)
        print("Нажмите любую клавишу в окне изображения для выхода...")
        cv2.waitKey(0) # Скрипт ждет, пока вы не нажмете любую клавишу
        cv2.destroyAllWindows()

    else:
        # --- ЛОГИКА ДЛЯ ВИДЕО ИЛИ ВЕБ-КАМЕРЫ ---
        cap = cv2.VideoCapture(source)
        
        if not cap.isOpened():
            print(f"Ошибка: Не удалось открыть видео источник {source}")
            return

        print("Запуск обработки видео. Для выхода нажмите 'q'.")
        
        while cap.isOpened():
            success, frame = cap.read()
            if not success:
                print("Видео закончилось или прервалось.")
                break
            
            # Делаем предсказание. 
            # stream=True используем для видео, это оптимизирует использование памяти
            results = model(frame, stream=True)
            
            # Так как stream=True возвращает генератор, проходимся по нему циклом
            for r in results:
                annotated_frame = r.plot()
                
                # Показываем кадр с нарисованными боксами
                cv2.imshow("YOLO Custom Detection", annotated_frame)
            
            # Остановка по нажатию клавиши 'q' или 'Esc' (код 27)
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q') or key == 27:
                break
                
        cap.release()
        cv2.destroyAllWindows()

if __name__ == '__main__':
    run_detection()
