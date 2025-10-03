package servidor;

import java.rmi.registry.LocateRegistry;
import java.rmi.registry.Registry;

public class ServidorRMI {
    public static void main(String[] args) {
        try {
            CalculadoraImpl obj = new CalculadoraImpl();

            // Inicia o RMI Registry na porta 1099 (padrão).
            Registry registry = LocateRegistry.createRegistry(1099);
            
            registry.bind("CalculadoraService", obj);

            System.out.println("Servidor RMI pronto e aguardando chamadas...");

        } catch (Exception e) {
            System.err.println("Exceção no servidor: " + e.toString());
            e.printStackTrace();
        }
    }
}