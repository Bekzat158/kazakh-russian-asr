![GigaAM kk-ru mix](assets/banner.png)

# Kazakh-Russian speech recognition

An open model that turns everyday Kazakh speech with Russian mixed in into text. It understands Russian words, whole Russian phrases and Russian roots with Kazakh endings (`рекламасын`, `стаканның`). It runs on your own computer, with or without a GPU.

**[Try it in the browser](https://huggingface.co/spaces/titan158/kazakh-russian-speech-to-text)** · **[Model](https://huggingface.co/titan158/kazakh-russian-asr-gigaam)** · **[GGUF files, no GPU needed](https://huggingface.co/titan158/kazakh-russian-asr-gigaam-gguf)**

If this project helps you, please give it a star ⭐ It helps others find it.

[Қазақша](#қазақша) · [По-русски](#по-русски)

## Quick start

You need Python and `ffmpeg` in `PATH`.

```bash
git clone https://github.com/Bekzat158/kazakh-russian-asr
cd kazakh-russian-asr
pip install -r requirements.txt
python transcribe.py recording.mp3
```

| Option | What it does |
|:--|:--|
| `--srt out.srt` | also saves subtitles |
| `--words-only` | lower case, no punctuation, slightly more accurate |
| `--language kk` or `ru` | for speech in one language, the default is mixed |

The first run downloads 1.6 GB. An NVIDIA card with 4 GB is enough. Without a GPU the script uses the processor.

For a smaller download, from 465 MB, use the [GGUF files](https://huggingface.co/titan158/kazakh-russian-asr-gigaam-gguf) with CrispASR or transcribe.cpp.

## Results

Word errors in percent, lower is better. The base model is GigaAM Multilingual v2 before fine-tuning.

| Test | This model | Base model |
|:--|--:|--:|
| Everyday conversations (MCSKL) | **29.4** | 38.0 |
| Kazakh, simulated phone calls | **8.3** | 14.7 |
| Russian, simulated phone calls | **5.5** | 7.6 |
| Mixed talk (Aralas) | **27.6** | 35.1 |
| Podcasts, radio, talk shows (KSC2) | **10.5** | 11.8 |
| Medical programmes (KazMedSpeech) | **12.2** | 19.5 |
| Clean read Kazakh (FLEURS) | 9.5 | 9.5 |
| Clean read Russian (FLEURS) | 5.3 | 5.0 |

All tests, a comparison of 19 systems and the training details are on the [model page](https://huggingface.co/titan158/kazakh-russian-asr-gigaam#results).

## Limitations

- In everyday conversations almost one word in three still differs from the reference. Check important text.
- Names, slang and people speaking at the same time are often wrong. Speakers are not separated.

## We are looking for data

The model now needs real Kazakh-Russian conversations with transcripts checked by people. If you have such recordings and the right to share them, please open an issue.

## Қазақша

Қазақша-орысша аралас сөйлегенді мәтінге айналдыратын ашық модель. Өз компьютеріңізде жұмыс істейді, видеокарта міндетті емес. [Браузерде тегін көріңіз](https://huggingface.co/spaces/titan158/kazakh-russian-speech-to-text). Пайдалы болса, жұлдызша ⭐ қойыңыз.

## По-русски

Открытая модель, которая переводит в текст казахскую речь с русскими словами и фразами. Работает на вашем компьютере, видеокарта не обязательна. [Попробуйте бесплатно в браузере](https://huggingface.co/spaces/titan158/kazakh-russian-speech-to-text). Если проект пригодился, поставьте звезду ⭐

## License

The code in this repository is under the [MIT License](LICENSE). The model is under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/), **non-commercial use only**, because part of the training data does not allow commercial use. The sources are listed on the [model page](https://huggingface.co/titan158/kazakh-russian-asr-gigaam#license-and-attribution).

This is an independent project, not affiliated with the authors of GigaAM.
