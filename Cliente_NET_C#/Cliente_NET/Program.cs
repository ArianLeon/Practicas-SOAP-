using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace ClienteNET
{
    class Program
    {
        static void Main(string[] args)
        {

            Cliente_NET.miservicio.WSOperacionesClient cliente = new Cliente_NET.miservicio.WSOperacionesClient();


            if (cliente.login("Arian", "Arian"))
            {
                Console.WriteLine("Credenciales correctas");
            }
            else
            {
                Console.WriteLine("Credenciales incorrectas");
            }

            
            if (cliente.procesarPago(1000, 5000) >= 0)
            {
                Console.WriteLine("Pago realizado");
            }
            else
            {
                Console.WriteLine("dinero insuficiente");
            }

            
            cliente.Close();
            Console.ReadKey();
        }
    }
}