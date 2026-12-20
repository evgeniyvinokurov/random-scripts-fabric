import ffmpeg
import subprocess

import os
from moviepy import VideoFileClip

import json
import subprocess

class VideoCutsAndJoin:

	@staticmethod
	async def make_ts_cuts(file, start, end, fileOut, fileOutTs):
		try:
			# Создаем ОДИН входной поток
			inp = ffmpeg.input(file)
			
			# Обрезаем видео
			vid = inp.trim(start=start, end=end).setpts('PTS-STARTPTS')
			
			# Обрезаем аудио (берем поток из того же входа)
			# Используем a:0 (первый аудиопоток), чтобы явно указать, что берем
			audio = inp.audio.filter('atrim', start=start, end=end).filter('asetpts', 'PTS-STARTPTS')
			
			# Собираем выход. Убираем 'copy', указываем кодеки.
			# libx264 - стандартный кодек для mp4, aac - для звука.
			out = ffmpeg.output(
				vid, 
				audio, 
				fileOut, 
				vcodec='libx264', 
				acodec='aac',
				# Сбрасываем метаданные
				map_metadata='-1', 
				map_chapters='-1',
				# Чтобы видео сразу проигрывалось в браузере
				movflags='faststart' 
			)
			
			out.run(quiet=True)

		except ffmpeg.Error as e:
			print(f"FFmpeg не смог обработать файл '{file}' (от {start} до {end})")
			print(e.stderr.decode('utf-8', 'ignore'))
			return False

		command = [
			"ffmpeg",
			"-i", fileOut,
			"-c", "copy",
			"-bsf:v", "h264_mp4toannexb",
			"-f", "mpegts",
			fileOutTs
		]

		try:
			# check=True заставит Python выбросить исключение CalledProcessError, 
			# если ffmpeg завершится с ошибкой (ненулевой код возврата)
			await subprocess.run(command, check=True)
			print("Конвертация успешно завершена")
		except subprocess.CalledProcessError as e:
			print(f"Ошибка ffmpeg: Код возврата {e.returncode}")
		except FileNotFoundError:
			print("Ошибка: ffmpeg не установлен или не найден в PATH")
	
	@staticmethod
	def make_ts_cuts_sync(file, start, end, fileOut, fileOutTs):
		try:
			# Создаем входной поток с защитой от битых кадров и быстрым поиском отрезка
			inp = ffmpeg.input(file, ss=start, to=end, err_detect='ignore_err')

			# Берем только видеопоток (аудио полностью игнорируется)
			vid = inp.video

			# Собираем выход сразу в формат mpegts
			out = (
				ffmpeg.output(
					vid,
					fileOutTs,  # Сразу путь к итоговому .ts файлу
					vcodec='libx264',
					format='mpegts',  # Аналог -f mpegts
					map_metadata='-1',
					map_chapters='-1',
				)
				.overwrite_output()
				.global_args(
					'-nostdin',
					'-nostats',
					'-v',
					'error',
					'-fflags',
					'+discardcorrupt',
				)
			)

			out.run(quiet=True)

		except ffmpeg.Error as e:
			print(f"FFmpeg не смог обработать файл '{file}' (от {start} до {end})")
			print(e.stderr.decode('utf-8', 'ignore'))
			return False
		except Exception as e:
			print(f"Error during conversion of video segment from ts format:\n{e}")
			return False


	@staticmethod
	def probe_file(fileIn): 
		try: 
			subprocess.run( 
				[
					"ffprobe", 
					"-v", 
					"error", 
					"-i", 
					fileIn
				], 
				check=True, 
				capture_output=True 
			) 
			return True 
		except	subprocess.CalledProcessError: 
			return False

	@staticmethod
	def concatenate_video_files(filesIn, fileOut):

		# file_temp_ts — список путей к .ts файлам
		# finalfile — путь к итоговому .mp4 файлу

		# Перемешиваем список
		# file_temp_ts = self.local_shuffle(options["filesIn"])
		file_temp_ts = filesIn

		# Формируем список аргументов для FFmpeg
		# Важно: FFmpeg требует, чтобы все файлы имели одинаковый формат и кодеки для concat
		command = [
			"ffmpeg",
			"-hide_banner", "-loglevel", "error", # Скрываем лишнюю информацию
			"-i", "concat:" + "|".join(file_temp_ts), # Собираем строку пайплайна только для аргумента -i
			"-c", "copy",
			"-bsf:a", "aac_adtstoasc",
			fileOut
		]

		print("Выполняется команда:", " ".join(command))

		try:
			# check=True выбросит исключение, если ffmpeg вернет ошибку
			subprocess.run(command, check=True)
			print(f"Файл успешно создан: {fileOut}")
		except subprocess.CalledProcessError as e:
			print(f"Ошибка FFmpeg (код {e.returncode}). См. логи выше.")
		except FileNotFoundError:
			print("Ошибка: FFmpeg не установлен или не найден в PATH.")


	@staticmethod
	def get_video_duration(fileIn):
		try:
			# Запускаем ffprobe и захватываем вывод
			result = subprocess.run(
				[
					"ffprobe",
					"-v", "error",
					"-show_entries", "format=duration",
					"-of", "default=noprint_wrappers=1:nokey=1",
					fileIn
				],
				capture_output=True, 
				text=True, 
				check=True
			)
			
			# Вывод приходит в виде строки, преобразуем в число
			duration = float(result.stdout.strip())
			return duration
			
		except (subprocess.CalledProcessError, ValueError):
			return None


	@staticmethod
	def append_audio_to_video(fileIn, audio, tempFolder, fileOut):
		# Проверяем существование исходного видео
		if not os.path.exists(fileIn):
			print(f"ERROR: Video file not found: {fileIn}")
			return
		
		if not audio:
			print("ERROR: Could not find a valid music file after several attempts.")
			return

		print(f"Selected: {audio}")

		try:			
			with VideoFileClip(fileIn) as clip:
				tempfile = tempFolder + "/final_sound.wav"
				audio_input = ffmpeg.input(audio)
				audio_cut = audio_input.audio.filter('atrim', duration=clip.duration)
				audio_output = ffmpeg.output(audio_cut, tempfile)
				ffmpeg.run(audio_output, quiet=True)
				print("audio trimmed")

				video = ffmpeg.input(fileIn)
				audio = ffmpeg.input(tempfile)

				ffmpeg.concat(video, audio, v=1, a=1).output(fileOut).run(quiet=True)
				print("audio added")
				print(f"Audio added successfully: {fileOut}")

		except ffmpeg.Error as e:
			print("FFMPEG ERROR:")
			print(e.stderr.decode() if e.stderr else "Unknown error")
		except Exception as e:
			print(f"General ERROR: {str(e)}")

	@staticmethod
	def cut_mp3(seconds, begin, file, outfile):
		# Вариант А: Отрезать 30 секунд, начиная с 15-й секунды
		(
			ffmpeg.input(file, ss=begin)
			.output(outfile, t=seconds, c="copy")
			.run(overwrite_output=True)
		)

	@staticmethod
	def isVertical(video):
		is_vertical = True

		with VideoFileClip(video) as clip:
			w, h = clip.size
			# Если видео повернуто на 90 или 270 градусов, меняем ширину и высоту местами
			if getattr(clip, "rotation", 0) in (90, 270):
				w, h = h, w

			is_vertical = h > w

		return is_vertical

	
	@staticmethod
	def is_vertical_video(file_path: str) -> bool:
		cmd = [
			"ffprobe",
			"-v", "error",
			"-print_format", "json",
			"-show_streams",
			"-select_streams", "v:0",
			file_path
		]
		
		result = subprocess.run(cmd, capture_output=True, text=True, check=True)
		data = json.loads(result.stdout)
		
		if not data.get("streams"):
			raise ValueError("Видеопоток не найден")
			
		stream = data["streams"][0]
		width = int(stream["width"])
		height = int(stream["height"])
		rotation = 0

		# 1. Проверяем современный формат (Display Matrix в side_data_list)
		for side_data in stream.get("side_data_list", []):
			if "rotation" in side_data:
				rotation = int(side_data["rotation"])
				break

		# 2. Если там нет, проверяем устаревший тег rotate
		if rotation == 0 and "tags" in stream and "rotate" in stream["tags"]:
			rotation = int(stream["tags"]["rotate"])

		# Если видео повернуто на 90 или 270 градусов (или -90 / -270), меняем стороны местами
		if abs(rotation) in (90, 270):
			width, height = height, width

		return height > width
