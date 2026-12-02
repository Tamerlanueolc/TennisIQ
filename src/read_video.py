"""
Читает видео, печатает его свойства и сохраняет 5 кадров
с интервалом в одну секунду.

Запуск из корня проекта:
    python src/read_video.py data/videos/tennis_match.mp4 40

где 40 — начальная секунда.
"""

import sys
from pathlib import Path

import cv2


def main(video_path: str, second: float) -> None:

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        sys.exit(f"Не удалось открыть видео: {video_path}")

    fps = cap.get(cv2.CAP_PROP_FPS)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    if fps <= 0:
        cap.release()
        sys.exit("Не удалось определить FPS видео.")

    print(
        f"Размер: {width}x{height}, "
        f"fps: {fps:.2f}, "
        f"кадров: {total}, "
        f"длительность: {total / fps:.1f} с"
    )

    if second < 0:
        cap.release()
        sys.exit("Секунда не может быть отрицательной.")

    # Создаём папку для результатов
    output_dir = Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)

    # Сохраняем 5 кадров с интервалом 1 секунда
    for i in range(5):

        current_sec = second + i

        # Переводим секунды в номер кадра
        frame_index = int(round(current_sec * fps))

        if frame_index >= total:
            print(f"Видео закончилось на {current_sec} секунде.")
            break

        # Переходим к нужному кадру
        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_index)

        # Читаем кадр
        ok, frame = cap.read()

        if not ok:
            print(f"Не удалось прочитать кадр на {current_sec} секунде.")
            break

        # Сохраняем изображение
        out = output_dir / f"frame_{current_sec:g}s.jpg"

        if not cv2.imwrite(str(out), frame):
            print(f"Не удалось сохранить: {out}")
            break

        print(f"Форма кадра: {frame.shape}")
        print(f"Сохранено: {out}")

    cap.release()


if __name__ == "__main__":

    if len(sys.argv) != 3:
        sys.exit(
            "Использование: "
            "python src/read_video.py <видео> <секунда>"
        )

    main(sys.argv[1], float(sys.argv[2]))