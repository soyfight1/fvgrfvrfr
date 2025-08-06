#!/usr/bin/env python3
import requests
import sys
from urllib.parse import urljoin

def check_endpoint(base_url, endpoint):
    """Verifica si un endpoint es vulnerable a Spring4Shell"""
    url = urljoin(base_url, endpoint)
    
    # Payload de prueba simple
    test_params = {
        "class.module.classLoader.resources.context.parent.pipeline.first.pattern": "test",
        "test": "value"
    }
    
    try:
        response = requests.get(url, params=test_params, timeout=5)
        print(f"[*] {endpoint}: Status {response.status_code}")
        
        # Buscar indicadores de Spring en la respuesta
        if response.status_code == 200:
            content = response.text.lower()
            if any(word in content for word in ['spring', 'tomcat', 'java', 'exception']):
                print(f"[+] Posible endpoint Spring encontrado: {endpoint}")
                return True
        elif response.status_code in [400, 500]:
            # Los errores pueden indicar procesamiento de parámetros
            print(f"[!] Error response en {endpoint} - puede ser vulnerable")
            return True
            
    except Exception as e:
        print(f"[-] Error al verificar {endpoint}: {e}")
    
    return False

def main():
    if len(sys.argv) != 2:
        print(f"Uso: {sys.argv[0]} <URL>")
        sys.exit(1)
    
    base_url = sys.argv[1]
    
    # Endpoints comunes en aplicaciones Spring
    endpoints = [
        "/",
        "/index",
        "/home",
        "/login",
        "/register",
        "/api",
        "/api/v1",
        "/user",
        "/users",
        "/admin",
        "/manage",
        "/actuator",
        "/actuator/health",
        "/hello",
        "/helloworld",
        "/greeting",
        "/greetings",
        "/welcome",
        "/test",
        "/demo",
        "/app",
        "/application",
        "/spring",
        "/servlet",
        "/web",
        "/rest",
        "/service",
        "/controller",
        "/mvc",
        "/form",
        "/submit",
        "/process",
        "/action"
    ]
    
    print(f"[*] Escaneando {base_url} en busca de endpoints Spring...")
    print("-" * 50)
    
    vulnerable_endpoints = []
    
    for endpoint in endpoints:
        if check_endpoint(base_url, endpoint):
            vulnerable_endpoints.append(endpoint)
    
    print("-" * 50)
    if vulnerable_endpoints:
        print(f"\n[+] Endpoints potencialmente vulnerables encontrados:")
        for ep in vulnerable_endpoints:
            print(f"    - {ep}")
    else:
        print("\n[-] No se encontraron endpoints vulnerables obvios")

if __name__ == "__main__":
    main()