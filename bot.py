import requests
from telegram import Update
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext

# Configura tu API key para Telegram y la API key y el endpoint para tus datos
TELEGRAM_API_KEY = '9096288909:AAHcbdVzw8v6r0VwxHlvIYyHUXAB6pxdi4I'
API_KEY = 'gQ9Z5PfAML5MzaQde63EvUHWsUxiBb46'
ENDPOINT = 'https://www.dorkill.com/api/check'

def start(update: Update, context: CallbackContext) -> None:
    update.message.reply_text('Escribe el número de tarjeta, mes, año y CVV separados por |.')

def verificar_tarjeta(update: Update, context: CallbackContext) -> None:
    datos_tarjeta = update.message.text
    
    # Secciona los datos en un diccionario
    partes = datos_tarjeta.split('|')
    if len(partes) != 4:
        update.message.reply_text('Formato incorrecto. Debes proporcionar el número de tarjeta, mes, año y CVV separados 
por |.')
        return
    
    numero_tarjeta = partes[0]
    mes = partes[1]
    año = partes[2]
    cvv = partes[3]
    
    # Configura los datos a enviar al endpoint
    params = {
        'key': API_KEY,
        'card': f'{numero_tarjeta}|{mes}|{año}|{cvv}'
    }
    
    # Envía los datos al endpoint
    response = requests.get(ENDPOINT, params=params)
    
    # Verifica la respuesta
    if response.status_code == 200:
        data = response.json()
        saldo = data.get('saldo', 'Saldo no disponible')
        update.message.reply_text(f"Saldo de la tarjeta {numero_tarjeta}: {saldo}")
    else:
        update.message.reply_text(f"Error al verificar la tarjeta. Código de estado: {response.status_code}")

def main():
    # Configura el bot con la API key de Telegram
    updater = Updater(TELEGRAM_API_KEY, use_context=True)
    
    # Obtén el dispatcher para registrar los manejadores de comandos y mensajes
    dp = updater.dispatcher
    
    # Registra los manejadores de comandos y mensajes
    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, verificar_tarjeta))
    
    # Inicia el bot
    updater.start_polling()
    
    # Mantiene el bot en ejecución hasta que se interrumpa
    updater.idle()

if __name__ == "__main__":
    main()