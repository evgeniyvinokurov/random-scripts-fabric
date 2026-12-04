import os
import hashlib
from textwrap import wrap
import shutil
import sys
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

class RandomIO:	
    @staticmethod
    def getmd5(path) :
        try:
            with open(path, "rb") as f:
                bytes = f.read()
                return hashlib.md5(bytes).hexdigest()
        except: 
            pass
    
    @staticmethod
    def get_custom_length_file_hash(filepath: str, hex_length: int = 1024) -> str:
        """Вычисляет хэш файла заданной длины в шестнадцатеричных символах.

        (1 байт = 2 hex-символа).
        """
        # Вычисляем нужное количество байт (с округлением вверх для нечетной длины)
        byte_length = (hex_length + 1) // 2

        with open(filepath, "rb") as f:
            digest = hashlib.file_digest(f, "shake_256")

        # Обрезаем до точного количества символов, если hex_length нечетное
        return digest.hexdigest(byte_length)[:hex_length]
    
    @staticmethod
    def get_file_hash(filepath, algorithm="sha512"):
        # Можно выбрать 'sha256' (64 символа) или 'sha512' (128 символов)
        hash_func = hashlib.new(algorithm)

        with open(filepath, "rb") as f:
            # Читаем файл кусками по 64 КБ
            for chunk in iter(lambda: f.read(65536), b""):
                hash_func.update(chunk)

        return hash_func.hexdigest()

    @staticmethod
    def files(path, exts) :
        result = []
        for file in os.listdir(path):
            newpath = path + "/" + file
            try:
                if not os.path.isfile(newpath):	
                    result.extend(RandomIO.files(newpath, exts))
            except:
                pass
            for ext in exts:
                try:
                    if os.path.isfile(newpath) and newpath.endswith(ext):
                        result.append(newpath)
                except:
                    pass
        return result

    @staticmethod
    def search_by_name(path, name) :
        result = []
        for file in os.listdir(path):
            newpath = path + "/" + file
            try:
                if not os.path.isfile(newpath):	
                    result.extend(RandomIO.search_by_name(newpath, name))
            except:
                pass
            
            try:
                if os.path.isfile(newpath) and name in newpath:
                    result.append(newpath)
            except:
                pass
        return result

    @staticmethod
    def dirs(path):
        result = []
        for file in os.listdir(path):
            newpath = path + "/" + file
            try:
                if not os.path.isfile(newpath):	
                    result.append(newpath)
                    result.extend(RandomIO.dirs(newpath))
            except:
                pass
        return result

    @staticmethod
    def getTextBytesFromTextDir(folder):
        string_from_files = ""	
        filestxt = RandomIO.files(folder, [".txt", ".TXT", '.html'])
        
        for file in filestxt:
            try:
                with open(file, 'r', encoding="utf-8") as f:
                    string_from_files += f.read()
            except:
                pass
        return string_from_files   

    @staticmethod	      
    def getBytesFromImage(pathToImage):	
        sums = RandomIO.getmd5(pathToImage)
        wrapped = wrap(sums, 4)	
        string_bytes = " ".join(wrapped)			
        return string_bytes
    
    @staticmethod
    def getBytesFromImages(folder):	
        images = RandomIO.files(folder, [".jpg", ".png"])
        string_bytes = ""
        
        for i in images:
            sums = RandomIO.getmd5(i)
            wrapped = wrap(sums, 5)	
            string_bytes += " "+(" ".join(wrapped))
        
        return string_bytes
    
    @staticmethod
    def getBytesFromMp3(filein):	
        sums = RandomIO.get_file_hash(filein)
        wrapped = wrap(sums, 5)	
        string_bytes = " "+(" ".join(wrapped))        
        return string_bytes
    
    @staticmethod
    def getBytesFromMp3Large(filein):	
        sums = RandomIO.get_custom_length_file_hash(filein, hex_length=20048)
        wrapped = wrap(sums, 5)	
        string_bytes = " "+(" ".join(wrapped))        
        return string_bytes

    @staticmethod		
    def music(musicfolder):
        return RandomIO.files(musicfolder, [".mp3", ".MP3"])

    @staticmethod
    def pyllowDraw(text, dir):
        width, height = 400, 200
        image = Image.new("RGB", (width, height), color="white")

        # Создаем объект для рисования
        draw = ImageDraw.Draw(image)

        # 1. Получаем абсолютный путь к папке lib, где лежит этот файл utils.py
        LIB_DIR = Path(__file__).resolve().parent
        
        
        font_path = str(LIB_DIR / "PTSerif-Bold.ttf")
        font_size = 40
        font = ImageFont.truetype(font_path, font_size)

        # Вычисляем координаты для центрирования текста (современный метод getbbox)
        bbox = font.getbbox(text)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]

        x = (width - text_width) / 2
        y = (height - text_height) / 2

        # Рисуем текст черным цветом
        draw.text((x, y), text, fill="black", font=font)

        # Сохраняем результат в файл
        
        image.save(dir + text + ".png")
