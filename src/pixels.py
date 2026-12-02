"""Первое знакомство с пикселями: читаем кадр, смотрим цвет точки,
считаем среднюю яркость и рисуем отметку.

Запуск из корня проекта:
    python src/pixels.py output/frame_40s.jpg
"""
import sys
from pathlib import Path

import cv2

POINT_X, POINT_Y = 640, 360  # центр кадра 1280x720


def main(image_path: str) -> None:
    frame = cv2.imread(image_path)  # массив (высота, ширина, 3) в порядке B, G, R
    if frame is None:
        sys.exit(f"Не удалось прочитать картинку: {image_path}")

    height, width = frame.shape[:2]
    if not (0 <= POINT_X < width and 0 <= POINT_Y < height):
        sys.exit("Точка вне кадра.")

    # Индексы: сначала строка (y), потом столбец (x)
    b, g, r = frame[POINT_Y, POINT_X]
    print(f"Пиксель (x={POINT_X}, y={POINT_Y}): B={b}, G={g}, R={r}")
    print(f"Средняя яркость кадра (0-255): {frame.mean():.1f}")

    marked = frame.copy()  # копия, чтобы не портить исходный массив
    # Цвет в OpenCV тоже B, G, R, поэтому красный это (0, 0, 255)
    cv2.circle(marked, (POINT_X, POINT_Y), 12, (0, 0, 255), thickness=3)

    out = Path("output") / f"marked_{Path(image_path).stem}.jpg"
    out.parent.mkdir(exist_ok=True)
    cv2.imwrite(str(out), marked)
    print(f"Сохранено: {out}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Использование: python src/pixels.py <картинка>")
    main(sys.argv[1])
