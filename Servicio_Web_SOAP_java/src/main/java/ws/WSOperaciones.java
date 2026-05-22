package ws;

import jakarta.jws.WebMethod;
import jakarta.jws.WebParam;
import jakarta.jws.WebService;

@WebService(serviceName = "WSOperaciones")
public class WSOperaciones {

    @WebMethod(operationName = "login")
    public boolean login(
            @WebParam(name = "usuario") String usuario, 
            @WebParam(name = "contrasena") String contrasena) {
        
        if (usuario.equals("Arian") && contrasena.equals("Arian")) {
            return true;
        } else {
            return false;
        }
    }

    @WebMethod(operationName = "procesarPago")
    public int procesarPago(
            @WebParam(name = "total") int total, 
            @WebParam(name = "pago") int pago) {
        
        if (pago >= total) {
            return pago - total;
        } else {
            return -1;
        }
    }
}