
import pandas as pd
import configparser
from configparser import MissingSectionHeaderError
import os
import tkinter as tk
from tkinter import filedialog
from pathlib import Path

def selecionar_arquivo():
    root = tk.Tk()
    root.withdraw()
    
    caminho_selecionado = filedialog.askopenfilename(
        title="Selecione um arquivo",
        filetypes=[
            ("Arquivos suportados" , "*.csv *.xlsx *.xml *.html"),
            ("Todos os arquivos", "*.*")
        ]d
        )   
    root.destroy()
    return caminho_selecionado

def obter_caminho_arquivo():
    
    config = configparser.ConfigParser()

    try:

        config.read('config.ini')
    except MissingSectionHeaderError:
        print("Arquivo de configuração corrompido. Recriando...")
         
        if os.path.exists('config.ini'):
            os.remove('config.ini')
        config = configparser.ConfigParser()


    if "caminho_arquivo" not in config:
        config["caminho_arquivo"] = {}

    caminho_salvo = config["caminho_arquivo"].get("caminho", "")

    if caminho_salvo:
        trocar = input("Deseja trocar o arquivo atual? (s/n): ").lower()
        if trocar == 's':
            caminho_salvo = ""

    if not caminho_salvo or not os.path.exists(caminho_salvo):
        while True:
            caminho_obtido = selecionar_arquivo()

            if not caminho_obtido:
                print("Nenhum caminho selecionado.")
                continue

            if os.path.exists(caminho_obtido):
                config["caminho_arquivo"]["caminho"] = caminho_obtido

                with open('config.ini', 'w') as f:
                    config.write(f)

                return caminho_obtido

            print("Caminho inválido.")

    return caminho_salvo

def converter_para_json(arquivo):

    caminho = Path(arquivo)
    extensao_arquivo = caminho.suffix.lower()

    tipos_arquivo = {
        '.csv' : pd.read_csv,
        '.html' : pd.read_html,
        '.xml': pd.read_xml,
        '.xlsx': pd.read_excel
    }

    if extensao_arquivo in tipos_arquivo:
        try:
            if extensao_arquivo == '.html':
                df = tipos_arquivo[extensao_arquivo](arquivo)[0]
            else:
                df = tipos_arquivo[extensao_arquivo](arquivo)
        
            return df.to_json(orient="records", indent=4)

        except Exception as e:
            print(e)
            return None
        
    else:
        print(f"Extensão '{extensao_arquivo}' não é suportada.")
        return None

arquivo = None

try:
    arquivo = obter_caminho_arquivo()
    print(converter_para_json(arquivo))
finally:
    if os.path.exists('config.ini'):
        os.remove('config.ini')


