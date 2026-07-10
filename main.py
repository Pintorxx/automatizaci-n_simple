import os
import certifi
# config. SSl
os.environ['SSL_CERT_FILE'] = certifi.where()
os.environ['REQUESTS_CA_BUNDLE'] = certifi.where()
import re
import sys
from funciones_agente.obtener_precio_accion import obtener_precio_accion, obtener_ticker
from funciones_agente.obtener_clima import obtener_clima
from utils.sanitizar import sanitizar

def chatbot():
    print("*** Chatbot v1.0.0***")
    print("Hola, soy el Chatbot v1.0.0. Puedo ayudarte a obtener precios de acciones o indicarte")
    print("la temperatura actual en cualquier ciudad del mundo.")
    print("Me puedes hacer preguntas, por ejemplo ¿cuál es el precio de una acción de Microsoft?")
    print("¿cuál es la temperatura actual en la Ciudad de México?\n")

    while True:
        try:
            user_input = input("--> ").strip()
            if not user_input:
                continue
            
            if user_input.lower() in ["salir", "exit", "quit", "adiós", "adios"]:
                print(">>> ¡Hasta luego!")
                break

            # --- CORRECCIÓN PARA ACCIONES ---
            # Busca "precio de [empresa]" o "precio [empresa]" y captura solo el nombre
            stock_match = re.search(r"(?:precio|stock|acción|accion)\s+(?:de\s+)?(?:una\s+)?(?:acción|accion)\s+(?:en\s+)?([a-zA-Z\s]+)$", user_input, re.IGNORECASE)
            
            if stock_match:
                nombre_empresa = stock_match.group(1).strip()
                nombre_empresa = sanitizar(nombre_empresa)  # Limpiar
                
                ticker = obtener_ticker(nombre_empresa)
                if ticker:
                    # Pasar el ticker, no el user_input completo
                    price = obtener_precio_accion(None, ticker)
                    print(f">>> {price}")
                else:
                    print(f">>> ❌ No reconozco '{nombre_empresa}'. Prueba con Microsoft, Apple, Tesla, etc.")
                continue  # Saltar al siguiente input

            # --- CLIMA ---
            weather_match = re.search(r"(?:temperatura|clima|tiempo)\s+(?:(?:en|de)\s+)?([\w\s?]+)", user_input, re.IGNORECASE)
            if weather_match:
                temp = obtener_clima(None, user_input)
                if temp:
                    print(f">>> {temp}")
                else:
                    print(">>> Lo siento, no pude obtener el clima.")
                continue

            # --- NO SE DETECTÓ NADA ---
            print(">>> No estoy seguro de cómo ayudarte con eso. Prueba preguntando por el precio de una acción o el clima en una ciudad.")

        except KeyboardInterrupt:
            print("\n>>> ¡Hasta luego!")
            break
        except Exception as e:
            print(f">>> Ocurrió un error: {e}")

if __name__ == "__main__":
    chatbot()