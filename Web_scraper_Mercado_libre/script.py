import csv
import requests
from bs4 import BeautifulSoup as bs
import re
import sys
import time

# Lógica de Petición HTTP/GET

def busqueda():
    objeto = input("Escribe el objeto que deseas buscar:   ")
    if objeto == "":
        print("Asegurate de escribir algo")
        sys.exit(1)
    strip = objeto.strip()
    replace = strip.replace(" ", "-")
    return replace

busqueda_func = busqueda()
url = f"https://listado.mercadolibre.com.ve/{busqueda_func}"
header = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/100.0.4896.75 Safari/537.36'
}
count = 0


# Lógica para guardar en CSV

csv_f = f"{busqueda_func}.csv"

head = ["nombre","precio","moneda","url"]

def limpiar_datos(dato):
    try:
        expresion = r"[^0-9,]"
        dato_re = re.sub(expresion,"",dato)
        dato_limpio = dato_re.replace(",",".")
        if dato_limpio.find(".") == -1:
            dato_limpio+= ".0"
        dato_float = float(dato_limpio)
        return dato_float
    except TypeError:
        print("Es un objeto NONE")

def url_shifter():
    lista = []
    for i in range(1,6):
        calc = 1 + (i - 1 ) * 48
        if i == 1:
            index =""
        else: 
            index = f"_Desde_{calc}"     
        url_completa = f"{url}{index}"
        request = requests.get(url_completa,headers=header,timeout=10)
        time.sleep(3)
        soap = bs(request.text,"lxml")
        tarjetas = soap.select(".poly-card__content")
        lista.append(tarjetas)
        print(url_completa)
    return lista

def oper():
            with open(csv_f,"w",newline='',encoding="utf-8-sig") as f:
                writer = csv.writer(f)
                writer.writerow(head)
                # x es el elemento de la lista que contiene la sopa, la sopa contiene varios objetos
                for x in url_shifter():
                    for i in x:
                        moneda = i.select_one(".andes-money-amount__currency-symbol")
                        titulo_url = i.select_one(".poly-component__title")
                        precio = i.select_one("div.poly-price__current span.andes-money-amount__fraction")
                                                                     
                        if not titulo_url and not precio and not moneda:
                            print("Producto Incompleto, Saltando...")
                            continue                                         
                                                             
                        if titulo_url and precio and moneda:
                            precio_limpio = limpiar_datos(precio.text)  
                            lista_tarjetas = [titulo_url.text, moneda.text, precio_limpio, titulo_url['href']]
                            writer.writerow(lista_tarjetas)
                            global count
                            count += 1                                                 

print("Buscando productos, por favor espera...")
oper()
print(f"Se han añadido {count} productos")
