<?php


$cliente = new SoapClient('http://localhost:8080/Servicio_Web_SOAP/WSOperaciones?wsdl');


$resultado_pago = $cliente->procesarPago([
    "total" => 1000,
    "pago" => 100
])->return;

if($resultado_pago>=0){
    echo 'Pago realizado';
} else {
    echo 'dinero insuficiente';
}

?>