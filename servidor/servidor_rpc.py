import socket
import struct

def iniciar_servidor(host='localhost', port=12345):
    """
    Inicia o servidor RPC para escutar por conexões, receber dois inteiros,
    somá-los e enviar o resultado de volta.
    """
    # Cria um socket TCP/IP
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((host, port))
        s.listen()
        print(f"Servidor RPC ouvindo em {host}:{port}")

        # Aguarda por uma conexão
        conn, addr = s.accept()
        with conn:
            print(f"Conectado por {addr}")
            
            # 1. Recebe os dados do cliente (fluxo de bytes)
            # Espera receber 8 bytes (dois inteiros de 4 bytes cada)
            data = conn.recv(8)
            if not data:
                return

            # 2. DESEMPACOTAMENTO (UNMARSHALLING) - O "Stub" do Servidor
            num1, num2 = struct.unpack('>ii', data)
            print(f"Números recebidos: {num1}, {num2}")

            # 3. Execução da lógica do "procedimento remoto"
            resultado = num1 + num2
            print(f"Resultado da soma: {resultado}")

            # 4. EMPACOTAMENTO (MARSHALLING) - O "Stub" do Servidor
            resposta = struct.pack('>i', resultado)
            
            # 5. Envia a resposta de volta ao cliente
            conn.sendall(resposta)
            print("Resultado enviado ao cliente.")

if __name__ == "__main__":
    iniciar_servidor()