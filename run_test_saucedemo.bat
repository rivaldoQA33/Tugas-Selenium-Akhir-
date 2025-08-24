
@echo off
call .\env\Scripts\activate
python -m unittest -v TestCases.test_saucedemo
