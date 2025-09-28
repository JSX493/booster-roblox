import time
import os
import sys

# Define uma função para simular a limpeza de RAM
def limpar_ram_simulada():
    print("----------------------------------------")
    print("| Iniciando varredura e liberação de RAM |")
    print("----------------------------------------")
    time.sleep(1.5)
    
    # Simula a verificação de processos
    processos_ociosos = ["chrome.exe", "spotify.exe", "discord.exe"]
    memoria_liberada = 0
    
    for processo in processos_ociosos:
        print(f"-> Analisando: {processo}...")
        time.sleep(0.3)
        if processo.endswith("(alta memoria)"):
            liberacao = 512
        else:
            liberacao = 100 + (processos_ociosos.index(processo) * 50)
            
        print(f"   [OK] Processo de fundo {processo} encerrado. +{liberacao} MB liberados.")
        memoria_liberada += liberacao
        
    time.sleep(1)
    print("\n[SUCESSO] Otimização de RAM concluída.")
    print(f"Total de memória RAM liberada: {memoria_liberada} MB")
    
def priorizar_processo_simulado(nome_do_jogo="RobloxPlayer.exe"):
    print("\n-------------------------------------------")
    print("| Configurando Prioridade de CPU para Jogo |")
    print("-------------------------------------------")
    time.sleep(1)
    print(f"-> Encontrando processo: {nome_do_jogo}...")
    time.sleep(0.5)
    print(f"-> Alterando prioridade do processo {nome_do_jogo} para 'Alta'.")
    time.sleep(1.5)
    print("[SUCESSO] Prioridade de CPU ajustada. Mais recursos para o seu jogo!")

def main():
    if len(sys.argv) > 1 and sys.argv[1] == "run":
        print("====================================")
        print("  GAMING BOOSTER SCRIPT - CONSOLE")
        print("====================================")
        
        limpar_ram_simulada()
        priorizar_processo_simulado()
        
        print("\nOtimização de sistema finalizada. Pressione Enter para sair.")
        input()
    else:
        print("Modo de uso: python booster.py run")

if __name__ == "__main__":
    main()