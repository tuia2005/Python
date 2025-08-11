import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

# Define um diretório seguro para armazenar os dados da sessão
caminho_whatsapp_data = os.path.join(os.path.expanduser("~"), "whatsapp_data")

# Garante que a pasta existe antes de usar
if not os.path.exists(caminho_whatsapp_data):
    os.makedirs(caminho_whatsapp_data)

# Configurações do Chrome
options = webdriver.ChromeOptions()
options.add_argument(f"--user-data-dir={caminho_whatsapp_data}")  # Usa o novo caminho
options.add_argument("--no-sandbox")  # Evita problemas de permissão no Linux
options.add_argument("--disable-dev-shm-usage")  # Evita uso excessivo de memória
options.add_argument("--remote-debugging-port=9222")  # Abre uma porta de depuração
options.add_argument("--disable-gpu")  # Resolve alguns crashes no Windows
options.add_argument("--start-maximized")  # Abre o navegador maximizado
options.add_argument("--disable-blink-features=AutomationControlled")  # Evita bloqueio por detecção
options.add_experimental_option("excludeSwitches", ["enable-automation"])  # Faz parecer um navegador normal

# Tenta abrir o navegador
try:
    driver = webdriver.Chrome(options=options)
    print("Chrome iniciado com sucesso!")
except Exception as e:
    print(f"Erro ao iniciar o Chrome: {e}")
    exit()

# Abre o WhatsApp Web
driver.get("https://web.whatsapp.com/")
input("Escaneie o QR Code e pressione ENTER para continuar...")

def verificar_mensagens():
    while True:
        try:
            # Espera para evitar sobrecarga
            time.sleep(5)

            # Encontra conversas não lidas
            conversas = driver.find_elements(By.XPATH, '//span[@data-testid="unread-message-count"]')
            if conversas:
                conversas[0].click()
                time.sleep(2)

                # Captura a última mensagem recebida
                mensagens = driver.find_elements(By.XPATH, '//div[@class="_21Ahp"]')
                if mensagens:
                    ultima_mensagem = mensagens[-1].text.lower()
                    print(f"Mensagem recebida: {ultima_mensagem}")

                    # Respostas automáticas
                    if "olá" in ultima_mensagem:
                        resposta = "Olá! Como posso te ajudar?"
                    elif "tudo bem" in ultima_mensagem:
                        resposta = "Estou bem, e você?"
                    elif "tchau" in ultima_mensagem:
                        resposta = "Até mais! Tenha um ótimo dia!"
                    else:
                        resposta = "Desculpe, não entendi."

                    # Enviar resposta
                    campo_mensagem = driver.find_element(By.XPATH, '//div[@title="Digite uma mensagem"]')
                    campo_mensagem.send_keys(resposta, Keys.ENTER)
                    print(f"Resposta enviada: {resposta}")

                time.sleep(2)  # Aguarda antes de verificar novamente

        except Exception as e:
            print(f"Erro ao verificar mensagens: {e}")

        time.sleep(5)  # Verifica mensagens novas a cada 5 segundos

# Inicia o bot
verificar_mensagens()