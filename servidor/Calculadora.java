package servidor;

import java.rmi.Remote;
import java.rmi.RemoteException;

// 1. A interface DEVE estender java.rmi.Remote.
public interface Calculadora extends Remote {
    // 2. Cada método que pode ser chamado remotamente DEVE lançar RemoteException.
    int somar(int a, int b) throws RemoteException;
}