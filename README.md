# Matn yozish dasturi

Windows uchun oddiy matn muharriri. Python va Tkinter yordamida yaratilgan.

## Imkoniyatlar
- Yangi hujjat yaratish
- `.txt` fayllarni ochish va saqlash
- Bekor qilish va qaytarish
- Klaviatura yorliqlari: Ctrl+N, Ctrl+O, Ctrl+S

## Windows'da ishga tushirish
1. Python 3.10 yoki yangiroq versiyasini o'rnating.
2. Terminalni loyiha papkasida oching.
3. `python main.py` buyrug'ini bajaring.

## EXE yaratish
`pip install pyinstaller` buyrug'idan so'ng:
`pyinstaller --onefile --windowed --name MatnYozish main.py`

Tayyor fayl `dist/MatnYozish.exe` ichida bo'ladi.

GitHub Actions har bir push'da Windows EXE yaratib, Actions sahifasiga artifact sifatida joylaydi.
