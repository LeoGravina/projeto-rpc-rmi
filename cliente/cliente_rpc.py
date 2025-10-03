import socket
import struct

def chamar_rpc_soma(host='localhost', port=12345, num1=0, num2=0):
    """
    Cliente RPC que envia dois números para o servidor e aguarda o resultado da soma.
    """
    # Cria um socket TCP/IP
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.connect((host, port))
            
            # 1. EMPACOTAMENTO (MARSHALLING) - O "Stub" do Cliente
            parametros = struct.pack('>ii', num1, num2)
            
            # 2. Envia os dados empacotados para o servidor
            print(f"Enviando números {num1} e {num2} para o servidor...")
            s.sendall(parametros)

            # 3. AGUARDA BLOQUEADO pela resposta do servidor
            print("Aguardando resposta do servidor...")
            resposta_bytes = s.recv(4) # Espera receber 4 bytes (um inteiro)

            # 4. DESEMPACOTAMENTO (UNMARSHALLING) - O "Stub" do Cliente
            resultado = struct.unpack('>i', resposta_bytes)[0]
            
            print(f"Resultado recebido do servidor: {resultado}")
            return resultado

        except ConnectionRefusedError:
            print("Erro: A conexão foi recusada. O servidor está em execução?")
        except Exception as e:
            print(f"Ocorreu um erro: {e}")

if __name__ == "__main__":
    chamar_rpc_soma(num1=30, num2=12)