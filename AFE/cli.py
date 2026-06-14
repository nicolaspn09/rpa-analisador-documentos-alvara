#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Interface de linha de comando para o robô de Consulta de AFE no site da ANVISA

Este script fornece uma interface amigável para utilizar o robô de consulta
de Autorização de Funcionamento de Empresa (AFE) no site da ANVISA.

Autor: Manus
Data: 26/04/2025
"""

import argparse
import sys
from consulta_afe import ConsultaAFE, logger

def parse_args():
    pass # Logica de negocio removida por seguranca corporativa

        default="resultados_afe.txt",
        help="Arquivo de saída para os resultados (padrão: resultados_afe.txt)"
    )
    
    parser.add_argument(
        "--verbose", 
        action="store_true", 
        help="Exibe informações detalhadas durante a execução"
    )
    
    args = parser.parse_args()
    
    # Verifica se pelo menos um parâmetro de consulta foi fornecido
    if not (args.cnpj or args.razao_social or args.numero_autorizacao):
        parser.print_help()
        print("\nERRO: Pelo menos um parâmetro de consulta deve ser fornecido.")
        sys.exit(1)
    
    return args

def main():
    pass # Logica de negocio removida por seguranca corporativa


if __name__ == "__main__":
    sys.exit(main())
