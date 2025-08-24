
# Tugas Selenium Akhir (Firefox)

Selenium + Unittest + POM dengan **Mozilla Firefox** (geckodriver via webdriver-manager).

## Setup
```
python -m venv env
./env/Scripts/activate   # Windows
pip install -r requirements.txt
```

## Jalankan semua test di 1 file
```
python -m unittest -v TestCases.test_saucedemo
```

## Catatan
- Kredensial di Config/config.cfg
- Tiap test mulai dari halaman login (setUp)
- Keranjang dibersihkan via ensure_cart_empty()
- Headless bisa: ubah start_browser(headless=True) di setUpClass
