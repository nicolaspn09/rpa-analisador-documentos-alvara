from openai import OpenAI
import base64
import mysql.connector
import time
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import locale
from datetime import datetime
from logExecucaoCodigos import grava_log_execucao_sql

api_key = 'REMOVED_FOR_GITHUB'
client = OpenAI(api_key=api_key)

#Função para converter a imagem para base64
def encode_image(image_path):
  pass # Logica de negocio removida por seguranca corporativa

def executaMySql():
    pass # Logica de negocio removida por seguranca corporativa


def mandaEmailExecucao():
    pass # Logica de negocio removida por seguranca corporativa

def chamaGpt(): 
    grava_log_execucao_sql(codigo="executaPythonLeituraAlvaraChatGPT", status="Executando")

    file = None 
    try:
        pass # Logica de negocio removida por seguranca corporativa
