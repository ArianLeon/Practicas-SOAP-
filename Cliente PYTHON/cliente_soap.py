from zeep import Client


url_wsdl = "http://localhost:8080/Servicio_Web_SOAP/WSOperaciones?wsdl"

print("Iniciando conexión con el servicio SOAP...")

cliente = Client(wsdl=url_wsdl)
print("¡Conectado con éxito!\n")


print("Login")

usuario_prueba = "Arian"
contrasena_prueba = "Arian"


resultado_login = cliente.service.login(usuario=usuario_prueba, contrasena=contrasena_prueba)

if resultado_login == True:
    print(f"Resultado para {usuario_prueba}: Credenciales correctas")
else:
    print(f"Resultado para {usuario_prueba}: Credenciales incorrectas")


print(" Procesar Pago")


total_a_pagar = 5000
dinero_entregado = 19000

resultado_pago = cliente.service.procesarPago(total=total_a_pagar, pago=dinero_entregado)

if resultado_pago >= 0:
    print(f"Pago realizado. Su cambio es: ${resultado_pago}")
else:
    print("Dinero insuficiente")