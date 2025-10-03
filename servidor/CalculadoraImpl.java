package servidor;

import java.rmi.RemoteException;
import java.rmi.server.UnicastRemoteObject;

// 1. A classe de implementação estende UnicastRemoteObject para lidar com a comunicação remota.
public class CalculadoraImpl extends UnicastRemoteObject implements Calculadora {

    protected CalculadoraImpl() throws RemoteException {
        super();
    }

    // Implementação do método remoto.
    @Override
    public int somar(int a, int b) throws RemoteException {
        System.out.println("Servidor: Recebida chamada para somar(" + a + ", " + b + ")");
        return a + b;
    }
}