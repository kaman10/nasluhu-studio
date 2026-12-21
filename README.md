# NASLUHU Studio — AI Video Editing & Motion Design
**Kaman Gadzhiev / НА СЛУХУ** · Public edition 2.0

[Watch the 10-second demo](examples/demo.mp4) · [Навык / Agent instructions](SKILL.md)

## Русский
Скачайте Code → Download ZIP и распакуйте. Откройте терминал в папке с SKILL.md. Для совместимого агента укажите эту папку как навык или загрузите её через импорт навыков. Для запуска без агента нужны Python 3.9+, FFmpeg с libx264 и ffprobe в PATH. Команды ниже используют пример пути, замените его своим.
## English
Download and extract the repository. Open a terminal beside SKILL.md. Import this folder into a compatible skills client or run the scripts directly with Python 3.9+, FFmpeg with libx264 and ffprobe on PATH. Replace the example path with your own.

~~~bash
python3 scripts/studio.py "/path/interview.mp4" --cache ../private-cache
~~~

В выведенной папке лежат превью, сведения об исходнике и при наличии звука WAV и план склеек. Скопируйте timeline.json в ../plan.json и проверьте пары начала и конца в секундах. Команда ниже создаст черновик с первой аудиодорожкой. Для финала используйте оригиналы.

Find the preview and metadata in the printed folder. With audio, copy timeline.json to ../plan.json and review the start/end pairs in seconds. This renders a review cut using the first audio track. Finish from originals.

~~~bash
python3 scripts/draft.py "/path/interview.mp4" ../plan.json ../draft.mp4
~~~

Для русской речи установите openai-whisper и добавьте --speech к первой команде. Модель скачивается при первом запуске. Таймкоды SRT и JSON относятся к исходнику. Храните кэш отдельно от публичных файлов.

Optional Russian transcription requires openai-whisper and --speech on the first command. Initial use downloads model weights. SRT and JSON follow source time. Keep the cache private.

## Remotion demo / Пример титров
Use Node.js 22 and Python with NumPy. Run from the repository root. / Нужны Node.js 22 и Python с NumPy. Запуск из корня проекта.

~~~bash
mkdir -p public
python3 examples/beat.py
npm install react@19 react-dom@19 remotion@4.0.551 @remotion/cli@4.0.551 @remotion/captions@4.0.551
npx remotion render examples/index.tsx Studio ../studio.mp4
~~~

The demo uses synthetic audio and hand-timed words. / В примере синтезированный звук и ручные таймкоды.
