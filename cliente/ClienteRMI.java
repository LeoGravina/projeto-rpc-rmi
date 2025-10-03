package cliente;

import servidor.Calculadora;
import java.rmi.registry.LocateRegistry;
import java.rmi.registry.Registry;

public class ClienteRMI {
    public static void main(String[] args) {
        try {
            // 1. Obtém uma referência para o RMI Registry no host/porta do servidor.
            Registry registry = LocateRegistry.getRegistry("localhost", 1099);

            // 2. Procura (lookup) pelo objeto remoto usando o nome registrado.
            Calculadora stub = (Calculadora) registry.lookup("CalculadoraService");
            
            int a = 30;
            int b = 12;

            // 3. Chama o método remoto como se fosse uma chamada de método local.
            System.out.println("Cliente: Chamando método somar(" + a + ", " + b + ") no servidor...");
            int resultado = stub.somar(a, b);

            System.out.println("Cliente: Resultado recebido do servidor = " + resultado);

        } catch (Exception e) {
            System.err.println("Exceção no cliente: " + e.toString());
            e.printStackTrace();
        }
    }
}