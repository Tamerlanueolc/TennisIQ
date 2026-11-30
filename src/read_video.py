"""Читает видео, печатает его свойства и сохраняет один кадр.

Запуск из корня проекта:
    python src/read_video.py data/videos/7_UTR_vs_8_UTR.mp4 40
где 40 — секунда, с которой нужно сохранить кадр.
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
    print(f"Размер: {width}x{height}, fps: {fps:.2f}, кадров: {total}, "
          f"длительность: {total / fps:.1f} с")

    frame_index = int(second * fps)
    if frame_index >= total:
        sys.exit(f"В видео нет секунды {second}: оно короче.")

    cap.set(cv2.CAP_PROP_POS_FRAMES, frame_index)
    ok, frame = cap.read()  # ok: удалось ли прочитать; frame: массив NumPy
    cap.release()
    if not ok:
        sys.exit("Не удалось прочитать кадр.")

    out = Path("output") / f"frame_{frame_index}.jpg"
    out.parent.mkdir(exist_ok=True)
    cv2.imwrite(str(out), frame)
    print(f"Форма кадра (высота, ширина, каналы): {frame.shape}")
    print(f"Сохранено: {out}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Использование: python src/read_video.py <видео> <секунда>")
    main(sys.argv[1], float(sys.argv[2]))
