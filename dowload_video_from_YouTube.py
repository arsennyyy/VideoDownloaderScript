import yt_dlp
import os

def download_video(url):
    # Основные настройки
ydl_opts = {
        # Изменяем формат аудио на m4a (aac) - его понимает любой плеер Windows
        'format': 'bestvideo[height<=1080][ext=mp4]+bestaudio[ext=m4a]/best[height<=1080][ext=mp4]',
        
        # Сборка в mp4
        'merge_output_format': 'mp4',
        
        'outtmpl': '%(title)s.%(ext)s',
        'noplaylist': True,
        'continuedl': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"--- Начинаю анализ видео ---")
            # Сначала получаем информацию о видео (необязательно, но полезно для лога)
            info = ydl.extract_info(url, download=False)
            print(f"Название: {info.get('title')}")
            print(f"Качество: до 1080p")
            
            print(f"\n--- Загрузка началась ---")
            ydl.download([url])
            
            print(f"\n--- Готово! ---")
            print(f"Файл сохранен в: {os.getcwd()}")
            
    except Exception as e:
        print(f"\nПроизошла ошибка: {e}")л

if __name__ == "__main__":
    print("=== YouTube Downloader (1080p / MP4) ===")
    link = input("Введите ссылку на видео: ").strip()
    
    if link:
        download_video(link)
    else:
        print("Ссылка не введена!")
