# Módulo para consultar precios de acciones en tiempo real usando yfinance
import yfinance as yf
from utils.sanitizar import sanitizar

# Diccionario para mapear nombres comunes de empresas a sus Tickers de bolsa correspondientes
COMPANY_TICKERS = {
    "microsoft": "MSFT",
    "apple": "AAPL",
    "google": "GOOGL",
    "alphabet": "GOOGL",
    "amazon": "AMZN",
    "meta": "META",
    "facebook": "META",
    "netflix": "NFLX",
    "nvidia": "NVDA",
    "apple inc": "AAPL",
    "microsoft corp": "MSFT",
    "tesla": "TSLA",
    "tesla motors": "TSLA"
}

def obtener_precio_accion(driver, user_input):
    """
    Busca y retorna el precio actual de una acción utilizando la librería yfinance.
    
    Argumentos:
        driver: Instancia de Selenium WebDriver (opcional).
        user_input: Input del usuario que contiene el nombre de la empresa.
    
    Retorna:
        El precio formateado como cadena o un mensaje explicativo si no se encuentra.
    """
    # Sanitizar el input para extraer únicamente el nombre de la empresa o el ticker
    company_name = sanitizar(user_input)
    
    # Buscar si el nombre está en nuestro mapeo interno de tickers
    ticker = COMPANY_TICKERS.get(company_name)
    
    # Si no está en el mapa, asumimos que el usuario pudo haber ingresado el Ticker directamente
    if not ticker:
        ticker = company_name.upper()

    try:
        # Inicializar el objeto Ticker de yfinance
        stock = yf.Ticker(ticker)
        
        # Obtener el historial del último día para extraer el precio de cierre más reciente
        data = stock.history(period="1d")
        
        if not data.empty:
            # Extraer el valor de la columna 'Close' de la última fila disponible
            price = data['Close'].iloc[-1]
            return f"${price:.2f}"
        else:
            return "No se encontraron datos de cotización (puede que el símbolo sea incorrecto o esté deslistado)."
            
    except Exception as e:
        # Capturar errores de la API o problemas de red
        return f"Error al consultar el precio de la acción: {e}"

# ============================================================
# FUNCIÓN obtener_ticker (FUERA de obtener_precio_accion)
# ============================================================
def obtener_ticker(nombre_empresa):
    """
    Obtiene el ticker de bolsa correspondiente al nombre de la empresa.
    
    Argumentos:
        nombre_empresa (str): Nombre de la empresa (ej: "apple", "microsoft")
    
    Retorna:
        str: Ticker de bolsa (ej: "AAPL") o el mismo texto en mayúsculas si no se encuentra.
    """
    # Limpiar el nombre de la empresa
    nombre_limpio = sanitizar(nombre_empresa)
    
    # Buscar el ticker en el diccionario COMPANY_TICKERS
    ticker = COMPANY_TICKERS.get(nombre_limpio)
    
    if ticker:
        return ticker
    else:
        # Si no está en el mapa, asumimos que el usuario ingresó un ticker directamente
        return nombre_limpio.upper()