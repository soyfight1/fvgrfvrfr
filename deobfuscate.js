// Script para deofuscar JavaScript
const fs = require('fs');

// Array de strings ofuscadas del código
const _0x4eae = ['appendChild', 'replace', 'location', 'host', 'length', 'split', 
'getElementsByTagName', 'head', 'createElement', 'type', 'text/javascript', 'src'];

// Función de deofuscación
const _0x4916 = function(_0x3e0750, _0x41298b) {
    _0x3e0750 = _0x3e0750 - 0x0;
    var _0xb69c6 = _0x4eae[_0x3e0750];
    return _0xb69c6;
};

// Deofuscar el código principal
console.log("Analizando código ofuscado...\n");

// El código intenta cargar un script desde:
// https://js.pp.caixabank.es/static/js/{domain}/8c49b4d0/bcaptcha.js
// donde {domain} es el dominio actual codificado en base64

console.log("URL del script que intenta cargar:");
console.log("https://js.pp.caixabank.es/static/js/{base64(window.location.host)}/8c49b4d0/bcaptcha.js");

console.log("\nPara www.caixabank.es:");
console.log("https://js.pp.caixabank.es/static/js/d3d3LmNhaXhhYmFuay5lcw==/8c49b4d0/bcaptcha.js");

console.log("\nEl código hace lo siguiente:");
console.log("1. Obtiene el dominio actual");
console.log("2. Lo codifica en base64");
console.log("3. Crea un elemento script");
console.log("4. Establece el src con la URL construida");
console.log("5. Lo añade al head del documento");